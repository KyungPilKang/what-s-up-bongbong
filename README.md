
# 🐶 What's Up BongBong (와썹 봉봉)

> **AI Speaker-based Pet Care Solution for Abnormal Sound Detection**  
> Detect abnormal situations of pets in real time using AI-powered voice recognition and IoT devices.

---

## 📌 Project Overview

**What's Up BongBong** is an AI-based IoT solution designed to monitor pets when their owners are away.  
By continuously analyzing surrounding sounds, the system detects abnormal situations and notifies the owner in real time.

This project focuses not only on detection, but also on **continuous model improvement through real-world feedback**.

---

## 🎯 Key Features

- 🎧 Real-time audio monitoring using AI Speaker
- 🤖 Abnormal sound detection with deep learning
- 🚨 Instant Slack notification on abnormal events
- 📊 Admin Dashboard for monitoring & feedback
- 🔁 Continuous model fine-tuning and deployment

---

## 🧠 AI Model

- **Model**: Facebook (META) `wav2vec 2.0`
- **Task**: Audio classification (Normal / Abnormal)
- **Inference Environment**:
  - Home CCTV or Any IoT Speaker
  - Edge-based real-time inference

---

## 🗂️ Dataset

### Primary Datasets
- **AI Hub**
  - Emergency sound/audio dataset
  - Urban sound dataset

### Supplementary Dataset
- **Kaggle**
  - Audio Cats and Dogs dataset

### Data Strategy
- Binary classification (Normal / Abnormal)
- Abnormal case enhancement using external datasets
- Incremental improvement of Normal data based on client feedback

---

## 🏗️ System Architecture

```
[ IoT Speaker ]
      │
      ▼
(Audio Capture & AI Inference)
      │
      ▼
[ Abnormal Detection ]
      │
      ├─ Slack Notification
      │
      ▼
[ Admin Dashboard ]
      │
      ├─ Event Review
      ├─ False Positive Feedback
      ├─ Model Fine-Tuning
      ▼
[ Updated AI Model ]
```

---

## 🖥️ Admin Dashboard

### Main Functions
1. Display abnormal event timestamps and snapshots
2. Review detected abnormal situations
3. Mark false positives
4. Provide feedback to AI model
5. Fine-tune and switch models after retraining

---

## 🔔 Notification System

- **Slack Message Alert**
  - Real-time notification to pet owners
  - Event-based alerting system

---

## 🧰 Tech Stack

### AI / ML
- Python
- PyTorch
- wav2vec 2.0

### Data
- AI Hub
- Kaggle

### Backend & Integration
- Slack API
- Web-based Admin Dashboard

---

## 👥 Team Project

This project was developed as a **team-based project**, covering:
- AI model development / Dataset engineering
- Dashboard & feedback pipeline design

Each team member contributed across both **AI research and system implementation**, aiming to build a practical and deployable AI solution.

---

## 🌱 Future Improvements

- Multi-pet sound classification
- Expanded abnormal sound categories
- Mobile app integration
- Cloud-based model management
