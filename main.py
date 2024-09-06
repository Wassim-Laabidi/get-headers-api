from fastapi import FastAPI, Request
import logging
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Logger setup
_LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (or specify the ones you need)
    allow_headers=["*"],  # Allow all headers (or specify the ones you need)
)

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
async def process_qr_code(request: Request):
    """Handle QR code data sent from the frontend."""
    data = await request.json()
    qr_text = data.get("qrText")
    _LOGGER.info(f"Received QR code: {qr_text}")
    # Process the QR code data (e.g., store it in a database)
    return {"message": "QR code received successfully"}