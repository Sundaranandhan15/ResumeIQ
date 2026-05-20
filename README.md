# ResumeIQ – AI-Powered Resume Analyzer & Job Matcher 🧠💼

ResumeIQ is a production-ready, full-stack, futuristic AI-powered web application that analyzes a candidate's PDF resume against a target job description. It instantly extracts key technologies, performs a comprehensive skill gap analysis, calculates an alignment match score, and generates actionable, AI-driven improvement recommendations using the state-of-the-art Groq Cloud API.

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![Docker](https://img.shields.io/badge/docker-%230db7ed.svg?style=for-the-badge&logo=docker&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F59E0B?style=for-the-badge&logo=groq&logoColor=white)
![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)

---

## 🎯 Key Features

- **🚀 Boundary-Aware Tech Skill Extraction:** Integrates a predefined dictionary of **150+ popular tech skills** with intelligent boundary matching regex (supporting specials like `C++`, `C#`, `.NET`, `CI/CD`) and Lightweight **Levenshtein Fuzzy Matching** (recovers typos like *pythn*, *reactjs*, etc.).
- **📊 Circular SVG Score Progress Ring:** Premium counting animation (Red < 40%, Orange 40-70%, Green > 70%) demonstrating the visual fit percentage in real-time.
- **📈 Recharts Category Visualizer:** Logical double-bar analytics dividing required skills into 6 standard categories: *Languages, Frontend, Backend, Databases, Cloud & DevOps, AI & Data*. Shows your skills side-by-side with required competencies.
- **✨ AI Advice Cascading Panel:** Delivers 5 highly concrete, actionable suggestions on project structure, certifications, or layout improvements along with a cohesive advisor alignment summary utilizing the Groq `llama3-8b-8192` LLM.
- **🛡️ High-Fidelity Heuristic Fallback Recovery:** Gracefully recovers and operates entirely offline or on API failures (Groq limits, key issues, timeouts) using custom algorithmic advisor fallbacks.
- **📱 100% Mobile Responsive Space-Theme UI:** Stunning deep-space layout constructed with glowing glassmorphism accents, smooth micro-animations, custom scrollbars, and fluid vertical stacking for screen sizes below 768px.

---

## ⚙️ Tech Stack & Architecture

### System Architecture Diagram
```mermaid
graph TD
    %% Styling Definitions
    classDef client fill:#0d1b2a,stroke:#00f5ff,stroke-width:2px,color:#fff;
    classDef server fill:#1b1b3a,stroke:#8b5cf6,stroke-width:2px,color:#fff;
    classDef external fill:#2c0c30,stroke:#f43f5e,stroke-width:2px,color:#fff;
    classDef data fill:#003c2f,stroke:#10b981,stroke-width:2px,color:#fff;

    %% Client / Frontend Nodes
    subgraph Frontend [React + Vite Client]
        US[UploadSection Component]
        RD[ResultsDashboard Component]
        SM[ScoreMeter Circle Ring]
        SC[SkillChart Recharts]
        AA[AIAdvice Suggestion Cards]
    end
    class US,RD,SM,SC,AA client;

    %% Server / Backend Nodes
    subgraph Backend [FastAPI Server]
        API[main.py API Gateway]
        PP[pdf_parser.py PDFplumber]
        SE[skill_extractor.py Regex Parser]
        JM[job_matcher.py Set Intersector]
        AD[ai_advisor.py Suggestions Generator]
    end
    class API,PP,SE,JM,AD server;

    %% External API
    subgraph LLM [Groq AI Provider]
        GQ[llama3-8b-8192 Model]
    end
    class GQ external;

    %% Local Files / Data
    subgraph Local [Workspace Storage]
        ENV[.env Configuration]
        SDB[SKILLS_DB Predefined Dictionary]
    end
    class ENV,SDB data;

    %% Data Flow Relationships
    US -- "1. Uploads Resume (PDF) & pastes Job Description" --> API
    API -- "2. Extracts text content" --> PP
    API -- "3. Parses tech keywords" --> SE
    SE --> SDB
    API -- "4. Computes matched/missing lists" --> JM
    API -- "5. Formulates system prompt" --> AD
    
    AD -- "6. Sends prompt (Fallback Heuristics if offline)" --> GQ
    GQ -- "7. Returns JSON suggestions structure" --> AD
    
    AD -- "8. Combines mathematical & AI analysis" --> API
    API -- "9. Responds with JSON results payload" --> RD
    
    RD --> SM
    RD --> SC
    RD --> AA
    
    API -.-> ENV
```

### Components Breakdown
- **Backend:** FastAPI (Python), `pdfplumber` (text parsing), `groq` SDK, `pydantic` v2, `python-dotenv`.
- **Frontend:** React 18, Vite, Recharts, Axios, Lucide React, CSS Variables (Pure CSS).
- **Deployment:** Docker & Docker-Compose.

---

## 📸 Application Screenshots

### 1. Upload & Drag-and-Drop Form
![ResumeIQ Upload Form](docs/images/upload_section.png)

### 2. Comprehensive AI Analysis Dashboard
![ResumeIQ Analysis Dashboard](docs/images/analysis_dashboard.png)

---

## 🚀 Setup & Launch Instructions

### Prerequisites
- Install **Docker** & **Docker Compose** on your host system.
- An internet connection (required for the initial Docker image download and Groq API calls).

### Quickstart (Single Command Launch)

1. **Verify Your Environment:**
   Ensure the `.env` file exists in the project root. A fully functional `.env` file has been pre-configured for you with your Groq API key:
   ```env
   GROQ_API_KEY=gsk_YoB9lH7iPQrbcW3...
   ```

2. **Spin Up the Containers:**
   In your terminal, navigate to the project directory and run:
   ```bash
   docker-compose up --build
   ```

3. **Access the Applications:**
   - **Frontend UI:** Open [http://localhost:5173](http://localhost:5173) in your web browser.
   - **Backend API Docs (Swagger):** Visit [http://localhost:8000/docs](http://localhost:8000/docs).
   - **Health Check:** [http://localhost:8000/health](http://localhost:8000/health)

---

## 🧪 Dynamic Testing & Verification

We have created an automated test script to instantly generate an elegant, professional PDF resume to test the application end-to-end:

1. **Generate the Test Resume:**
   Ensure `reportlab` is installed (or let the script install it automatically) and run:
   ```bash
   python generate_test_resume.py
   ```
   This generates a file named **`sample_resume.pdf`** in your root directory containing skills like: *Python, React, FastAPI, Docker, AWS, PostgreSQL, Redis, Git, and HTML/CSS*.

2. **Test End-to-End:**
   - Go to [http://localhost:5173](http://localhost:5173).
   - Drag and drop the generated `sample_resume.pdf`.
   - Paste a job description (e.g. asking for a *Lead Django/React/Kubernetes developer*).
   - Click **Analyze Now** and watch the sequential futuristic processing steps complete!

---

## 📝 License
This project is licensed under the [MIT License](LICENSE).

---

## 👨‍💻 Developer Information
- **Author:** Sundaranandhan R J
- **Department:** Computer Science & Engineering, Specialization in AI & ML
- **Institution:** SRM Institute of Science & Technology
