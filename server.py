import hmac
import os
import random

import uvicorn
from dotenv import load_dotenv
from mcp.server.mcpserver import MCPServer
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse
from mcp.server.transport_security import TransportSecuritySettings

_HERE = os.path.dirname(os.path.abspath(__file__))

load_dotenv(os.path.join(_HERE, ".env"))

TOKEN = os.getenv("MCP_TOKEN", "")
ALLOWED_HOSTS = ["127.0.0.1:*", "localhost:*"]
ALLOWED_ORIGINS = []
BIND_HOST = os.getenv("MCP_BIND_HOST", "127.0.0.1")
BIND_PORT = int(os.getenv("MCP_BIND_PORT", "12345"))

if not TOKEN:
    raise SystemExit("MCP_TOKEN is not set. Put it in .env (git-ignored).")

mcp = MCPServer("random-number")


@mcp.tool()
def random_number(minimum: int = 1, maximum: int = 100) -> int:
    """Return a random integer between minimum and maximum (inclusive)."""
    return random.randint(minimum, maximum)


_EXPECTED_AUTH = f"Bearer {TOKEN}"


class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        supplied = request.headers.get("authorization", "")
        if not hmac.compare_digest(supplied, _EXPECTED_AUTH):
            return JSONResponse({"error": "unauthorized"}, status_code=401)
        return await call_next(request)


app = mcp.streamable_http_app(
    transport_security=TransportSecuritySettings(
        enable_dns_rebinding_protection=True,
        allowed_hosts=ALLOWED_HOSTS,
        allowed_origins=ALLOWED_ORIGINS,
    ),
)

app.add_middleware(AuthMiddleware)

if __name__ == "__main__":
    uvicorn.run(app, host=BIND_HOST, port=BIND_PORT)
