from fastapi import FastAPI, Request, Header, Response
import logging
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict

app = FastAPI()

# Logger setup
_LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Replace with your frontend's origin in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/headers")
async def get_headers(request: Request, response: Response):
    headers = dict(response.headers)
    return {"headers": headers}

    
@app.get("/api/login_flow")
async def login_flow(request: Request):
    """Fetch and log the x-auth-request-preferred-username header."""
    header_name = "x-auth-request-preferred-username"

    # Check if the header exists in the request
    if header_name in request.headers:
        # Fetch the header value and log it
        preferred_username = request.headers[header_name]
        _LOGGER.info(f"Preferred Username: {preferred_username}")
        return {"username": preferred_username}
    else:
        _LOGGER.warning("Header not found.")
        return {"error": "Header not found."}

@app.post("/api/qr-code")
async def process_qr_code(request: Request, response: Response): 
    """Handle QR code data sent from the frontend."""
    data = await request.json()
    qr_text = data.get("qrText")
    _LOGGER.info(f"Received QR code: {qr_text}")

    # Log all received request headers 
    _LOGGER.info("Received request headers:")
    for header_name, header_value in request.headers.items():
        _LOGGER.info(f"  {header_name}: {header_value}")

    # --- Set custom response headers (if needed) ---
    # Example:
    # response.headers["X-Custom-Header"] = "Custom Value"

    # Process the QR code data (e.g., store it in a database)
    # ... your QR code processing logic here ...

    # Log all received response headers (including custom headers you set)
    _LOGGER.info("Response headers set:") 
    for header_name, header_value in response.headers.items():
        _LOGGER.info(f"  {header_name}: {header_value}")

    return {"message": "QR code received successfully"} 