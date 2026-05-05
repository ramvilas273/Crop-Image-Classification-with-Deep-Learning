# 🌿 Crop Image Classification

A Deep Learning project that classifies crop images into one of **140 crop categories** using a Convolutional Neural Network (ResNet18).

This project includes a **Streamlit web application** where users can upload an image and get instant crop predictions.

---

## 🚀 Project Overview

Crop classification is important in agriculture for:
- Crop monitoring 🌱  
- Yield prediction 🌾  
- Smart farming 🚜  

This project uses a **pretrained ResNet18 model** to accurately classify crop images.

---

## 📁 Dataset

Dataset used:  
https://www.kaggle.com/datasets/omrathod2003/140-most-popular-crops-image-dataset

### Details:
- 140 crop classes  
- RGB images resized to 224x224  
- Suitable for deep learning models  

---

## ⚙️ Workflow

1. Data Loading  
2. Image Preprocessing  
3. Model Building (ResNet18)  
4. Model Training  
5. Model Evaluation  
6. Model Saving  
7. Deployment using Streamlit  

---

## 🧠 Model Details

- Model: ResNet18 (Custom trained)  
- Framework: PyTorch  
- Input Size: 224x224 RGB images  
- Output: Crop Class Label  

---

## 💻 Streamlit App

The app allows users to:

- Upload crop images  
- View the uploaded image  
- Get instant predictions  

---

## ▶️ How to Run

### 1. Clone Repository
```bash
git clone https://github.com/your-username/crop-classification.git
cd crop-classification
```

### 2. Install Requirements
```bash
pip install -r requirements.txt
```

### 3. Run App
```bash
streamlit run app.py
```

---

## 📦 Required Files

- `app.py`  
- `crop_model_data.pkl`  
- `model_training.ipynb`  

---

## 🛠️ Tech Stack

- Python  
- PyTorch  
- Torchvision  
- NumPy  
- PIL  
- Streamlit  

---

## 📈 Features

- Deep Learning-based classification  
- 140 crop classes  
- Real-time prediction  
- Simple UI  

---

## 📌 Future Improvements

- Improve model accuracy  
- Add top-3 predictions  
- Deploy on cloud  
- Add mobile support  

---

## 👨‍💻 Author

**Ram Vilas**  
Data Science & AI Enthusiast  

---

## ⭐ Support

If you like this project, give it a ⭐ on GitHub!
