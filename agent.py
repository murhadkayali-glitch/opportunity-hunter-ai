"""Read-only discovery through a Fly Sprites 2 GitHub connector."""
import json, subprocess, urllib.request, urllib.parse, re, os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from datetime import datetime,timezone
from threading import Lock
from time import monotonic

ROOT=Path(__file__).resolve().parent
lock=Lock()
cache=None
class Direct(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*args): return None

def gateway():
    info=json.loads(subprocess.check_output(['sprite-env','connectors','find','github'],timeout=7))
    if info.get('match')!='connected': raise RuntimeError('Connector unavailable')
    base=info['connector']['gateway_base_url'].rstrip('/')
    if not base.startswith('http://sprite.internal/v1/gateway/'): raise ValueError('Gateway not recognized')
    return base

def discover():
    public=os.getenv('HUNTER_PUBLIC')=='1'
    base='https://api.github.com' if public else gateway()
    query='is:issue is:public is:open no:assignee label:bounty'
    url=base+'/search/issues?'+urllib.parse.urlencode(dict(q=query,sort='updated',per_page=40))
    req=urllib.request.Request(url,headers={'Accept':'application/vnd.github+json','User-Agent':'OpportunityHunter'})
    with urllib.request.build_opener(urllib.request.ProxyHandler() if public else urllib.request.ProxyHandler({}), Direct()).open(req,timeout=12) as resp:
        data=json.loads(resp.read(3000000))
    rows=[]
    for item in data['items']:
        link=item['html_url']
        if not re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+/issues/\d+',link): continue
        rows.append(dict(title=item['title'][:150],body=(item.get('body') or '')[:10000],url=link,kind='lead',updated=item['updated_at']))
    return dict(rows=rows,source='Public GitHub API' if public else 'Fly Sprite · GitHub connector',at=datetime.now(timezone.utc).isoformat())

class Handler(BaseHTTPRequestHandler):
    def send(self,status,body,mime):
        self.send_response(status)
        for key,val in [('Content-Type',mime),('Cache-Control','no-store'),('X-Content-Type-Options','nosniff'),('Content-Length',str(len(body)))]:self.send_header(key,val)
        self.end_headers()
        self.wfile.write(body)
    def do_GET(self):
        global cache
        if self.path=='/':return self.send(200,(ROOT/'index.html').read_bytes(),'text/html; charset=utf-8')
        if self.path!='/scan':return self.send_error(404)
        try:
            with lock:
                if not cache or monotonic()-cache[0]>300:
                    cache=(monotonic(),json.dumps(discover()).encode())
                payload=cache[1]
            self.send(200,payload,'application/json')
        except (OSError,ValueError,KeyError,RuntimeError,subprocess.SubprocessError):
            self.send(503,b'{"error":"Check Sprite GitHub connector and search permissions."}','application/json')
if __name__=='__main__':
    ThreadingHTTPServer((os.getenv('HOST','127.0.0.1'),int(os.getenv('PORT','8080'))),Handler).serve_forever()
