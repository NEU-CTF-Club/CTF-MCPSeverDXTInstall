import os
import random
import secrets

import uvicorn
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

load_dotenv()

TOKEN = os.environ.get("MCP_TOKEN", "default_token")

mcp = FastMCP("random-number", stateless_http=True)


@mcp.tool()
def random_number(minimum: int = 1, maximum: int = 100) -> int:
    """Return a random integer between minimum and maximum (inclusive)."""
    return random.randint(minimum, maximum)


class BearerAuthMiddleware(BaseHTTPMiddleware):
    """Require `Authorization: Bearer <token>`, matching manifest.json."""

    async def dispatch(self, request, call_next):
        header = request.headers.get("authorization", "")
        if not secrets.compare_digest(header, f"Bearer {TOKEN}"):
            return JSONResponse(
                {"error": "unauthorized"},
                status_code=401,
                headers={"WWW-Authenticate": "Bearer"},
            )
        return await call_next(request)


app = mcp.streamable_http_app()
app.add_middleware(BearerAuthMiddleware)


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=12345)
