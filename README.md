# FitVision AI 👁️💪
### Intelligent Human Movement Analysis & Body Measurement System

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-green?logo=opencv)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Pose%20Estimation-orange)
![Status](https://img.shields.io/badge/Status-In%20Development-yellow)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

**FitVision AI** is a computer vision project designed to analyze human body movements, estimate body posture, and explore automated body measurements using artificial intelligence.

The system uses camera input, computer vision, and pose estimation to identify human body landmarks and extract meaningful movement information.

The long-term goal is to develop an intelligent fitness analysis system capable of measuring physical attributes, monitoring exercise movements, and providing useful fitness insights without requiring specialized measurement equipment.

---

## 🎯 Project Vision

To build an AI-powered computer vision system that transforms an ordinary camera into an intelligent fitness analysis tool.

FitVision AI aims to make movement analysis and basic body measurement more accessible through computer vision.

## ✨ Core Features

### 1. Human Detection
- Detect humans through camera input.
- Process real-time video frames.
- Identify human presence in the camera view.

### 2. Pose Estimation
- Detect important body landmarks.
- Track body joints and skeletal structures.
- Identify body positioning.
- Analyze relationships between body landmarks.

### 3. Movement Analysis
- Track body movements.
- Analyze joint positions.
- Explore exercise movement recognition.
- Identify movement patterns.

### 4. Body Measurement
Planned measurement capabilities include:
- Height estimation.
- Body proportions.
- Limb length estimation.
- Distance between selected body landmarks.
- Other camera-based physical measurements.

### 5. Fitness Intelligence
Future capabilities:
- Exercise recognition.
- Repetition counting.
- Posture correction.
- Movement quality analysis.
- Personalized fitness insights.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OpenCV | Image and video processing |
| MediaPipe | Human pose estimation |
| NumPy | Numerical computation |
| LiteRT | Lightweight model inference |
| Matplotlib | Data visualization |

---

## 📁 Project Structure

```text
fitvision-ai/
│
├── models/
│   └── pose_landmarker_full.task
│
├── scripts/
│   └── download_model.py
│
├── src/
│   ├── detection/
│   ├── pose/
│   ├── measurement/
│   ├── movement/
│   └── utils/
│
├── tests/
│
├── data/
│
├── requirements.txt
│
├── README.md
│
└── .gitignore
```

*The structure represents the intended organization of the project and can evolve as development progresses.*

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/Vincentmumo-byte/fitvision-ai.git
```

### 2. Enter the project directory

```bash
cd fitvision-ai
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Download the pose estimation model

```bash
python scripts/download_model.py
```

---

## 🧠 How It Works

FitVision AI follows a computer vision processing pipeline.

```text
        CAMERA INPUT
             |
             v
       VIDEO CAPTURE
             |
             v
      IMAGE PROCESSING
             |
             v
       HUMAN DETECTION
             |
             v
       POSE ESTIMATION
             |
             v
      LANDMARK EXTRACTION
             |
             v
      MOVEMENT ANALYSIS
             |
             v
     BODY MEASUREMENT
             |
             v
       FITNESS INSIGHTS
```

### Pose Estimation

The system uses pose estimation to identify body landmarks such as:

- Nose
- Shoulders
- Elbows
- Wrists
- Hips
- Knees
- Ankles

These landmarks can be used to calculate distances, joint angles, body proportions, and movement patterns.

### Height Estimation

One of the major development objectives is estimating human height using camera-based measurements.

This requires more than simply counting pixels between the head and feet.

The system will explore:
- Camera calibration.
- Camera-to-subject distance.
- Perspective correction.
- Landmark accuracy.
- Pixel-to-real-world scale conversion.

The objective is to develop a reliable measurement pipeline and evaluate its accuracy against real measurements.

---

## 🚀 Development Roadmap

- [x] Python environment setup.
- [x] OpenCV installation and testing.
- [x] Initial human detection experiments.
- [x] MediaPipe pose model setup.
- [x] Pose Landmarker model acquisition.
- [ ] Real-time pose detection pipeline.
- [ ] Body landmark visualization.
- [ ] Height estimation algorithm.
- [ ] Body proportion analysis.
- [ ] Movement tracking.
- [ ] Exercise recognition.
- [ ] Fitness performance analytics.
- [ ] User interface development.
- [ ] Model evaluation and optimization.

---

## 🔬 Research & Development

FitVision AI is being developed with an emphasis on practical computer vision and machine learning.

Areas of exploration include:

1. Human pose estimation.
2. Geometric computer vision.
3. Image processing.
4. Camera calibration.
5. Machine learning.
6. Real-time inference.
7. Biomechanics and movement analysis.

An important engineering objective is to distinguish between estimated measurements and medically or physically validated measurements.

---

## 💻 Hardware Requirements

Development environment:

- Operating System: Windows/Linux.
- Python 3.x.
- Webcam or camera.
- Minimum 8 GB RAM recommended.
- CPU-based inference supported, depending on model performance.

A dedicated GPU is not required for the initial development stages.

---

## 🔐 Privacy

FitVision AI is intended to prioritize user privacy.

Future implementations should:
- Process camera input locally where possible.
- Avoid unnecessary storage of camera footage.
- Obtain permission before accessing camera devices.
- Protect any stored user measurement data.

---

## 👨‍💻 Developer

**Vincent Mumo**

Computer Science & Mathematics Student | Aspiring AI/ML Engineer

GitHub: [Vincentmumo-byte](https://github.com/Vincentmumo-byte)

---

## 📜 License

This project is intended to be released under the MIT License. Add a `LICENSE` file to the repository before distributing it under that license.

---

### Building the future of intelligent fitness through computer vision. 🚀

**FitVision AI — See Movement. Understand the Body. Measure Intelligence.**
