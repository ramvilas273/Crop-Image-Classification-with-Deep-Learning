import streamlit as st
import joblib
import torch
import torchvision.transforms as transforms
from torchvision import models
from PIL import Image
import io

model_data = joblib.load("crop_model_data.pkl")

model = models.resnet18(pretrained=False)

model.fc = torch.nn.Linear(model.fc.in_features, len(model_data["class_to_idx"]))
model.load_state_dict(model_data["model_state_dict"])
model.eval()

idx_to_class = {v: k for k, v in model_data["class_to_idx"].items()}

transforms = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406],[0.229, 0.224, 0.225])
])

st.title("🌿Crop Image Classifier🌿")

st.markdown("Upload an crop image and the model will predict which crop it is.")

uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded Image", use_column_width=True)

    input_tensor = transforms(image).unsqueeze(0)

    with torch.no_grad():
        output = model(input_tensor)
        _, predicted_idx = torch.max(output, 1)
        class_name = idx_to_class[predicted_idx.item()]

    st.success(f"Predicted Crop:  🌾{class_name}🌾")
