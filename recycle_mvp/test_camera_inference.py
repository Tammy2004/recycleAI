import sys
import cv2
import torch
from PIL import Image
import time
import numpy as np
from recycle_mvp.utils.inference import load_model, predict
from recycle_mvp.utils.preprocess import preprocess_image
import json
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

MODEL_PATH = os.path.join(os.path.dirname(__file__), '../recycle_mvp/models/cnn.pt')
LABEL_MAP_PATH = os.path.join(os.path.dirname(__file__), '../recycle_mvp/models/label_map.json')

model = load_model(MODEL_PATH)
with open(LABEL_MAP_PATH, 'r') as f:
    label_map = json.load(f)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
    frame = cv2.resize(frame, (640, 480))
    img_pil = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    input_tensor = preprocess_image(img_pil)
    start = time.time()
    pred_idx, confidence = predict(model, input_tensor)
    latency = int((time.time() - start) * 1000)
    label = label_map.get(str(pred_idx), "unknown")
    text = f"{label} ({confidence:.2f}), {latency}ms"
    cv2.putText(frame, text, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 2, cv2.LINE_AA)
    cv2.imshow('Model Inference Camera Test', frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
