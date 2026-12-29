from fastapi import FastAPI, UploadFile

from service import translit_audio
from schemas import TranscriptionResponse

app = FastAPI()


@app.post("/translit", response_model=TranscriptionResponse)
async def translit(file: UploadFile, language: str = "hi-IN"):
    return await translit_audio(file, language)