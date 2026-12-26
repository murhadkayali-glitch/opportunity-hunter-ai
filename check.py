import os
from playwright.sync_api import sync_playwright
from pathlib import Path
from unittest.mock import patch
import agent,json
with patch('agent.subprocess.check_output',return_value=b'{"match":"connected","connector":{"gateway_base_url":"http://sprite.internal/v1/gateway/test"}}'):
 assert agent.gateway().endswith('/test')
with patch('agent.subprocess.check_output',return_value=b'{"match":"restricted"}'):
 try: agent.gateway();raise AssertionError
 except RuntimeError: pass
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path=os.getenv('CHROME_BIN'),args=['--no-sandbox'])
 for width in [390,1280]:
  page=browser.new_page(viewport={'width':width,'height':900})
  errors=[]
  page.on("pageerror",lambda e: errors.append(str(e)))
  page.goto(Path('index.html').resolve().as_uri())
  assert page.locator('.card').count()==6
  assert page.evaluate('document.body.scrollWidth<=innerWidth')
  assert page.evaluate('assess(samples[0]).net')==54
  assert page.evaluate('assess(samples[3],Date.parse("2027-01-03")).state')=='Skip'
  assert page.evaluate('assess(samples[2]).net') is None
  page.fill('#cap','9')
  assert page.evaluate('assess(samples[0]).state')=='Skip'
  page.click('#add summary')
  page.fill('#raw','تصميم مقابل إيداع <img src=x onerror=alert(1)>')
  page.fill('#eff','1')
  page.click('#entry button')
  assert page.locator('#detail .pill').inner_text()=='Skip'
  assert not page.locator('#detail img').count()
  page.click('#yes')
  assert page.evaluate('assess(rows.at(-1)).state')=='Skip'
  page.click('#add summary')
  page.click('#entry button')
  assert page.locator('.card').count()==7
  page.route('https://api.github.com/**',lambda route:route.fulfill(status=403,body='limit'))
  page.click('#scan')
  page.wait_for_function("document.getElementById('notice').textContent.includes('unavailable')",timeout=4000)
  assert not errors,errors
  print('PASS',width)
 browser.close()
