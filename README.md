# Drishti-2W AI

### AI-Powered Road Object Detection and Basic Hazard Assessment

**Hackathon Theme:** Theme 2 – Protecting Two-Wheeler Riders and Pedestrians

**Project Type:** Artificial Intelligence / Software Prototype

**Project Stage:** Working Proof of Concept (PoC)

---

## 🌐 Live Demo

**Deployed Website:** [https://drishti-2w-ai.onrender.com](https://drishti-2w-ai.onrender.com)

The application allows users to upload recorded road videos and view AI-based object detection results through a web dashboard.

---

## 1. Problem Statement

Two-wheeler riders and pedestrians are vulnerable road users. Identifying surrounding road users and possible hazards is important for improving road safety awareness.

Drishti-2W AI explores how computer vision can help identify road objects and highlight potential visual concerns in recorded road videos.

## 2. Proposed Solution

Drishti-2W AI is an AI-powered road video analysis prototype.

It uses the YOLO object detection model and OpenCV to identify road users such as:

- People
- Bicycles
- Cars
- Motorcycles
- Buses
- Trucks

The system also applies a basic experimental visual risk analysis method and presents the results through a web dashboard.

## 3. Key Features

- Recorded road video upload
- Video preview
- AI-based road object detection
- Experimental visual risk classification
- Object detection statistics
- Average detection confidence
- Risk distribution chart
- Downloadable CSV analysis report
- Responsive web interface

## 4. Technologies Used

| Technology | Purpose |
| ---------- | ------- |
| Python | Backend development |
| Flask | Web application |
| YOLO | Object detection |
| OpenCV | Video processing |
| NumPy | Numerical operations |
| HTML | Web structure |
| CSS | Website styling |
| JavaScript | Frontend interaction |
| Chart.js | Risk visualization |

## 5. System Workflow

1. User uploads a recorded road video.
2. Flask receives the video.
3. OpenCV reads the video frames.
4. YOLO identifies road objects.
5. The risk analyzer evaluates detected object sizes relative to the frame.
6. The application calculates detection statistics.
7. Results are displayed on the dashboard.
8. User can download the analysis report.

## 6. Project Architecture

```text
Drishti-2W-AI/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── detection/
│   ├── detector.py
│   ├── risk_analyzer.py
│   ├── tracking.py
│   ├── audio_alert.py
│   └── video_processor.py
├── templates/
│   └── index.html
├── static/
│   ├── css/
│   ├── js/
│   └── uploads/
├── sample_videos/
└── results/
```

## 7. Installation and Execution

### Requirements

- Python 3.12 or compatible version
- VS Code
- Internet connection for initial package and model download

### Step 1: Clone the repository

```bash
git clone https://github.com/chinmaya-sri/Drishti-2W-AI.git
cd Drishti-2W-AI
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Run the application

```bash
python app.py
```

### Step 6: Open the website

```text
http://127.0.0.1:5000/
```

## 8. Results and Testing

The prototype has been tested with recorded road video input.

The object detection module identifies supported road object categories and provides confidence values.

The dashboard presents:

- Total video frames
- Processed frames
- Object detection counts
- Average detection confidence
- Risk-level frame counts
- Risk distribution chart

Detection counts represent detections across sampled frames, not unique physical objects.

## 9. Limitations

- The current prototype analyzes recorded videos rather than providing a validated live riding assistance system.
- Risk classification uses object bounding-box size relative to the video frame.
- It does not calculate actual distance or predict collisions.
- Detection quality may vary with lighting, camera angle, image quality and object occlusion.
- Object tracking is currently a basic frame-level implementation.
- The audio alert module is not yet integrated into the video-processing workflow.

## 10. Future Enhancements

- Real-time camera integration in controlled environments
- Improved distance estimation
- More advanced object tracking
- Validated collision-risk prediction
- Integrated audio alert workflow
- Mobile dashboard
- Testing across different road and lighting conditions

## 11. Road Safety Impact

Drishti-2W AI explores the use of artificial intelligence and computer vision to improve awareness of surrounding road users.

It aims to support research into technology-assisted road safety for two-wheeler riders and pedestrians.

Future evaluation will compare detection results with manually labelled video frames and assess detection performance and processing time.

## 12. Safety Disclaimer

This is an experimental student prototype for research and controlled demonstrations.

It is not a certified road safety device, does not provide validated collision warnings, and must not replace rider attention or safe road behaviour.

## 13. Project Status

**Stage:** Working Proof of Concept (PoC)

**Development:** Core video processing, object detection and web dashboard implemented.

**Deployment:** Public website deployed on Render.

Further testing and improvements are planned.

## 14. Project Links

- **GitHub Repository:** [Drishti-2W AI – GitHub](https://github.com/chinmaya-sri/Drishti-2W-AI)
- **Live Website:** [Drishti-2W AI – Live Demo](https://drishti-2w-ai.onrender.com)
- **Demo Video:** [Watch Demo Video](https://drive.google.com/file/d/1YVppJtsaQx4Q2RgrzyyD5ySCRIxmbM0T/view?usp=sharing)
- **Pitch Deck:** [View Card 04 Pitch Deck](https://docs.google.com/presentation/d/1Zt6wcreYtWG7WSFRSl69bSeDQwKkNHfX/edit?usp=sharing&ouid=105782720609549142953&rtpof=true&sd=true)

---

**Developed as a student road-safety prototype for the Hackathon.**
