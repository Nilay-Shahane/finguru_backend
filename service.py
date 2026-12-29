import asyncio
import time

from sarvamai import SarvamAI

from config import SARVAM_API_KEY, SARVAM_MODEL, DEFAULT_KEYTERMS

client = SarvamAI(api_subscription_key=SARVAM_API_KEY)


def call_sarvam_translit(filename, audio, content_type, language):
    # "transcribe" is the SDK's method name, mode="translit" sets the output

    asr_start = time.perf_counter()

    response = client.speech_to_text.transcribe(
        file=(filename, audio, content_type),
        model=SARVAM_MODEL,
        mode="translit",
        language_code=language,
        keyterms=DEFAULT_KEYTERMS
    )

    asr_latency = (time.perf_counter() - asr_start) * 1000

    return {
        "text": response.transcript, 
        "language": response.language_code,
        "model":SARVAM_MODEL,
        "asr_latency_ms": round(asr_latency, 2)
    }


async def translit_audio(file, language):

    total_start = time.perf_counter()

    audio = await file.read()
    # the Sarvam call is blocking, so it runs on a separate thread
    result =  await asyncio.to_thread(
        call_sarvam_translit, file.filename, audio, file.content_type, language
    )

    total_latency = (time.perf_counter() - total_start)*1000

    result["total_latency_ms"] = round(total_latency, 2)

    return result