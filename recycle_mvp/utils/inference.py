import torch
import torch.nn.functional as F
import torchvision.models as models
from torchvision.models import efficientnet_b0
import json

def load_model(model_path):
    """Load the trained CNN model"""
    # Load model architecture
    model = efficientnet_b0(pretrained=False)
    model.classifier = torch.nn.Sequential(
        torch.nn.Dropout(0.2),
        torch.nn.Linear(model.classifier[1].in_features, 5)  # 5 classes
    )
    
    # Load weights
    checkpoint = torch.load(model_path, map_location='cpu')
    if 'model_state_dict' in checkpoint:
        model.load_state_dict(checkpoint['model_state_dict'])
    else:
        model.load_state_dict(checkpoint)
    
    model.eval()
    return model

def predict(model, image_tensor):
    """Make prediction on preprocessed image"""
    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = F.softmax(outputs, dim=1)
        confidence, predicted = torch.max(probabilities, 1)
        
        return predicted.item(), confidence.item()
