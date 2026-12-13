# Seren AI – AI-Powered Mental Wellness Companion

<img src="images/home.png" alt="Seren AI Homepage"/>

Seren AI is an AI-powered mental wellness companion designed to help users understand and improve their emotional well-being. It provides empathetic AI conversations, emotion detection, mood tracking, activity management, and guided relaxation exercises through an interactive platform.

## ✨ Features

- **AI-Powered Conversations:** Provides context-aware and empathetic responses using the Google Gemini API.
- **Emotion Detection:** Analyzes user emotions and sentiment to understand their emotional state.
- **Mood Tracking:** Allows users to record their mood using an interactive mood slider and maintain a history of their mood entries.
- **Activity Management:** Allows users to manage and record wellness activities.
- **Activity Tracking:** Tracks users' activities and maintains activity history to help them monitor their progress and consistency.
- **Guided Relaxation:** Provides relaxation exercises to help users manage stress and improve emotional well-being.
- **Secure Authentication:** Uses JWT-based authentication to protect user accounts.
- **Chat History:** Maintains users' conversation history for continued interaction.

## 🛠️ Tech Stack

- **Frontend:** React.js, Next.js, TypeScript, Tailwind CSS
- **Backend:** Python, FastAPI, REST APIs
- **Database:** MySQL, SQLAlchemy
- **AI Integration:** Google Gemini API
- **Authentication:** JWT (JSON Web Tokens)
- **Tools:** Git, GitHub, VS Code

## 🚀 Run Locally

This project is divided into two parts: `backend` and `frontend`.

### 1. Backend Setup

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder:

```env
DATABASE_URL=mysql+pymysql://username:password@localhost:3306/seren_ai
GEMINI_API_KEY=your_gemini_api_key
SECRET_KEY=your_secret_key
```

Replace the placeholder values with your actual MySQL credentials, Gemini API key, and secret key.

Make sure MySQL is running and the `seren_ai` database has been created.

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

The backend will be available at:

**http://localhost:8000**

FastAPI API documentation:

**http://localhost:8000/docs**

### 2. Frontend Setup

Open a new terminal and navigate to the frontend folder:

```bash
cd frontend
```

Install the frontend dependencies:

```bash
npm install
```

Create a `.env.local` file inside the frontend folder:

```env
BACKEND_API_URL=http://localhost:8000
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000/api
```

Start the Next.js development server:

```bash
npm run dev
```

The frontend will be available at:

**http://localhost:3000**

### 3. Access the Application

Open your browser and visit:

**http://localhost:3000**

> **Note:** Make sure both the backend and frontend servers are running simultaneously.
