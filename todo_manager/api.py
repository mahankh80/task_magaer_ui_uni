from __future__ import annotations

from pathlib import Path
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from todo_manager.main import get_project_root
from todo_manager.service import TaskService
from todo_manager.storage import JsonStorage, StorageError
from todo_manager.validators import ValidationError


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    priority: str
    due_date: str | None = None
    tag: str | None = None


class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    priority: str | None = None
    status: str | None = None
    due_date: str | None = None
    tag: str | None = None
    clear_due_date: bool = False
    clear_tag: bool = False


class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    status: str
    created_at: str
    due_date: str | None = None
    tag: str | None = None


class StatsResponse(BaseModel):
    total: int
    todo: int
    done: int
    overdue: int
    high_priority: int


class MessageResponse(BaseModel):
    message: str
    count: int | None = None


def task_to_response(task) -> TaskResponse:
    return TaskResponse(
        id=task.id,
        title=task.title,
        description=task.description,
        priority=task.priority,
        status=task.status,
        created_at=task.created_at,
        due_date=task.due_date,
        tag=task.tag,
    )


def create_service() -> TaskService:
    root = get_project_root()
    storage = JsonStorage(root / "data.json")
    return TaskService(
        storage=storage,
        import_path=root / "import.json",
        export_path=root / "export.json",
    )


def create_app(*, serve_static: Path | None = None) -> FastAPI:
    app = FastAPI(title="Todo Manager API", version="2.0.0")
    service = create_service()

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/api/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/api/stats", response_model=StatsResponse)
    def get_stats() -> StatsResponse:
        service.reload()
        from datetime import date

        today = date.today().isoformat()
        tasks = service.store.tasks
        todo = sum(1 for t in tasks if t.status == "todo")
        done = sum(1 for t in tasks if t.status == "done")
        overdue = sum(
            1
            for t in tasks
            if t.status == "todo" and t.due_date and t.due_date < today
        )
        high = sum(1 for t in tasks if t.priority == "high" and t.status == "todo")
        return StatsResponse(
            total=len(tasks),
            todo=todo,
            done=done,
            overdue=overdue,
            high_priority=high,
        )

    @app.get("/api/tasks", response_model=list[TaskResponse])
    def list_tasks(
        status: str | None = Query(None),
        priority: str | None = Query(None),
        tag: str | None = Query(None),
    ) -> list[TaskResponse]:
        service.reload()
        try:
            tasks = service.list_tasks(status, priority, tag)
        except ValidationError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return [task_to_response(t) for t in tasks]

    @app.get("/api/tasks/{task_id}", response_model=TaskResponse)
    def get_task(task_id: int) -> TaskResponse:
        service.reload()
        task = service.get_task(task_id)
        if task is None:
            raise HTTPException(status_code=404, detail="تسکی با این شناسه یافت نشد.")
        return task_to_response(task)

    @app.post("/api/tasks", response_model=TaskResponse, status_code=201)
    def create_task(body: TaskCreate) -> TaskResponse:
        try:
            task = service.add_task(
                body.title,
                body.description,
                body.priority,
                body.due_date,
                body.tag,
            )
        except ValidationError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return task_to_response(task)

    @app.patch("/api/tasks/{task_id}", response_model=TaskResponse)
    def update_task(task_id: int, body: TaskUpdate) -> TaskResponse:
        try:
            task = service.edit_task(
                task_id,
                title=body.title,
                description=body.description,
                priority=body.priority,
                status=body.status,
                due_date=body.due_date,
                tag=body.tag,
                clear_due_date=body.clear_due_date,
                clear_tag=body.clear_tag,
            )
        except LookupError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        except ValidationError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return task_to_response(task)

    @app.delete("/api/tasks/{task_id}", response_model=TaskResponse)
    def remove_task(task_id: int) -> TaskResponse:
        try:
            task = service.delete_task(task_id)
        except LookupError as exc:
            raise HTTPException(status_code=404, detail=str(exc)) from exc
        return task_to_response(task)

    @app.post("/api/import", response_model=MessageResponse)
    def import_tasks() -> MessageResponse:
        try:
            count = service.import_tasks()
        except (StorageError, ValidationError) as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        if count == 0:
            return MessageResponse(
                message="فایل import.json خالی است یا تسکی برای وارد کردن ندارد.",
                count=0,
            )
        return MessageResponse(
            message=f"{count} تسک با موفقیت وارد شد.",
            count=count,
        )

    @app.post("/api/export", response_model=MessageResponse)
    def export_tasks() -> MessageResponse:
        try:
            count = service.export_tasks()
        except StorageError as exc:
            raise HTTPException(status_code=400, detail=str(exc)) from exc
        return MessageResponse(
            message=f"{count} تسک در export.json ذخیره شد.",
            count=count,
        )

    if serve_static and serve_static.is_dir():
        app.mount("/", StaticFiles(directory=str(serve_static), html=True), name="static")

    return app
