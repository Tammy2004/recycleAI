import os
import json
import cv2
from flask import Blueprint, Response, request, current_app, flash, jsonify
from recycle_mvp.utils.camera_inference import CameraInference

# blueprint for home-related routes
home_bp = Blueprint('home', __name__)

# Load CameraInference at startup
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../../recycle_mvp/models/cnn.pt')
camera_infer = CameraInference(MODEL_PATH)

# Path to save results
RESULTS_PATH = os.path.join(os.path.dirname(__file__), '../../instance/uploads/classification_results.json')
if not os.path.exists(os.path.dirname(RESULTS_PATH)):
    os.makedirs(os.path.dirname(RESULTS_PATH), exist_ok=True)
if not os.path.exists(RESULTS_PATH):
    with open(RESULTS_PATH, 'w') as f:
        json.dump([], f)

# Store last inference results for API access
def gen_frames():
    while True:
        frame, pred = camera_infer.get_annotated_frame_and_metrics()
        if frame is None:
            break
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@home_bp.route('/video_feed')
def video_feed():
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@home_bp.route('/inference_results')
def inference_results():
    pred = camera_infer.last_prediction or {"label": "", "confidence": 0.0, "latency_ms": 0}
    return jsonify({
        "label": pred.get("label", ""),
        "confidence": pred.get("confidence", 0.0),
        "latency": f"{int(pred.get('latency_ms', 0))}ms"
    })

@home_bp.route('/save_result', methods=['POST'])
def save_result():
    data = request.get_json()
    if not data:
        return {"error": "No data provided"}, 400
    # Load existing results
    with open(RESULTS_PATH, 'r') as f:
        results = json.load(f)
    results.append(data)
    with open(RESULTS_PATH, 'w') as f:
        json.dump(results, f, indent=2)
    return {"message": "Result saved"}, 200

@home_bp.route('/get_results')
def get_results():
    with open(RESULTS_PATH, 'r') as f:
        results = json.load(f)
    return jsonify(results)

@home_bp.route('/upload_image', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        flash('No file part')
        return {"error": "No file part"}, 400
    file = request.files['image']
    if file.filename == '':
        flash('No selected file')
        return {"error": "No selected file"}, 400
    upload_folder = current_app.config['UPLOAD_FOLDER']
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder, exist_ok=True)
    save_path = os.path.join(upload_folder, file.filename)
    file.save(save_path)
    return {"message": f"Image uploaded: {file.filename}"}, 200
