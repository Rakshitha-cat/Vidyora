# 🌐 VIDYORA – AI-Powered Vernacular Learning Platform

### Learn Beyond Language 🚀

VIDYORA is an AI-powered vernacular education platform designed to make learning accessible to students through multiple regional languages. It helps learners understand educational concepts, translate content, access AI-generated lessons, and test their knowledge through interactive quizzes.

The platform aims to reduce language barriers in education by combining Artificial Intelligence, language translation, and interactive learning tools.

---

## 🌟 Live Demo

🔗 **Deployed Application:**  
https://vidyora-hphl.onrender.com/

---

## 🎯 Problem Statement

Many students face difficulties understanding educational content because of language barriers. Most online educational resources are primarily available in English, making learning challenging for students who are more comfortable with regional languages.

VIDYORA addresses this problem by providing a multilingual learning environment with AI-powered educational assistance.

---

## 🎯 Objectives

- Provide educational content in multiple regional languages.
- Reduce language barriers in digital education.
- Generate AI-powered lessons based on user input.
- Provide interactive quizzes to improve understanding.
- Make learning simple, accessible, and engaging.
- Support personalized learning experiences.

---

## ✨ Key Features

### 1. 🌍 Multilingual Translation
- Translate educational content between different languages.
- Supports English, Telugu, Tamil, Hindi, Kannada, Malayalam, Bengali, and Marathi.
- Helps students understand concepts in their preferred language.

### 2. 🤖 AI-Powered Lessons
- Generate educational lessons using AI.
- Simplify complex topics.
- Provide learner-friendly explanations.

### 3. 📝 Interactive Quizzes
- Practice questions based on learning topics.
- Check answers and receive feedback.
- Improve knowledge through interactive assessments.

### 4. 📊 Learning Dashboard
- Track learning activities.
- View translation, lesson, and quiz activities.
- Monitor learning progress.

### 5. 📱 Responsive User Interface
- Modern and attractive design.
- User-friendly navigation.
- Responsive layout for desktop and mobile devices.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Frontend structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend functionality |
| Python | Backend development |
| Flask | REST API development |
| AI API | AI-powered learning features |
| Deep Translator | Language translation |
| Supabase | Database and activity storage |
| Git & GitHub | Version control |
| Render | Application deployment |

---

## 🏗️ System Architecture

VIDYORA follows a frontend-backend architecture.

**Frontend:**
- HTML
- CSS
- JavaScript

**Backend:**
- Python
- Flask
- REST APIs

**External Services:**
- AI API for intelligent learning features.
- Translation service for multilingual support.
- Supabase for database connectivity.

### Application Flow

1. User interacts with the VIDYORA frontend.
2. Frontend sends requests to the Flask backend.
3. Backend processes the requests.
4. AI and translation services provide the required responses.
5. Backend returns the results to the frontend.
6. User receives the output through the application interface.

---

## 📂 Project Structure

```text
VIDYORA/
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── translation.py
│   ├── lesson.py
│   └── quiz.py
│
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

Follow these steps to run VIDYORA locally.

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project

```bash
cd VIDYORA
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### Step 6: Configure Environment Variables

Create a `.env` file inside the backend folder and add the required API credentials:

```env
GEMINI_API_KEY=your_api_key
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

Use only the environment variables required by your backend implementation. Never upload API keys or passwords to GitHub.

### Step 7: Run the Backend

```bash
cd backend
python app.py
```

The backend will start on:

```text
http://127.0.0.1:5000
```

### Step 8: Open the Frontend

Open `frontend/index.html` in your browser.

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/api/translate` | POST | Translates text into the selected language |
| `/api/lesson` | POST | Generates educational lessons |
| `/api/quiz` | POST | Generates quiz questions |
| `/api/quiz/check` | POST | Checks quiz answers |
| `/api/ai` | POST | Handles AI-powered requests |

---

## 🌍 Supported Languages

VIDYORA supports the following languages:

- English
- Telugu
- Tamil
- Hindi
- Kannada
- Malayalam
- Bengali
- Marathi

---

## 🔮 Future Enhancements

- Voice-based learning assistance.
- Speech-to-text and text-to-speech functionality.
- Personalized AI learning recommendations.
- More regional language support.
- Advanced student performance analytics.
- Downloadable learning materials.

---

## 👩‍💻 Project Information

**Project Name:** VIDYORA – AI-Powered Vernacular Learning Platform

**Course:** CDS208 – Emerging Tools and Applications

**Institution:** Sai University  
**School:** School of Computing and Data Science

### Team Members

1. P. Rakshitha
2. V. Charani
3. S. Chowditha priyanka

---

## ❤️ Conclusion

VIDYORA aims to make education more inclusive by combining Artificial Intelligence, multilingual translation, and interactive learning.

By reducing language barriers and providing accessible educational resources, VIDYORA creates an engaging learning environment where students can learn beyond language.

### 🌟 VIDYORA – Learn Beyond Language!
