import streamlit as st
import torch
import torch.nn.functional as F
from PIL import Image
import numpy as np
import pandas as pd
import os
from datetime import datetime
import json

# Import our utilities
from utils.preprocess import preprocess_image
from utils.inference import load_model, predict
from utils.quantum import quantum_predict  # Optional

# Page config
st.set_page_config(
    page_title="Waste Classification MVP",
    page_icon="♻️",
    layout="wide"
)

# Load model and label map
@st.cache_resource
def load_models():
    model = load_model("models/cnn.pt")
    with open("models/label_map.json", "r") as f:
        label_map = json.load(f)
    return model, label_map

def main():
    st.title("♻️ Waste Classification MVP")
    st.markdown("Upload an image to classify waste type using AI")
    
    # Load models
    model, label_map = load_models()
    
    # File upload
    uploaded_file = st.file_uploader(
        "Choose an image...", 
        type=['jpg', 'jpeg', 'png'],
        help="Upload an image of waste to classify"
    )
    
    if uploaded_file is not None:
        # Display image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)
        
        # Preprocess and predict
        if st.button("Classify Waste"):
            with st.spinner("Classifying..."):
                # Preprocess
                processed_image = preprocess_image(image)
                
                # CNN Prediction
                cnn_pred, cnn_conf = predict(model, processed_image)
                cnn_label = label_map[str(cnn_pred)]
                
                # Display results
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("🧠 CNN Prediction")
                    st.write(f"**Class:** {cnn_label}")
                    st.write(f"**Confidence:** {cnn_conf:.2%}")
                    
                    # Confidence bar
                    st.progress(cnn_conf)
                
                with col2:
                    st.subheader("📊 Classification Details")
                    st.write(f"Predicted Class ID: {cnn_pred}")
                    st.write(f"Model: EfficientNet-B0")
                    
                # Log the classification
                log_classification(uploaded_file.name, cnn_label, cnn_conf)
                
                # Show quantum prediction if available
                if st.checkbox("Show Quantum Prediction (Experimental)"):
                    try:
                        quantum_pred, quantum_conf = quantum_predict(processed_image)
                        st.write(f"**Quantum Prediction:** {label_map[str(quantum_pred)]}")
                        st.write(f"**Quantum Confidence:** {quantum_conf:.2%}")
                    except Exception as e:
                        st.warning(f"Quantum prediction failed: {e}")

def log_classification(filename, prediction, confidence):
    """Log classification to CSV"""
    log_data = {
        'timestamp': datetime.now().isoformat(),
        'filename': filename,
        'prediction': prediction,
        'confidence': confidence
    }
    
    log_file = "data/logs/classifications.csv"
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    # Create DataFrame and append
    df = pd.DataFrame([log_data])
    if os.path.exists(log_file):
        df.to_csv(log_file, mode='a', header=False, index=False)
    else:
        df.to_csv(log_file, header=True, index=False)
    
    st.success("Classification logged!")

if __name__ == "__main__":
    main()
