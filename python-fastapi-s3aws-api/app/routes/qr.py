import hashlib
import logging
from fastapi import APIRouter, HTTPException, Query

from services.qr_generator import generate_qr_code
from services.s3_aws import upload_to_s3


_logger = logging.getLogger(__name__)

router = APIRouter()

# An http(s) URL with a host and no whitespace.
URL_PATTERN = r"^(?i:https?)://[^\s/?#]+[^\s]*$"
# Stays below what a QR code can hold.
MAX_URL_BYTES = 2048


@router.post("/generate-qr/")
async def generate_qr(url: str = Query(pattern=URL_PATTERN)) -> dict[str, str]:
    """
    Generates a QR code from the provided URL, uploads it to S3, 
    and returns the publicly accessible S3 URL.

    Args:
        url (str): The http(s) URL to encode in the QR code.

    Returns:
        dict: A dictionary containing the S3 URL of the uploaded QR code.

    Raises:
        HTTPException: 422 if the URL is too long, 500 if the upload fails.
            A value that does not match URL_PATTERN is rejected with a 422.
    """

    if len(url.encode()) > MAX_URL_BYTES:
        raise HTTPException(status_code=422, detail="The URL is too long.")

    img_byte_arr = generate_qr_code(url)
    # Hashed so that user input never becomes part of the object key.
    file_name = f"qr_codes/{hashlib.sha256(url.encode()).hexdigest()}.png"
    s3_url = upload_to_s3(file_name, img_byte_arr)

    if s3_url is None:
        _logger.error(f"Failed to upload QR code to S3 bucket for URL: {url}")
        raise HTTPException(status_code=500, detail="Failed to upload QR code to the S3 bucket.")
    
    return {"qr_code_url": s3_url}
