# IntelliDesk AI — Business Automation Assistant

## 🌐 Live Demo

- [Launch IntelliDesk AI](https://kunal-intellidesk.streamlit.app/)
- [FastAPI Swagger Documentation](https://kunal-intellidesk-api.onrender.com/docs)
- [Backend Health Status](https://kunal-intellidesk-api.onrender.com/health)

Note: The application uses free cloud hosting.
The initial request may take longer due to cold starts.
Use sample data only, as task history is shared.

**Task ID:** L3-02

## Project Overview

IntelliDesk AI is an end-to-end AI-powered business automation application designed to simplify everyday professional tasks.

The application integrates a Streamlit web interface, FastAPI REST backend, LangChain-based AI workflows, Groq LLM inference and SQLite database storage.

## Objectives

- Automate repetitive business writing tasks.
- Reduce manual effort in summarizing lengthy content.
- Extract actionable tasks from unstructured text.
- Automatically store and manage generated results.
- Demonstrate end-to-end AI application development.

## Features

- AI-powered email generation
- Intelligent text summarization
- Action item extraction
- Professional, concise and friendly writing tones
- Dynamic dashboard statistics
- Automatic task history storage
- Searchable task history
- Task deletion
- Downloadable AI-generated results
- REST API integration
- Input validation and error handling
- Environment-based API configuration

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Streamlit | Web frontend |
| FastAPI | REST API backend |
| LangChain | AI workflow orchestration |
| Groq | LLM inference |
| GPT-OSS 20B | Text generation |
| SQLite | Persistent data storage |
| Pydantic | Request validation |
| Requests | HTTP communication |
| Uvicorn | ASGI server |
| CSS | User interface customization |

## System Architecture

```mermaid
flowchart TD
    A[User Browser] --> B[Streamlit Frontend]
    B --> C[FastAPI REST Backend]
    C --> D[Pydantic Validation]
    D --> E[LangChain AI Service]
    E --> F[Dynamic Prompt Template]
    F --> G[Groq LLM]
    G --> H[Generated Response]
    H --> I[SQLite Database]
    H --> C
    C --> B
    I --> J[History and Statistics]
    J --> C
```

## Project Structure

```text
L3-02-IntelliDesk/
├── backend/
│   ├── __init__.py
│   ├── config.py
│   ├── database.py
│   ├── schemas.py
│   ├── ai_service.py
│   └── main.py
├── frontend/
│   └── app.py
├── .streamlit/
│   └── config.toml
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

Clone this repository and navigate to the project directory.

### 2. Create a virtual environment

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example`.

```env
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=openai/gpt-oss-20b
```

### 5. Start the backend

```powershell
python -m uvicorn backend.main:app --reload
```

Backend URL: http://127.0.0.1:8000

Swagger documentation: http://127.0.0.1:8000/docs

### 6. Start the frontend

Open another terminal, activate the virtual environment and execute:

```powershell
python -m streamlit run frontend/app.py
```

Frontend URL: http://localhost:8501

The SQLite database is created automatically when the backend starts.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application status |
| GET | /health | Backend health check |
| POST | /generate | Generate and save AI output |
| GET | /history | Retrieve saved tasks |
| GET | /stats | Retrieve dashboard statistics |
| DELETE | /history/{task_id} | Delete a saved task |

## AI Workflow

1. The user selects a task type and writing tone.
2. The frontend sends a JSON request to the FastAPI backend.
3. Pydantic validates the request.
4. The AI service selects the appropriate prompt template.
5. LangChain passes the instructions and user input to the Groq LLM.
6. The generated response is saved in SQLite.
7. The backend returns the response to the frontend.
8. The user can view or download the generated result.

## Database Design

The application uses a SQLite table named `tasks`.

| Column | Purpose |
|---|---|
| id | Unique task identifier |
| task_type | Email, summary or actions |
| user_input | Original user instructions |
| tone | Selected writing tone |
| output | Generated AI response |
| created_at | Creation timestamp |

Parameterized SQL queries are used for database operations.

## Sample Testing Results

| Feature | Observed Result |
|---|---|
| Email Generator | Generated a salary increment request |
| Text Summarizer | Produced an overview, key points and conclusions from technical content |
| Action Extractor | Extracted tasks, time information and priorities where available |
| Dashboard | Displayed generated task counts |
| Task History | Displayed previously saved records |
| Download | Exported generated email content as a TXT file |
| Empty Input | Displayed a validation warning |

## Design Decisions

- Streamlit enables rapid Python-based web development.
- FastAPI separates backend processing from the user interface.
- LangChain provides reusable prompt-based AI workflows.
- Groq provides hosted LLM inference without requiring a large local model.
- SQLite provides lightweight persistent storage without a separate database server.
- Modular architecture improves maintainability and readability.
- Environment variables prevent API credentials from being hardcoded.

## Alternative Technologies

| Current Technology | Alternative |
|---|---|
| Streamlit | React or HTML/CSS/JavaScript |
| FastAPI | Django REST Framework or Flask |
| SQLite | PostgreSQL or MySQL |
| Groq | OpenAI API or Ollama |
| LangChain | Direct LLM SDK integration |

## Limitations

- Internet connectivity and a valid Groq API key are required.
- AI-generated responses may contain inaccuracies.
- Generated Markdown formatting may occasionally be inconsistent.
- The application is designed for local single-user demonstration.
- Authentication and role-based access control are not implemented.
- Email generation creates drafts but does not send emails automatically.
- Action extraction identifies tasks but does not execute or schedule them.

## Future Enhancements

- User authentication
- PDF and document uploads
- Email service integration
- Automated task scheduling
- Advanced analytics
- Multi-user support
- Cloud deployment

## Conclusion

IntelliDesk AI demonstrates the integration of a modern web interface, REST APIs, AI workflows and persistent database storage into a functional business automation application.