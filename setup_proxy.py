# Parse NODE_LINK (vless reality vision) -> sing-box client config, mixed inbound 127.0.0.1:1080
import os, json, urllib.parse, sys
link = os.environ.get("NODE_LINK", "").strip()
if not link:
    print("NODE_LINK empty, skip proxy"); sys.exit(0)
u = urllib.parse.urlparse(link)
q = dict(urllib.parse.parse_qsl(u.query))
if u.scheme != "vless":
    print("only vless link supported"); sys.exit(1)
out = {"type": "vless", "tag": "out", "server": u.hostname, "server_port": u.port,
       "uuid": urllib.parse.unquote(u.username), "flow": q.get("flow", ""),
       "tls": {"enabled": True, "server_name": q.get("sni", ""),
               "utls": {"enabled": True, "fingerprint": q.get("fp", "chrome")},
               "reality": {"enabled": True, "public_key": q.get("pbk", ""), "short_id": q.get("sid", "")}}}
cfg = {"log": {"level": "warn"},
       "inbounds": [{"type": "mixed", "tag": "in", "listen": "127.0.0.1", "listen_port": 1080}],
       "outbounds": [out]}
open("sing-box-config.json", "w").write(json.dumps(cfg))
print("config written")
