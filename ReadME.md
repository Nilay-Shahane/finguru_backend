# Hindi Speech to Roman Script API

A small FastAPI service. You upload a Hindi audio clip and get the same words back written in English letters (transliteration, not translation).

For example, spoken “नमस्ते, आप कैसे हैं” comes back as something like `namaste, aap kaise hain`.

It uses [Sarvam AI](https://www.sarvam.ai/)’s `saaras:v4` speech-to-text model.

## Project structure

| File         | What it does                      |
| ------------ | --------------------------------- |
| `main.py`    | The API route only                |
| `service.py` | Calls Sarvam on a separate thread |
| `config.py`  | API key and model name            |

## Setup

You need Python 3.10 or newer and your own Sarvam API key from [dashboard.sarvam.ai](https://dashboard.sarvam.ai).

```bash
git clone <repository-url>
cd <repository-folder>
python -m venv .venv
```

Activate the virtual environment:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Mac / Linux
source .venv/bin/activate
```

Install the packages:

```bash
pip install fastapi uvicorn sarvamai python-multipart
```

Set your API key:

```bash
# Windows (PowerShell)
$env:SARVAM_API_KEY="your_key"

# Mac / Linux
export SARVAM_API_KEY="your_key"
```

Start the server:

```bash
uvicorn main:app --reload
```

## Usage

Interactive docs are at http://127.0.0.1:8000/docs.

### `POST /translit`

| Field      | Where     | Required | Description                                                        |
| ---------- | --------- | -------- | ------------------------------------------------------------------ |
| `file`     | form-data | Yes      | Audio clip, up to 30 seconds                                       |
| `language` | query     | No       | Spoken language. Defaults to `hi-IN`; use `unknown` to auto-detect |

```bash
curl -X POST "http://127.0.0.1:8000/translit" -F "file=@audio.wav"
```

On Windows PowerShell, use `curl.exe` instead of `curl`.

Example response:

```json
{ "text": "namaste, aap kaise hain", "language": "hi-IN" }
```

## Contributing

1. Fork the repository.
2. Create a branch: `git checkout -b feature/your-change`
3. Make your change and test it at `/docs`.
4. Commit, push and open a pull request describing what you changed and why.

Please keep the code simple: routes in `main.py`, logic in `service.py`, settings in `config.py`.

**Never commit API keys.** Each contributor uses their own.
