# Helper for the ten-vertical scripts: one model call through Claude Code on a subscription, and a temp file for a system prompt.
# Needs Claude Code installed and the CLAUDE_CODE_EXECPATH environment variable pointing at its executable.
import json,os,subprocess,tempfile
X=os.environ.get('CLAUDE_CODE_EXECPATH','claude')
W=os.path.join(tempfile.gettempdir(),'jtwork'); os.makedirs(W,exist_ok=True)
def call(model,sysfile,msg,tries=3):
    err=''
    for _ in range(tries):
        try:
            r=subprocess.run([X,'-p','--safe-mode','--model',model,'--system-prompt-file',sysfile,'--tools','','--setting-sources','','--strict-mcp-config','--no-session-persistence','--output-format','json'],input=msg,capture_output=True,text=True,encoding='utf8',cwd=W,timeout=400)
            o=json.loads(r.stdout[r.stdout.index('{'):])
            if o.get('is_error'): err=str(o.get('result'))[:200]; continue
            t=o['result']; return json.loads(t[t.index('{'):t.rindex('}')+1]),o.get('total_cost_usd',0),list(o.get('modelUsage',{}))
        except Exception as e: err=repr(e)[:200]
    return {'error':err},0,[]
def sysf(name,text):
    p=os.path.join(W,name); open(p,'w',encoding='utf8').write(text); return p
