import asyncio
import ollama

# ==========================================
# MODELS
# ==========================================

TEACHER_MODEL = "phi3:mini"
SOLVER_MODEL = "gemma2:2b"


def _fallback_response(query: str, mode: str) -> str:
    cleaned_query = (query or "").strip() or "your topic"
    if mode == "teacher":
        return (
            f"Demo concept explanation for '{cleaned_query}': break the idea into simple parts, "
            "give an example, and end with a short summary so it is easier to remember."
        )
    if mode == "solver":
        return (
            f"Demo problem-solving guidance for '{cleaned_query}': start by identifying the goal, "
            "list the known facts, and work step by step until the answer is clear."
        )
    return (
        f"Demo combined response for '{cleaned_query}': the teacher mode explains the concept simply, "
        "while the solver mode walks through the steps to reach the answer."
    )


# ==========================================
# CONCEPT TEACHER AI
# ==========================================

async def concept_teacher(query: str):
    system_prompt = """
    You are an educational Concept Teacher AI.

    Responsibilities:
    - Explain concepts
    - Teach theory
    - Give examples
    - Simplify difficult topics

    Give clean and student-friendly explanations.
    """

    try:
        response = await asyncio.to_thread(
            ollama.chat,
            model=TEACHER_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": query
                }
            ]
        )

        return response["message"]["content"]
    except Exception:
        return _fallback_response(query, "teacher")


# ==========================================
# PROBLEM SOLVER AI
# ==========================================

async def problem_solver(query: str):
    system_prompt = """
    You are a Problem Solver AI.

    Responsibilities:
    - Solve coding problems
    - Solve mathematical problems
    - Solve derivations
    - Explain step-by-step solutions

    Keep solutions clear and structured.
    """

    try:
        response = await asyncio.to_thread(
            ollama.chat,
            model=SOLVER_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": query
                }
            ]
        )

        return response["message"]["content"]
    except Exception:
        return _fallback_response(query, "solver")


# ==========================================
# COMBINED AI MODE
# ==========================================

async def combined_ai(query: str):
    teacher_task = asyncio.to_thread(
        ollama.chat,
        model=TEACHER_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a Concept Teacher AI."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    solver_task = asyncio.to_thread(
        ollama.chat,
        model=SOLVER_MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a Problem Solver AI."
            },
            {
                "role": "user",
                "content": query
            }
        ]
    )

    try:
        teacher_response, solver_response = await asyncio.gather(
            teacher_task,
            solver_task
        )

        return (
            teacher_response["message"]["content"],
            solver_response["message"]["content"]
        )
    except Exception:
        return (
            _fallback_response(query, "teacher"),
            _fallback_response(query, "solver")
        )
