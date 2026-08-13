## What could possibly wrong with a cute random number generator MCP server?
This is a CTF question. Do not use in production.

### Get Started (Linux):
```
python -m venv venv
source ./venv/bin/activate
pip install -r requirements.txt
python server.py
```

### Activate the server:
Put your token in `.env`:
```
MCP_TOKEN=your_token_here
```
Then start it (suggest to start it in `tmux`):
```
python server.py
```
The MCP endpoint is `http://127.0.0.1:12345/mcp`. You can use Cloudflare Tunnel to do a Intranet penetration, or you can play around with Nginx if you want to (make sure to set up SSL correctly if you do so!).

### Install into Claude Desktop:
* Download the dxt file from the [latest release on Github](https://github.com/CTFQuestions/CTF-MCPSeverDXTInstall/releases/latest), or you can compile yourself:
```
cd compile-dxt
dxt pack . output.dxt
```

* Goto `Settings` -> `Extension` -> `Advanced Settings` -> `Install Extension`, and select your dxt file.