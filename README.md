# MediaPipe Computer Vision Project

A collection of Python scripts utilizing MediaPipe for real-time computer vision tasks including face tracking, hand tracking, body pose detection, and more.

---

## 📋 Project Overview

This project implements various computer vision capabilities using Google's MediaPipe framework. All scripts perform real-time detection using webcam input with live visualization.

---

## 🚀 Features & Scripts

| Script | Purpose | Key Features |
|--------|---------|--------------|
| `backGroundRemover.py` | Background removal/replacement | Person tracking, Custom background support, Real-time performance |
| `faceMesh.py` | Facial landmark detection | 468 facial landmarks, Real-time AR capabilities, Detailed facial analysis |
| `object(intial=shoe).py` | 3D object detection | 3D bounding boxes, Multi-object detection, 3D orientation tracking |
| `bodyTracking.py` | Full-body pose tracking | 33 body landmarks, Fitness/yoga applications, Motion analysis |
| `fingerLandMark.py` | Hand landmark detection | 21 landmarks per hand, Multi-hand support, Gesture recognition |
| `face.py` | Face detection | Bounding box detection, Multi-face support, Confidence scoring |
| `Holistic(combined).py` | Combined tracking | Face + hands + body, Multi-modal tracking, Full-body analysis |

---
### Package Details

- **OpenCV (`opencv-python`)**: Computer vision operations and video processing
- **MediaPipe (`mediapipe`)**: Google's framework for multimodal ML pipelines
- **NumPy (`numpy`)**: Numerical operations and array processing
---

## 🛠️ Installation

### Prerequisites
- Python 3.7 or higher  
- Webcam for real-time detection  

### Required Packages
Install these packages before running any script:

```bash
pip install opencv-python
pip install mediapipe
pip install numpy
```

---

## 🎯 Script Execution

Each script will:

1. Initialize your webcam
2. Process frames in real-time
3. Display results with visual annotations
4. Press `q` or `ESC` to quit the application

---

## 🔧 Customization

Most scripts include configurable parameters such as:

- Confidence thresholds
- Visualization options
- Processing modes
- Output customization

---

## 📝 Notes

- Performance may vary based on hardware capabilities
- For best results, ensure good lighting conditions
- Some features may require additional model files (included in MediaPipe)



