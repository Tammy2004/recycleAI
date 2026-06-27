import torch
import torchvision.transforms as transforms
from PIL import Image
import numpy as np

def preprocess_image(image, size=(224, 224)):
    """Preprocess image for model inference"""
    transform = transforms.Compose([
        transforms.Resize(size),
        transforms.CenterCrop(size),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                           std=[0.229, 0.224, 0.225])
    ])
    
    # Convert to RGB if needed
    if image.mode != 'RGB':
        image = image.convert('RGB')
    
    # Apply transforms
    tensor = transform(image)
    
    # Add batch dimension
    return tensor.unsqueeze(0)
