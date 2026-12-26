"""Run only in the authorized free-credit organization. Uses the Fly CLI."""
import argparse,os,pathlib,subprocess,shutil,sys
os.chdir(pathlib.Path(__file__).resolve().parent)
org=os.environ.get('FLY_ORG') or sys.exit('Set FLY_ORG to the approved organization slug')
name='opportunity-hunter-ai'
cli=shutil.which('fly') or shutil.which('flyctl')
def call(*args,read=False):
    p=subprocess.run([cli,'sprites',*args,'-o',org],capture_output=read,check=True,text=True)
    return p.stdout
def main():
    p=argparse.ArgumentParser()
    p.add_argument('--free-credit-confirmed',action='store_true',help='Welcome balance checked, no card and no paid billing')
    p.add_argument('--resume',action='store_true',help='Use only for a Sprite created by this script')
    options=p.parse_args()
    if not cli or not options.free_credit_confirmed:sys.exit('Check the Fly CLI, account, available trial credit and billing first.')
    existing=call('list','--quiet',read=True).splitlines()
    if name in existing and not options.resume:sys.exit('Existing Sprite found. Review ownership before resuming.')
    if name not in existing:
        call('create',name,'--skip-console','--no-start','--idle-timeout','45s','--max-cpus','1','--max-ram-gb','1')
        call('spend-limit','set',name,'0.35')
    call('config','update',name,'--url-auth','sprite','--private-access','admins','--auto-idle','--idle-timeout','45s')
    call('file','push','-p','-s',name,'agent.py','/home/sprite/hunter/agent.py')
    call('file','push','-p','-s',name,'index.html','/home/sprite/hunter/index.html')
    call('services','register',name,'http','--port','8080','--cwd','/home/sprite/hunter','--env','HOST=0.0.0.0','--env','HUNTER_PUBLIC=0','--cmd','python3 agent.py')
    call('services','start',name,'http')
    test="""import json,time,urllib.request
for n in range(8):
 try:
  urllib.request.urlopen('http://localhost:8080/',timeout=3).close()
  break
 except OSError:time.sleep(1)
data=json.load(urllib.request.urlopen('http://localhost:8080/scan',timeout=25))
assert 'connector' in data['source'] and data['rows']
assert all(r['url'].startswith('https://github.com/') for r in data['rows'])
print(data['source'],data['at'],len(data['rows']),'public leads')"""
    subprocess.run([cli,'sprites','exec','-o',org,'-s',name,'--no-port-forward','--timeout','50s','--','python3','-c',test],check=True)
    call('info',name)
if __name__=='__main__':main()
