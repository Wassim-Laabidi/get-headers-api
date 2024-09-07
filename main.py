from fastapi import FastAPI, Request, Response, Cookie, HTTPException
import logging

app = FastAPI()

_LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

@app.get("/api/headers")
async def get_headers(request: Request, response: Response):
    headers = dict(request.headers)
    return {"headers": headers}

@app.get("/api/login_flow")
async def login_flow(request: Request, x_auth_request_user: str = Cookie(None)):
    """Fetch and log the x-auth-request-preferred-username header or the cookie."""
    if x_auth_request_user:
        _LOGGER.info(f"Preferred Username from Cookie: {x_auth_request_user}")
        return {"username": x_auth_request_user}
    else:
        raise HTTPException(status_code=400, detail="Cookie not found.")

@app.post("/api/qr-code")
async def process_qr_code(request: Request):
    """Handle QR code data and access stored cookies."""
    data = await request.json()
    qr_text = data.get("qrText")
    _LOGGER.info(f"Received QR code: {qr_text}")

    x_auth_request_user = request.cookies.get('x-auth-request-user')

    if x_auth_request_user:
        _LOGGER.info(f"Found x-auth-request-user from cookies: {x_auth_request_user}")
    else:
        _LOGGER.warning("No x-auth-request-user cookie found.")

    return {"message": "QR code received successfully", "user": x_auth_request_user}
