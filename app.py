import uvicorn
from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from services.ollama_client import (
    concept_teacher,
    problem_solver,
    combined_ai
)

app = FastAPI(title="Education AI System")

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


@app.post("/ask")
async def ask_ai(
    mode: str = Form(...),
    query: str = Form(...)
):
    try:
        if mode == "teacher":
            response = await concept_teacher(query)
            return JSONResponse({
                "mode": "Concept Teacher",
                "response": response
            })

        elif mode == "solver":
            response = await problem_solver(query)
            return JSONResponse({
                "mode": "Problem Solver",
                "response": response
            })

        elif mode == "combined":
            teacher, solver = await combined_ai(query)
            return JSONResponse({
                "mode": "Combined AI",
                "teacher_response": teacher,
                "solver_response": solver
            })

        return JSONResponse({
            "error": "Invalid mode"
        }, status_code=400)

    except Exception as exc:
        return JSONResponse({
            "error": "AI backend error: " + str(exc)
        }, status_code=500)


if __name__ == "__main__":
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=False)
