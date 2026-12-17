import os
from pathlib import Path
from dotenv import load_dotenv


# For local runs. In containers the file is absent and Docker provides the variables.
load_dotenv(dotenv_path=Path(__file__).resolve().parents[2] / ".env.local")


DEFAULT_LOG_MESSAGE_FORMAT = os.getenv("DEFAULT_LOG_MESSAGE_FORMAT")

ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS").split('|')
ALLOWED_METHODS = os.getenv("ALLOWED_METHODS").split('|')
ALLOWED_HEADERS = os.getenv("ALLOWED_HEADERS").split('|')

AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_KEY")
S3_BUCKET_NAME = os.getenv("S3_BUCKET_NAME")
