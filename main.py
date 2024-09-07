from fastapi import FastAPI, Request, Cookie, HTTPException
import logging

app = FastAPI()

_LOGGER = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO)

@app.get("/api/login_flow")
async def login_flow(x_auth_request_user: str = Cookie(None)):
    """Fetch and log the x-auth-request-preferred-username from cookie."""
    if x_auth_request_user:
        _LOGGER.info(f"Preferred Username from Cookie: {x_auth_request_user}")
        return {"username": x_auth_request_user}
    else:
        raise HTTPException(status_code=400, detail="Cookie not found.")
