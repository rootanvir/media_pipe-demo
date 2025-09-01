# MediaPipe Python Projects Documentation

## Table of Contents
1. [Overview](#overview)
2. [Project Files](#project-files)
3. [File Details](#file-details)
    - [backGroundRemover.py](#1-backgroundremoverpy)
    - [faceMesh.py](#2-facemeshpy)
    - [object(intial=shoe).py](#3-objectinitialshoepy)
    - [bodyTracking.py](#4-bodytrackingpy)
    - [fingerLandMark.py](#5-fingerlandmarkpy)
    - [face.py](#6-facepy)
    - [Holistic(combined).py](#7-holisticcombinedpy)
4. [Requirements](#requirements)
5. [Installation](#installation)
6. [Usage](#usage)
7. [License](#license)

---

## Overview
This repository contains Python scripts using **MediaPipe** for real-time computer vision tasks including:
- Face detection and face mesh tracking
- Hand landmark detection
- Full body pose tracking
- 3D object detection
- Background removal
- Combined holistic tracking (face + hands + body)

The scripts are designed for **real-time webcam input** and can be used for AR applications, gesture recognition, and virtual backgrounds.

---

## Project Files

| File Name                      | Purpose                                     |
|--------------------------------|---------------------------------------------|
| `backGroundRemover.py`          | Remove or replace background in real-time   |
| `faceMesh.py`                   | Detect detailed facial landmarks            |
| `object(intial=shoe).py`        | 3D object detection (Objectron)             |
| `bodyTracking.py`               | Full body pose tracking                      |
| `fingerLandMark.py`             | Hand landmark detection                      |
| `face.py`                       | Face detection with bounding boxes          |
| `Holistic(combined).py`         | Combined tracking of face, hands, and pose |

---

## File Details

### 1. `backGroundRemover.py`
**Purpose:**  
Removes or replaces the background in real-time using MediaPipe Selfie Segmentation.

**Features:**  
- Tracks only the person in the frame.  
- Replaces background with a solid color or custom image.  
- Real-time processing with smooth performance.

**Usage:**  
```bash
python backGroundRemover.py
