from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException

from backend.schemas import TaskRequest, TaskResponse
from backend.ai_service import AIService

from backend.database import (
    init_db,
    save_task,
    get_history,
    get_stats,
    delete_task
)


@asynccontextmanager
async def lifespan(app: FastAPI):

    init_db()

    yield


app = FastAPI(
    title="IntelliDesk AI API",
    description="Business Automation Assistant",
    version="1.0.0",
    lifespan=lifespan
)

ai_service = AIService()


@app.get("/")
def home():

    return {
        "application": "IntelliDesk AI",
        "status": "running"
    }


@app.api_route("/health", methods=["GET", "HEAD"])
def health():

    return {"status": "healthy"}


@app.post("/generate", response_model=TaskResponse)
def generate_task(request: TaskRequest):

    if not request.user_input.strip():
        raise HTTPException(
            status_code=400,
            detail="Input cannot be empty."
        )

    try:

        output = ai_service.generate(
            request.task_type,
            request.user_input,
            request.tone
        )

        task_id = save_task(
            request.task_type,
            request.user_input,
            request.tone,
            output
        )

        return {
            "id": task_id,
            "task_type": request.task_type,
            "output": output
        }

    except Exception as e:

        print("Generation error:", e)

        raise HTTPException(
            status_code=500,
            detail="Unable to generate response."
        )


@app.get("/history")
def history():

    return get_history()


@app.get("/stats")
def stats():

    return get_stats()


@app.delete("/history/{task_id}")
def remove_task(task_id: int):

    if not delete_task(task_id):

        raise HTTPException(
            status_code=404,
            detail="Task not found."
        )

    return {"message": "Task deleted successfully."}