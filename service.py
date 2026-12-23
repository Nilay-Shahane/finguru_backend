import asyncio

from sarvamai import SarvamAI

from config import SARVAM_API_KEY, SARVAM_MODEL

client = SarvamAI(api_subscription_key=SARVAM_API_KEY)


def call_sarvam_translit(filename, audio, content_type, language):
    # "transcribe" is the SDK's method name, mode="translit" sets the output
    response = client.speech_to_text.transcribe(
        file=(filename, audio, content_type),
        model=SARVAM_MODEL,
        mode="translit",
        language_code=language,
    )
    return {"text": response.transcript, "language": response.language_code}


async def translit_audio(file, language):
    audio = await file.read()
    # the Sarvam call is blocking, so it runs on a separate thread
    return await asyncio.to_thread(
        call_sarvam_translit, file.filename, audio, file.content_type, language
    )