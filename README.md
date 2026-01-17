# Crop Disease Detection System

##  Project Overview
This project is a **Crop Disease Detection System** that uses **Deep Learning (DenseNet-based CNN)** to identify diseases in crop leaves from images.  
It is built using **Python**, **TensorFlow**, and deployed through a **Flask web application**.

The system helps in early detection of crop diseases, which can assist farmers and agricultural experts in taking timely preventive actions.

---

##  Technologies Used

- **Programming Language:** Python 3.10.18  
- **Deep Learning Framework:** TensorFlow 2.19.0
- **Model Architecture:** DenseNet-based CNN  
- **Web Framework:** Flask  
- **Environment Management:** Anaconda (conda)  

All required packages and their versions are listed in `requirements.txt`.

---

##  Project Structure
```
AGRI_PROJECT_LATEST/
│
├── .vscode/ # VS Code configuration
│
├── models/ # Trained ML/DL models
│ ├── binary_model.tflite
│ ├── DensenetModel.h5
│ ├── soyabean_multiclass_model.h5
│ └── soyabean_multiclass_model.tflite
│
├── static/ # Static frontend assets
│ ├── images/
│ ├── Agrihub_logo.png
│ ├── Layout_BackgndImage.png
│ ├── Layout_Sample.jpg
│ ├── sample_image_1.jpg
│ ├── sample_image_2.jpg
│ ├── sample_image_3.jpg
│ │── TestingBackgroundRemoval.png
│ └── custom_scripts.js
│
├── templates/ # HTML templates
│ ├── error.html
│ ├── home.html
│ └── predict.html
│
├── Traning/ # Model training scripts / notebooks
│
├── .gitignore
├── app.py # Flask application entry point
├── Dockerfile # Docker configuration
├── Procfile # Deployment configuration
├── requirements.txt # Python dependencies (primary)
├── requirements1.txt # Alternate dependency list
├── runtime.txt # Runtime specification
├── SizeReducer.py # Model/image size optimization script
└── README.md # Project documentation
```


---

## Logical Mapping (Simplified View)

For understanding purposes, the project logically maps to:
```
crop-disease-detection/
│
├── app.py → Flask backend
├── models/ → Trained DenseNet-based models
├── static/ → CSS, JS, images
├── templates/ → HTML files
├── requirements.txt → Dependencies
└── README.md → Documentation
```


---

## Environment Setup (Using Anaconda)

### 1. Create Conda Environment
```bash
conda create -n crop-disease python=3.10.18
```
### 2. Activate Environment
```bash
conda activate crop-disease
```
### 3. Install Dependencies
```bash
pip install -r requirements.txt
```
### Running the Application
```
python app.py
```
Open browser and visit:
```
http://127.0.0.1:5000/
```

---

## Application Workflow

1. User uploads a crop leaf image.  
2. Image preprocessing is applied.  
3. Selected DenseNet-based model performs prediction.  
4. Disease classification result is displayed on the UI.

---

## Model Details

- **Architecture:** DenseNet-based CNN  
- **Formats Supported:** `.h5`, `.tflite`  
- **Use Cases:** Multiclass crop disease classification  
- **Framework:** TensorFlow  

---

## License
This project is intended for academic and research purposes only.
