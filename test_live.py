"""End-to-end live test in public mode. Uses no Sprite, API key or credentials."""
import os,threading,agent
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer
os.environ['HUNTER_PUBLIC']='1'
with ThreadingHTTPServer(('127.0.0.1',0),agent.Handler) as server:
 threading.Thread(target=server.serve_forever,daemon=True).start()
 with sync_playwright() as p:
  b=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--no-sandbox'])
  page=b.new_page(viewport={'width':390,'height':840})
  errors=[]
  page.on("pageerror",lambda e:errors.append(str(e)))
  page.goto('http://127.0.0.1:'+str(server.server_port))
  page.click("#scan")
  page.wait_for_function("!document.getElementById('scan').disabled",timeout=30000)
  print(page.inner_text("#notice"))
  assert 'Public GitHub API' in page.inner_text('#notice')
  assert page.locator('.card').count()>2
  assert page.evaluate('document.body.scrollWidth<=innerWidth')
  assert not errors
  b.close()
 server.shutdown()
