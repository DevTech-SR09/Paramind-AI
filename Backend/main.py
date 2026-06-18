from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from paraphraser import generate_paraphrases

app = FastAPI()

# -----------------------------------
# Enable CORS
# -----------------------------------

app.add_middleware(
    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)

# -----------------------------------
# Request Model
# -----------------------------------

class TextRequest(BaseModel):
    text: str

# -----------------------------------
# Home Route
# -----------------------------------

@app.get("/")
def home():

    return {
        "message": "ParaMind AI Backend Running"
    }

# -----------------------------------
# Paraphrase Route
# -----------------------------------

@app.post("/paraphrase")
def paraphrase(data: TextRequest):

    results = generate_paraphrases(
        data.text
    )

    return {
        "results": results
    }