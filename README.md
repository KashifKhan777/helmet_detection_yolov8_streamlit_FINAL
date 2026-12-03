# Helmet Detection — YOLOv8 + Streamlit

This repository contains the deployment version of the helmet-detection project.

## Required structure

```text
helmet_detection_yolov8_complete_project/
├── app.py
├── requirements.txt
├── packages.txt
├── runtime.txt
├── README.md
├── .gitignore
├── models/
│   └── best.pt
└── notebook/
    └── helmet_detection_yolov8.ipynb
```

## Model

The trained YOLOv8 model produced by the final 20-epoch training run is:

```text
models/best.pt
```

The application does not train anything. It only loads `best.pt` and performs inference.

## Streamlit deployment

Use `app.py` as the Streamlit main file.

Before deployment, verify that `models/best.pt` is present in the GitHub repository.

## Why packages.txt is included

The Streamlit deployment previously failed with:

```text
ImportError: libGL.so.1: cannot open shared object file
```

`packages.txt` installs the required Linux libraries for OpenCV/Ultralytics.

## Why runtime.txt is included

The deployment is pinned to Python 3.11 for better compatibility with the YOLO/Ultralytics dependency stack.

## Local run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## GitHub security

Do not upload Roboflow API keys, passwords, `.env` files, or other secrets.

The notebook included in this deployment package has any literal Roboflow API-key assignment replaced with a placeholder.

## Important

The `best.pt` model is a binary file and is not recreated by the deployment code. It must be copied from your completed Colab training run:

```text
/content/runs/helmet_yolov8n/weights/best.pt
```

Then place it at:

```text
models/best.pt
```
