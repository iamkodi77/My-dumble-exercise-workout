"""Local preview harness for the extension popup.

Injects a tiny `chrome.storage` / `chrome.tabs` shim so popup.html can be opened
in a normal browser tab (@ http://localhost:8099/popup.html).
"""
import http.server, socketserver, os, sys, urllib.parse

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "extension")
PORT = int(os.environ.get("PORT", "8099"))

SHIM = b"""<script>
(function(){
  if (window.chrome && chrome.storage) return;
  var store = {};
  try { store = JSON.parse(localStorage.getItem('__mock') || '{}'); } catch(e) {}
  window.chrome = {
    storage: { local: {
      get: function(k, cb){ var o={}; if(store[k]) o[k]=store[k]; setTimeout(function(){cb(o);},0); },
      set: function(obj, cb){ Object.keys(obj).forEach(function(k){store[k]=obj[k];});
        localStorage.setItem('__mock', JSON.stringify(store)); if(cb) setTimeout(cb,0); }
    }},
    tabs: { create: function(o){ window.open(o.url, '_blank'); } },
    runtime: { getURL: function(p){ return p; } }
  };
})();
</script>
"""

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)

    def do_GET(self):
        path = urllib.parse.urlparse(self.path).path.lstrip("/") or "popup.html"
        full = os.path.join(ROOT, path)
        if not os.path.isfile(full):
            self.send_error(404)
            return
        if path.endswith(".html"):
            body = open(full, "rb").read()
            shim = SHIM if b"chrome.storage" in body else b""
            body = body.replace(b"<head>", b"<head>" + shim, 1)
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
            return
        super().do_GET()

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("0.0.0.0", PORT), H) as s:
        print("preview on", PORT, "root", ROOT)
        s.serve_forever()
