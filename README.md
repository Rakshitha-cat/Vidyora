# 🌐 VIDYORA – AI-Powered Vernacular Learning Platform

### 🚀 Learn Beyond Language. Empower Every Learner.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Supabase](https://img.shields.io/badge/Supabase-3ECF8E?style=for-the-badge&logo=supabase&logoColor=white)
![Render](https://img.shields.io/badge/Render-000000?style=for-the-badge&logo=render&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white)

---

## 📖 About VIDYORA

VIDYORA is an AI-powered vernacular learning platform designed to make education accessible, inclusive, and engaging for students from diverse linguistic backgrounds.

The platform combines Artificial Intelligence, multilingual translation, personalized educational assistance, and interactive quizzes into a single learning environment.

Our goal is to empower students to understand educational concepts in their preferred language and overcome traditional language barriers.

> 💡 Language should never be a barrier to knowledge.

---

## 🌐 Live Application

| Information | Details |
|---|---|
| 🚀 Application | VIDYORA |
| ☁️ Hosting Platform | Render |
| 🌍 Accessibility | Desktop and Mobile |
| 🔗 Live Demo | [Launch VIDYORA](https://vidyora-hphl.onrender.com/) |

---

## 🎯 Problem Statement

Many students experience difficulties understanding educational content because most digital learning resources are primarily available in English.

Students who are more comfortable with regional languages often face challenges in understanding complex concepts, accessing educational materials, and practicing their knowledge.

VIDYORA addresses these challenges through AI-powered educational assistance, multilingual translation, and interactive learning tools.

### 💡 Our Solution

```text
😕 Language Barriers
         │
         ▼
🌐 VIDYORA Learning Platform
         │
         ├── 🌍 Multilingual Translation
         ├── 🤖 AI Learning Assistant
         ├── 📚 Intelligent Lessons
         ├── 📝 Interactive Quizzes
         └── 📊 Learning Dashboard
         │
         ▼
🎓 Accessible and Inclusive Education
```

---

## 🎯 Project Objectives

- 🌍 Make education accessible in multiple regional languages.
- 🤖 Integrate Artificial Intelligence into digital learning.
- 📚 Generate structured and understandable educational lessons.
- 📝 Improve knowledge through interactive assessments.
- 📊 Help students monitor their learning activities.
- 💡 Simplify complex educational concepts.
- 📱 Provide a responsive and user-friendly experience.
- 🎓 Encourage independent and personalized learning.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 🤖 AI Learning Assistant | Intelligent responses to educational questions |
| 🌍 Multilingual Translation | Translate educational content across eight languages |
| 📚 AI Lesson Generation | Generate structured lessons based on selected topics |
| 📝 Interactive Quizzes | Practice questions and receive feedback |
| 📊 Learning Dashboard | Monitor learning activities and progress |
| 📱 Responsive Design | Accessible on desktop and mobile devices |
| ☁️ Cloud Integration | Supabase database and Render deployment |

### 🤖 AI Learning Assistant

- Provides AI-powered educational assistance.
- Explains complex concepts in simple language.
- Helps students explore academic topics.
- Encourages independent learning.

### 🌍 Multilingual Translation

- Translates educational content into supported languages.
- Helps students understand concepts in their preferred language.
- Reduces dependency on English-only resources.

### 📚 Intelligent Lesson Generation

- Generates lessons based on user input.
- Provides structured educational explanations.
- Simplifies difficult academic topics.

### 📝 Interactive Quiz System

- Generates topic-based practice questions.
- Allows students to submit answers.
- Provides feedback on submitted responses.
- Encourages active learning.

### 📊 Learning Dashboard

- Displays learning-related activities.
- Organizes translation, lesson, and quiz interactions.
- Helps students monitor their learning progress.

---

## 🛠️ Technology Stack

### 🎨 Frontend

| Technology | Purpose |
|---|---|
| 🟠 HTML5 | Application structure |
| 🔵 CSS3 | Styling and responsive design |
| 🟡 JavaScript | Interactive functionality |

### ⚙️ Backend

| Technology | Purpose |
|---|---|
| 🐍 Python | Server-side programming |
| 🌶️ Flask | Backend framework |
| 🔌 REST APIs | Frontend-backend communication |

### 🤖 AI and Cloud Services

| Technology | Purpose |
|---|---|
| ✨ Google Gemini API | AI-powered educational assistance |
| 🌍 Deep Translator | Multilingual translation |
| 🟢 Supabase | Database and activity storage |
| ☁️ Render | Cloud deployment |
| 🐙 GitHub | Source code management |
| 🔀 Git | Version control |

---

## 🏗️ System Architecture

VIDYORA follows a modular frontend-backend architecture that connects the user interface, backend services, AI services, translation services, and cloud database.

```mermaid
flowchart TD
    A["👨‍🎓 Student / User"] --> B["🌐 VIDYORA Web Application"]
    B --> C["🎨 Frontend<br/>HTML · CSS · JavaScript"]
    C <-->|REST API| D["⚙️ Flask Backend<br/>Python"]
    D <--> E["🤖 Google Gemini API"]
    D <--> F["🌍 Translation Service"]
    D <--> G[("🟢 Supabase Database")]
    D --> H["📦 Processed Response"]
    H --> I["📚 Lessons · Quizzes · Translation"]
    I --> A

    style A fill:#2563eb,color:#fff
    style B fill:#7c3aed,color:#fff
    style C fill:#0891b2,color:#fff
    style D fill:#ea580c,color:#fff
    style E fill:#4f46e5,color:#fff
    style F fill:#0284c7,color:#fff
    style G fill:#059669,color:#fff
    style H fill:#475569,color:#fff
    style I fill:#7c3aed,color:#fff
```

### 🧩 Architecture Layers

| Layer | Responsibility |
|---|---|
| 🎨 Presentation Layer | User interface and navigation |
| ⚙️ Application Layer | Request processing and application logic |
| 🤖 AI Service Layer | Intelligent educational content generation |
| 🌍 Translation Layer | Multilingual content processing |
| 🗄️ Data Layer | Database connectivity and activity storage |
| ☁️ Deployment Layer | Cloud hosting and application accessibility |

---

## 🔄 Application Workflow

```mermaid
flowchart TD
    A(["🚀 Start"]) --> B["🌐 Open VIDYORA"]
    B --> C["🎯 Select Learning Feature"]
    C --> D{"Which Feature?"}
    D --> E["🌍 Translation"]
    D --> F["🤖 AI Assistant"]
    D --> G["📚 Lessons"]
    D --> H["📝 Quiz"]
    E --> I["⚙️ Flask Backend"]
    F --> I
    G --> I
    H --> I
    I --> J["🧠 Process Request"]
    J --> K["📦 Generate Response"]
    K --> L["📱 Display Result"]
    K --> M[("🗄️ Store Relevant Activity")]
    M --> N["📊 Learning Dashboard"]
    L --> O(["🎓 Learning Completed"])
    N --> O

    style A fill:#059669,color:#fff
    style D fill:#7c3aed,color:#fff
    style I fill:#ea580c,color:#fff
    style M fill:#059669,color:#fff
    style O fill:#2563eb,color:#fff
```

---

## 🧠 AI Learning Process

```text
👨‍🎓 Student enters a topic
             │
             ▼
📝 Frontend collects the input
             │
             ▼
⚙️ Flask processes the request
             │
             ▼
🤖 AI generates educational content
             │
             ▼
📚 Structured explanation is returned
             │
             ▼
🎓 Student understands the concept
```

---

## 🌍 Supported Languages

VIDYORA supports eight languages to create an inclusive learning experience.

| Language | Native Language |
|---|---|
| 🌐 English | English |
| 🇮🇳 Telugu | తెలుగు |
| 🇮🇳 Tamil | தமிழ் |
| 🇮🇳 Hindi | हिन्दी |
| 🇮🇳 Kannada | ಕನ್ನಡ |
| 🇮🇳 Malayalam | മലയാളം |
| 🇮🇳 Bengali | বাংলা |
| 🇮🇳 Marathi | मराठी |

---

## 📂 Project Structure

```text
📁 VIDYORA/
│
├── 📁 frontend/
│   ├── 🌐 index.html
│   ├── 🎨 style.css
│   └── ⚡ script.js
│
├── 📁 backend/
│   ├── 🐍 app.py
│   ├── 🌍 translation.py
│   ├── 📚 lesson.py
│   ├── 📝 quiz.py
│   ├── 📦 requirements.txt
│   └── 🔐 .env (local only)
│
├── 🛡️ .gitignore
└── 📖 README.md
```

---

## ⚙️ Installation and Setup

### 📋 Prerequisites

- Python 3
- Git
- Visual Studio Code
- Google Gemini API credentials
- Supabase credentials
- Internet connection

### 📥 Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd VIDYORA
```

### 📦 Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### ⚡ Step 3: Activate the Environment

**🍎 macOS / Linux**

```bash
source venv/bin/activate
```

**🪟 Windows**

```bash
venv\Scripts\activate
```

### 📚 Step 4: Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 🔐 Step 5: Configure Environment Variables

Create a `.env` file inside the backend directory.

```env
GEMINI_API_KEY=your_gemini_api_key
SUPABASE_URL=your_supabase_url
SUPABASE_KEY=your_supabase_key
```

⚠️ Never upload API keys, database credentials, or `.env` files to GitHub.

### 🚀 Step 6: Start the Backend

```bash
cd backend
python app.py
```

### 🌐 Step 7: Access the Application

```text
http://127.0.0.1:5000
```

Open the application through the configured Flask server or serve the frontend separately, depending on the project configuration.

---

## 🔌 REST API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/api/translate` | POST | 🌍 Translate educational content |
| `/api/lesson` | POST | 📚 Generate educational lessons |
| `/api/quiz` | POST | 📝 Generate quiz questions |
| `/api/quiz/check` | POST | ✅ Evaluate quiz answers |
| `/api/ai` | POST | 🤖 Process AI learning requests |

### 🔄 API Communication

```mermaid
sequenceDiagram
    actor U as 👨‍🎓 User
    participant F as 🌐 Frontend
    participant B as ⚙️ Flask Backend
    participant A as 🤖 AI Service
    participant D as 🗄️ Supabase

    U->>F: Enter learning topic
    F->>B: Send API request
    B->>A: Request educational content
    A-->>B: Generated response
    opt Activity storage
        B->>D: Store relevant activity
        D-->>B: Database response
    end
    B-->>F: Return result
    F-->>U: Display educational content
```

---

## 🗄️ Database Integration

VIDYORA uses Supabase to support learning-related data management.

```text
          🟢 SUPABASE
               │
     ┌─────────┴─────────┐
     │                   │
📊 Learning Data    📝 Activity Records
                         │
              ┌──────────┼──────────┐
              │          │          │
         🌍 Translation 📚 Lessons 📝 Quizzes
```

The database integration supports learning activity records and helps organize educational interactions.

---

## 🔐 Security and Privacy

- 🔑 Environment-based API credential configuration.
- 🛡️ Protection of sensitive configuration files.
- ⚙️ Server-side management of external API requests.
- 🔒 Responsible database access.
- 🚫 Avoidance of publicly exposed credentials.
- 🤖 Responsible use of AI-generated educational content.

AI-generated information should be reviewed before being used for important academic purposes.

---

## ☁️ Cloud Deployment

```mermaid
flowchart LR
    A["💻 Local Development"] --> B["🐙 GitHub Repository"]
    B --> C["☁️ Render Deployment"]
    C --> D["🌐 Live VIDYORA"]
    C <--> E[("🟢 Supabase")]
    C <--> F["🤖 Gemini API"]

    style A fill:#475569,color:#fff
    style B fill:#24292f,color:#fff
    style C fill:#7c3aed,color:#fff
    style D fill:#2563eb,color:#fff
    style E fill:#059669,color:#fff
    style F fill:#4285f4,color:#fff
```

| Service | Platform |
|---|---|
| ☁️ Cloud Hosting | Render |
| 🐙 Source Code | GitHub |
| 🗄️ Database | Supabase |
| 🤖 Artificial Intelligence | Google Gemini API |
| 🌍 Translation | Deep Translator |

🔗 **Production URL:** https://vidyora-hphl.onrender.com/

---

## 📸 Application Screenshots

Add actual application screenshots to showcase the following interfaces:

| Screenshot | Description |
|---|---|
| 🏠 Home Page | Main application interface |
| 🤖 AI Learning | AI-powered educational assistance |
| 🌍 Translation | Multilingual translation interface |
| 📚 Lessons | AI-generated educational content |
| 📝 Quizzes | Interactive assessment interface |
| 📊 Dashboard | Learning activity overview |

---

## 🎓 Learning Outcomes

Through the development of VIDYORA, our team gained practical experience in:

- 💻 Full-stack web development.
- 🐍 Python and Flask programming.
- 🤖 Artificial Intelligence integration.
- 🔌 REST API development.
- 🌍 Multilingual translation technologies.
- 🗄️ Cloud database management.
- 🎨 Responsive user interface development.
- 🐙 Git and GitHub version control.
- ☁️ Cloud application deployment.
- 🤝 Team collaboration and problem-solving.

---

## 🔮 Future Enhancements

```mermaid
mindmap
  root((🚀 VIDYORA Future))
    🎙️ Voice Learning
      Speech to Text
      Text to Speech
    🤖 Personalized AI
      Study Recommendations
      Adaptive Quizzes
    🌍 Accessibility
      More Languages
      Improved Accessibility
    📊 Analytics
      Student Performance
      Progress Reports
    🏆 Engagement
      Achievements
      Gamification
    📚 Resources
      Downloadable Lessons
      Study Materials
```

---

## 🏫 Academic Project Information

| Particular | Details |
|---|---|
| 🌐 Project Name | VIDYORA |
| 📖 Project Title | AI-Powered Vernacular Learning Platform |
| 📘 Course Code | CDS208 |
| 🎓 Course | Emerging Tools and Applications |
| 🏫 Institution | Sai University |
| 🏛️ School | School of Computing and Data Science |
| 🤖 Domain | Artificial Intelligence and Educational Technology |
| 💻 Project Type | Full-Stack Web Application |

---

## 👩‍💻 Development Team

| S.No. | Team Member |
|---|---|
| 01 | 👩‍💻 P. Rakshitha |
| 02 | 👩‍💻 V. Charani |
| 03 | 👩‍💻 S. Chowditha Priyanka |

**🎓 School of Computing and Data Science**

**🏫 Sai University**

---

## 🙏 Acknowledgements

We express our sincere gratitude to Sai University and the faculty members of the School of Computing and Data Science for their valuable guidance and support throughout the development of VIDYORA.

We also acknowledge the open-source technologies, AI services, and cloud platforms that contributed to the implementation of this project.

---

## ❤️ Conclusion

VIDYORA demonstrates how Artificial Intelligence and multilingual technologies can work together to make education more accessible and inclusive.

By integrating AI-powered learning assistance, regional language translation, structured lessons, and interactive assessments, VIDYORA helps students overcome language barriers and engage with educational content more effectively.

Our vision is to create a learning environment where every student has the opportunity to understand, explore, and grow, regardless of the language they speak.

---

# 🌐 VIDYORA

### 🚀 Learn Beyond Language

### 🌍 Breaking Language Barriers

### 🤖 Empowering Education Through AI

**Made with ❤️ by the students of Sai University.**

⭐ If you find this project useful, consider starring the repository!

