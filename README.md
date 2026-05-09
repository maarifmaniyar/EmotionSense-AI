# EmotionSense AI

EmotionSense AI is a cloud-based real-time facial emotion detection platform developed using Flask, AWS Rekognition, and Python.

The system analyzes facial expressions from uploaded images and live webcam feeds to detect emotions such as:

- Happy
- Sad
- Angry
- Calm
- Surprised
- Confused

---

# Features

## Real-Time Emotion Detection
Detect emotions instantly using live webcam streaming.

## Image Upload Analysis
Upload images and analyze facial emotions using AWS Rekognition.

## Multi-Face Detection
Supports detection of multiple faces simultaneously.

## AWS Cloud AI Integration
Powered using Amazon Rekognition cloud services.

## Professional AI Dashboard
Modern cyber-themed responsive UI.

## Live Confidence Analysis
Displays emotion confidence percentages in real time.

---

# Technologies Used

- Python
- Flask
- AWS Rekognition
- Boto3
- OpenCV
- HTML
- CSS
- JavaScript

---

# Project Architecture

User Interface → Flask Backend → AWS Rekognition → Emotion Analysis → Results Dashboard

---

# Installation Guide

## Clone Repository

```bash
git clone https://github.com/maarifmaniyar/EmotionSense-AI.git
```

## Open Project

```bash
cd EmotionSense-AI
```

## Create Virtual Environment

```bash
python -m venv venv
```

## Activate Environment

### Windows

```bash
source venv/Scripts/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Configure AWS

```bash
aws configure
```

Add:
- AWS Access Key
- AWS Secret Key
- Region: ap-south-1

## Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

---

# AWS Services Used

- Amazon Rekognition
- AWS IAM
- AWS SDK (Boto3)

---

# Future Enhancements

- User Authentication
- PDF Report Generation
- AI Analytics Dashboard
- Cloud Storage
- Admin Panel
- Deployment on AWS EC2

---

# Developer

Developed by Maarif Maniyar
