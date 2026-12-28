import json,pathlib,hashlib,subprocess,concurrent.futures as cf
root=pathlib.Path('fm');root.mkdir(exist_ok=True)
tree=json.load(open('data/Freddie.json'))
def get(a):
 key=a['path'][-12:-8];f=root/(key+'.pq')
 def ok():
  return f.exists() and f.stat().st_size==a['size'] and hashlib.sha1(b'blob '+str(f.stat().st_size).encode()+b'\0'+f.read_bytes()).hexdigest()==a['sha']
 if not ok():
  u='https://raw.githubusercontent.com/DrellQ/open-sflld-risk-/'+tree['sha']+'/'+a['path']
  subprocess.run(['curl','-fsSL','--retry','3','--max-time','165',u,'-o',str(f)],check=True)
 assert ok(),key
 print(key,'verified',flush=True)
with cf.ThreadPoolExecutor(4) as pool:list(pool.map(get,tree['tree']))
