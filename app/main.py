
from fastapi import FastAPI
from app.schemas import QuestionRequest
from app.services.rag import answer_question
from app.services.agent import run_agent
from app.middleware import monitor_requests
from fastapi import FastAPI, Depends
from app.auth import require_api_key
from app.rate_limit import check_rate_limit
from openai import OpenAIError
from app.exceptions import handle_openai_error


app = FastAPI(title="PolicyAssist AI")
app.add_exception_handler(
    OpenAIError,
    handle_openai_error
)
app.middleware("http")(monitor_requests)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "PolicyAssist AI"
    }


@app.post("/ask", dependencies=[
    Depends(require_api_key),
    Depends(check_rate_limit)
])
def ask_question(request: QuestionRequest):

    return answer_question(request.question)


@app.post("/agent", dependencies=[
    Depends(require_api_key),
    Depends(check_rate_limit)
])
def agent_question(request: QuestionRequest):
    return run_agent(request.question)