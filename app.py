from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from query import search

app = FastAPI(
    title="Document Query System",
    docs_url="/docs",
    redoc_url=None
)

# -----------------------------
# Homepage (Clean UI)
# -----------------------------
@app.get("/", response_class=HTMLResponse)
def homepage():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Document Query System</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f5f7fa;
                padding: 40px;
            }
            .container {
                max-width: 650px;
                margin: auto;
                background: white;
                padding: 35px;
                border-radius: 10px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.1);
            }
            h1 {
                color: #222;
            }
            p {
                color: #555;
                line-height: 1.6;
            }
            .link {
                margin-top: 20px;
                display: inline-block;
                color: #0066cc;
                font-weight: bold;
                text-decoration: none;
            }
            .footer {
                margin-top: 30px;
                font-size: 14px;
                color: #777;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>📄 Document Query System</h1>
            <p>
                This backend system allows users to query large documents using
                semantic search. It retrieves the most relevant document sections
                based on the meaning of a question.
            </p>
            <p>
                The system is built using FastAPI and vector-based retrieval to
                simulate real-world enterprise document search.
            </p>
            <a class="link" href="/docs">👉 Open API Documentation</a>

            <div class="footer">
                <p>Built as a backend-focused system demo.</p>
            </div>
        </div>
    </body>
    </html>
    """

# -----------------------------
# API Endpoint
# -----------------------------
class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
def ask_question(request: QuestionRequest):
    results = search(request.question)
    return {
        "question": request.question,
        "relevant_text": results
    }
