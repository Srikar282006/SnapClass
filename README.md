# 🎓 Intelligent Attendance System

<p align="center">
  <img src="https://img.shields.io/badge/AI-Powered-blueviolet?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Face%20Recognition-Enabled-success?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Voice%20Recognition-Enabled-orange?style=for-the-badge"/>
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-red?style=for-the-badge"/>
</p>

<p align="center">
  An AI-powered attendance management system that automates classroom attendance using
  <b>Face Recognition</b> and <b>Voice Recognition</b>, eliminating manual attendance processes.
</p>

---

## 📌 Overview

The Intelligent Attendance System is a smart classroom solution that leverages Artificial Intelligence and Machine Learning to automate attendance tracking.

Teachers can capture classroom photos or use voice-based attendance, and the system automatically identifies enrolled students, marks attendance, and stores records in the cloud.

The platform provides:

- 📷 Face-based Attendance
- 🎤 Voice-based Attendance
- 👨‍🏫 Teacher Dashboard
- 👨‍🎓 Student Dashboard
- 📊 Attendance Analytics
- ☁️ Cloud Database Integration
- 🔐 Secure Authentication

---

# ✨ Features

## 👨‍🏫 Teacher Features

### 📸 Face Attendance
- Upload classroom photos
- Detect multiple faces
- Recognize enrolled students
- Auto-generate attendance logs

### 🎤 Voice Attendance
- Record student voice
- Speaker identification
- Match voice embeddings
- Mark attendance automatically

### 📚 Subject Management
- Create subjects
- Generate unique subject codes
- Share enrollment codes
- Manage enrolled students

### 📊 Attendance Records
- View attendance history
- Attendance statistics
- Subject-wise reports
- Present/Absent summaries

---

## 👨‍🎓 Student Features

### 🔐 Face Login
- Login using facial recognition
- No username/password required

### 🎙 Voice Enrollment
- Optional voice profile registration
- Used for voice attendance

### 📚 Subject Enrollment
- Join subjects using subject code
- View enrolled courses
- Unenroll from courses

### 📈 Attendance Tracking
- Total Classes
- Attended Classes
- Attendance Percentage

---

# 🏗 System Architecture

```text
Student Face/Voice
        │
        ▼
 AI Recognition Engine
 ├── Face Recognition
 ├── Voice Recognition
 └── Attendance Prediction
        │
        ▼
 Streamlit Web Application
        │
        ▼
      Supabase
 ├── Students
 ├── Teachers
 ├── Subjects
 ├── Enrollments
 └── Attendance Logs
```

---

# 🧠 AI Components

## Face Recognition

The system uses facial embeddings to uniquely identify students.

### Workflow

1. Capture Face
2. Extract Face Embeddings
3. Compare Against Database
4. Predict Student Identity
5. Mark Attendance

---

## Voice Recognition

The system generates voice embeddings from recorded speech.

### Workflow

1. Record Audio
2. Extract Voice Embeddings
3. Compare With Registered Profiles
4. Identify Student
5. Mark Attendance

---

# 🛠 Tech Stack

## Frontend

- Streamlit
- HTML
- CSS

## Backend

- Python
- Supabase

## Database

- PostgreSQL (Supabase)

## Machine Learning

- Face Recognition
- Dlib
- Scikit-Learn
- Resemblyzer
- Librosa
- NumPy
- Pandas

## AI/ML

- Face Embeddings
- Voice Embeddings
- Similarity Matching
- Classification Models

---

# 📂 Project Structure

```text
Intelligent-Attendance-System/
│
├── app.py
│
├── src/
│   ├── components/
│   ├── database/
│   ├── pipelines/
│   ├── screens/
│   ├── ui/
│   └── utils/
│
├── models/
│
├── assets/
│
├── requirements.txt
│
└── README.md
```

---

# 🗄 Database Schema

## Students

| Field |
|---------|
| student_id |
| name |
| face_embedding |
| voice_embedding |

---

## Teachers

| Field |
|---------|
| teacher_id |
| username |
| password |
| name |

---

## Subjects

| Field |
|---------|
| subject_id |
| subject_code |
| name |
| section |
| teacher_id |

---

## Attendance

| Field |
|---------|
| attendance_id |
| student_id |
| subject_id |
| timestamp |
| is_present |

---

# 🚀 Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/intelligent-attendance-system.git
```

```bash
cd intelligent-attendance-system
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Windows

```bash
venv\Scripts\activate
```

### Linux/Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Configure Environment

Create:

```env
SUPABASE_URL=YOUR_URL
SUPABASE_KEY=YOUR_KEY
```

---

## Run Application

```bash
streamlit run app.py
```

---

# 📷 Screenshots

### Teacher Dashboard

- Subject Management
- Attendance Analytics
- Face Attendance
- Voice Attendance

### Student Dashboard

- Face Login
- Subject Enrollment
- Attendance Tracking

---

# 🔮 Future Enhancements

- 📱 Mobile Application
- 🌐 Multi-Camera Attendance
- 📊 Advanced Analytics Dashboard
- 🤖 Generative AI Attendance Assistant
- 🔔 Real-Time Notifications
- 📄 Attendance PDF Reports
- ☁️ Cloud Deployment

---

# 🎯 Key Highlights

✅ Face Recognition Attendance

✅ Voice Recognition Attendance

✅ Real-Time Student Identification

✅ Secure Authentication

✅ Subject Enrollment System

✅ Attendance Analytics

✅ Cloud Database Integration

✅ AI-Powered Automation

---

# 👨‍💻 Author

## Srikar Madabhushani

AI Engineer | Full Stack Developer

### Connect With Me

- LinkedIn: www.linkedin.com/in/srikar-acharya-madabhushani-29ba87344
- Email: srikarmach@gmail.com

---

<p align="center">
  <b>Built with ❤️ using AI, Machine Learning, and Full Stack Development</b>
</p>
