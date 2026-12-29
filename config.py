import os

SARVAM_API_KEY = os.environ["SARVAM_API_KEY"]
SARVAM_MODEL = "saaras:v4"

DEFAULT_KEYTERMS = [
    # Transaction terminology
    "udhar",
    "kharcha",
    "jama",
    "baaki",
    "rupaye",

    # Units
    "kilo",
    "aadha kilo",
    "dozen",

    # Sample vendor products
    "vada pav",
    "misal pav",
    "samosa",
    "cutting chai",
    "kanda bhaji",
    "poha",
    "batata",
    "kanda"
]