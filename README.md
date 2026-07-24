# What's Up Bongbong 2 🐾

**Repository:** [https://github.com/KyungPilKang/what-s-up-bongbong2](https://github.com/KyungPilKang/what-s-up-bongbong2)  
**Description:** A companion safety solution for pets, powered by object detection and multimodal language models.

---

## 📖 Overview

**What's Up Bongbong 2** is a home CCTV monitoring assistant that works alongside pet owners to ensure the safety of pets left alone at home.  
Leveraging **YOLO object detection** for real-time monitoring and **multimodal LLMs** for anomaly detection, this project acts as an intelligent co-pilot for home surveillance.

---

## 🎯 Background & Purpose

- **"Bongbong"** is the name of one of our team members’ dogs.  
- Many pet owners rely on home CCTVs to keep their pets safe, but it's impractical to watch the footage all the time.
- This project supplements that monitoring process, detecting unusual situations in real-time and notifying owners.

---

## 🛠 Tech Stack

| Category            | Technologies |
|---------------------|--------------|
| **OS**              | Windows Server 2016 |
| **Dashboard**       | Java 1.8+, Tomcat 9+, Python 3.13, FastAPI 0.115.11, MSSQL |
| **Object Detection**| Ultralytics YOLOv8n |
| **LLM Framework**   | Ollama |
| **Anomaly Detection Models** | YOLOv8n, openbmb/minicpm-o2.6:8, qwen2.5vl:7b, llava:7b |

---

## 🏗 Architecture

> **Core Idea:**  
> 1. Real-time object detection via YOLO  
> 2. Detected pet regions analyzed by multimodal LLMs  
> 3. Ensemble decision-making for reliable anomaly detection

**Workflow:**
1. **Camera Registration & ROI Setup**
   - Supports any RTSP-enabled camera.
   - Define detection regions using top-left and bottom-right coordinates as percentages.
   - YOLO detects pets **only within the ROI**.
   
2. **Pet Risk Detection**
   - YOLO handles **fast, real-time** detection.
   - Multimodal LLMs provide **detailed context** for each detected pet.
   - Custom rules (`barking`, `falling`, `dangerous object ingestion`, etc.) can be set with sensitivity levels.
   
3. **Alarm System**
   - If **≥2 out of 3 LLM models** detect an anomaly, an alarm is triggered.
   - View historical alarms with timestamp, image, and decision result.
   - Optionally send alarms to Slack via Webhook.

---

## 🚀 Installation & Execution

### 1️⃣ Database Setup
Install **MSSQL Server** and import the DDL from:  
[`bongbong2_mssql_ddl`](https://github.com/KyungPilKang/what-s-up-bongbong2/tree/main/bongbong2_mssql_ddl)

### 2️⃣ Backend
```bash
cd bongbong2_python
uvicorn run main:app --host 0.0.0.0 --port 28081
```

### 3️⃣ AI Process
```bash
cd bongbong2_python
python run_abnormal_detector.py
```

### 4️⃣ Frontend
Import the `bongbong2` directory into **Eclipse**.  
Run the project and open:

```
http://localhost:8000
```

## 📊 Key Features

- **Customizable Detection Rules** – Define custom names, conditions, and sensitivity levels.
- **ROI-based Detection** – Limit object detection to user-defined areas.
- **Model Ensemble** – Combines YOLO with 3 multimodal LLMs for higher accuracy.
- **Slack Integration** – Receive real-time alerts on your mobile device.
- **Flexible Setup** – Works with any RTSP-supported home CCTV.

## 📈 Benefits & Use Cases
- Provides real-time, AI-assisted pet monitoring without the need for constant manual observation.  
- Simple deployment with just a home CCTV and a GPU-equipped PC.  
- Easily adaptable to various pet environments through ROI configuration and customizable prompts.  

**Applicable in:**  
- Pet owners’ homes  
- Pet hotels and shelters  
- Veterinary clinics  

---

## 🔮 Future Roadmap
- *What's Up Bongbong 3*: Mobile app integration for instant alarm notifications.  
- Expanded support for CCTV protocols beyond RTSP.  
- Improved MLOps integration for fine-tuning open-source models.  

---

## ⚠ Limitations
- Currently supports only RTSP-enabled cameras.  
- Performance is highly dependent on user-defined detection rules.  
- No fine-tuning yet — uses pre-trained open-source models only.  

---

## 🏆 Innovation & Differentiation
- Instant compatibility with any RTSP-enabled home CCTV.  
- Customizable anomaly detection using ROI and LLM prompts.  
- Ensemble of three multimodal LLMs for more accurate anomaly detection.  

---

## 📜 License
- **AGPL-3.0 License**: This [OSI-approved](https://opensource.org/license) open-source license is perfect for students, researchers, and enthusiasts. It encourages open collaboration and knowledge sharing.