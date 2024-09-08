from fastapi import FastAPI, Request, Header, Response, Cookie, HTTPException
import logging
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

_LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class HeaderData(BaseModel):
    xAuthUser: str
    xAuthUsername: str
    xAuthToken: str

@app.get("/api/login_flow")
async def login_flow(x_auth_request_user: str = Cookie(None)):
    """Fetch and log the x-auth-request-preferred-username from cookie."""
    if x_auth_request_user:
        _LOGGER.info(f"Preferred Username from Cookie: {x_auth_request_user}")
        return {"username": x_auth_request_user}
    else:
        raise HTTPException(status_code=400, detail="Cookie not found.")


@app.post("/api/qr-code")
async def process_qr_code(request: Request, response: Response): 
    """Handle QR code data sent from the frontend."""
    data = await request.json()
    qr_text = data.get("qrText")
    _LOGGER.info(f"Received QR code: {qr_text}")

    _LOGGER.info("Received request headers:")
    for header_name, header_value in request.headers.items():
        _LOGGER.info(f"  {header_name}: {header_value}")

    _LOGGER.info("Response headers set:") 
    for header_name, header_value in response.headers.items():
        _LOGGER.info(f"  {header_name}: {header_value}")

    return {"message": "QR code received successfully"} 

@app.post("/api/store-headers")
async def store_headers(data: HeaderData):
    """Store OAuth2 headers sent from frontend."""
    _LOGGER.info(f"Received OAuth2 Headers: {data}")
    
    # You can store or process the headers as needed
    return {"message": "Headers received and processed"}

    from flask import Flask, request, jsonify
from flask_cors import CORS



@app.route('/api/store-headers', methods=['POST'])
def store_headers():
    x-auth-request-preferred-username = request.cookies.get('x-auth-request-preferred-username')
    x-auth-request-access-token = request.cookies.get('x-auth-request-access-token')

    print(f'x-auth-request-preferred-username: {x_auth_username}')
    print(f'x-auth-request-access-token: {x_auth_token}')
    
    
    return jsonify({'message': 'Headers stored successfully'})
