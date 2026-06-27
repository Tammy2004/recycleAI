# camera_inference.py
# Place this in recycle_mvp/utils/camera_inference.py
import torch
import torch.nn.functional as F
import numpy as np
from PIL import Image
import torchvision.transforms as transforms
import time
import cv2
import os

class CameraInference:
    def __init__(self, cnn_model_path: str, device: str = 'auto', confidence_threshold: float = 0.7):
        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu') if device == 'auto' else torch.device(device)
        self.confidence_threshold = confidence_threshold
        self.class_names = ['glass', 'metal', 'other', 'paper', 'plastic']
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
        ])
        self.cnn_model = self._load_cnn_model(cnn_model_path)
        self.camera = cv2.VideoCapture(0)
        self.frame_width = 640
        self.frame_height = 480
        self.last_prediction = None

    def _load_cnn_model(self, model_path):
        import torchvision.models as models
        model = models.efficientnet_b0(weights=None)  # use weights=None instead of pretrained=False
        model.classifier = torch.nn.Sequential(
            torch.nn.Dropout(0.2),
            torch.nn.Linear(model.classifier[1].in_features, 5)
        )
        checkpoint = torch.load(model_path, map_location='cpu')
        state = checkpoint.get('model_state_dict', checkpoint)
        try:
            model.load_state_dict(state, strict=True)
        except RuntimeError:
            # likely keys like 'backbone.features.*' — strip 'backbone.' and retry
            fixed = {k.replace('backbone.', ''): v for k, v in state.items()}
            model.load_state_dict(fixed, strict=False)  # allow minor mismatches
        model.eval()
        return model.to(self.device)

    def preprocess_frame(self, frame: np.ndarray) -> torch.Tensor:
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_image = Image.fromarray(frame_rgb)
        image_tensor = self.transform(pil_image)
        return image_tensor.unsqueeze(0).to(self.device)

    def predict_cnn(self, image_tensor: torch.Tensor):
        start_time = time.time()
        with torch.no_grad():
            outputs = self.cnn_model(image_tensor)
            probabilities = F.softmax(outputs, dim=1)
            confidence, predicted = torch.max(probabilities, 1)
            latency = (time.time() - start_time) * 1000
            return {
                'label': self.class_names[predicted.item()],
                'confidence': float(confidence.item()),
                'latency_ms': latency
            }

    def get_annotated_frame_and_metrics(self):
        ret, frame = self.camera.read()
        if not ret:
            return None, None
        frame = cv2.resize(frame, (self.frame_width, self.frame_height))
        image_tensor = self.preprocess_frame(frame)
        pred = self.predict_cnn(image_tensor)
        text = f"{pred['label']} ({pred['confidence']:.2f}), {int(pred['latency_ms'])}ms"
        cv2.putText(frame, text, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,0), 2, cv2.LINE_AA)
        self.last_prediction = pred
        return frame, pred

    def release(self):
        self.camera.release()
        cv2.destroyAllWindows()
