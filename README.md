# AgriBot - Generative AI for Farmers

This project is a Generative AI system designed to answer farmers' queries about crops, pests, and more. It features a modern React frontend and a Python FastAPI backend.

## Project Structure

-   `backend/`: FastAPI application containing the AI logic (and Mock mode).
-   `frontend/`: React + Vite application with Tailwind CSS and PWA support.
-   `start_app.bat`: **One-click script to run the application.**

## 🚀 Quick Start (Recommended)

Simply double-click **`start_app.bat`** in this folder.
It will automatically:
1.  Start the Backend (Mock Mode) on port 8000.
2.  Start the Frontend on port 5173.

Open [http://localhost:5173](http://localhost:5173) to verify.

---

## Manual Setup

### 1. Backend

**Note on Python 3.14**: This environment is running Python 3.14, which is incompatible with key AI libraries (`numpy`, `langchain`). Therefore, we default to the **Mock Backend**.

-   **Mock Backend (Works on all versions)**:
    ```bash
    cd backend
    python mock_main.py
    ```
-   **Real Backend (Requires Python 3.11/3.12)**:
    1.  Install dependencies: `pip install -r requirements.txt`
    2.  Set `GROQ_API_KEY` in `.env`.
    3.  Run: `python main.py`

### 2. Frontend

Built with React, Vite, and Tailwind CSS.

1.  Navigate to `frontend`:
    ```bash
    cd frontend
    ```
2.  Install dependencies (first time only):
    ```bash
    npm install
    ```
3.  Start the development server:
    ```bash
    npm run dev
    ```
    Access at `http://localhost:5173`.

## Features

-   **Modern UI**: Clean, responsive interface built with React & Tailwind.
-   **Multi-language**: Supports English, Hindi, and Spanish.
-   **Offline Capable**: PWA support allows functionality even without internet.
-   **Mock Integration**: Fully functional frontend connected to a simulated backend for testing.

## Troubleshooting

-   **Port Conflicts**: If the app fails to start, ensure ports `8000` and `5173` are free. `start_app.bat` attempts to clear them automatically.
-   **"Unknown at rule @tailwind"**: This is a VS Code display issue. We added `.vscode/settings.json` to fix it.
