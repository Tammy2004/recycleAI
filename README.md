# ♻️ Waste Classification MVP

A minimal waste classification app using AI models.

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the app:
```bash
streamlit run app.py
```

3. Upload an image and get instant waste classification!

## Features

- **CNN Classification**: EfficientNet-B0 model for waste classification
- **Real-time Inference**: Fast predictions with confidence scores
- **Logging**: Automatic classification logging
- **Quantum Ready**: Optional quantum circuit integration

## Model Performance

- **Accuracy**: 94.2% validation accuracy
- **Classes**: Glass, Metal, Other, Paper, Plastic
- **Model Size**: ~5MB EfficientNet-B0

## Project Structure

```
recycle_mvp/
├── app.py                  # Streamlit app (UI + inference)
├── models/
│   ├── cnn.pt             # Best CNN model (94.2% accuracy)
│   └── label_map.json     # Class labels
├── data/
│   ├── uploads/           # User uploaded images
│   └── logs/
│       └── classifications.csv  # Classification logs
├── utils/
│   ├── preprocess.py      # Image preprocessing
│   ├── inference.py       # Model loading & prediction
│   └── quantum.py         # Optional quantum circuit
├── requirements.txt       # Dependencies
└── README.md             # Documentation
```

## Usage

1. **Upload Image**: Use the file uploader to select an image
2. **Classify**: Click "Classify Waste" to get predictions
3. **View Results**: See the predicted class and confidence score
4. **Logs**: All classifications are automatically logged to CSV

## Development

This MVP is built on the best models from the full development codebase:
- CNN model with 94.2% validation accuracy
- EfficientNet-B0 architecture
- 5 waste classes: Glass, Metal, Other, Paper, Plastic
