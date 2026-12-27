import json, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
URL="http://sprite.internal/v1/gateway/custom_api/lYpWs4YjaxNr7FDycFR0Iw/v1/apps?org_slug=personal"
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            data=json.load(urllib.request.urlopen(URL,timeout=10))
            msg=f"Le Agent online. Fly apps: {data.get('total_apps',0)}. Connector: Fly.io Machines read-only."
        except Exception as e:
            msg=f"Le Agent online. Connector check failed: {e}"
        body=f"<h1>Le Agent</h1><p>{msg}</p><p>Personal agent on Fly.io Sprite, using Sprites connector.</p>".encode()
        self.send_response(200); self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(body)
HTTPServer(("0.0.0.0",8080),H).serve_forever()
