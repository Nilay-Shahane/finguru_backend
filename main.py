from fastapi import FastAPI, UploadFile

from service import translit_audio

app = FastAPI()


@app.post("/translit")
async def translit(file: UploadFile, language: str = "hi-IN"):
    return await translit_audio(file, language)