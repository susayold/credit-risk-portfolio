"""Fetch one or two non-adjacent blocks per quarter and verify each public LFS digest."""
from pathlib import Path
import sys,hashlib,json,concurrent.futures,subprocess,time
root=Path('raw');root.mkdir(exist_ok=True)
def get(x):
 path=root/(x['key']+'.pq')
 def ok():return path.exists() and hashlib.sha256(path.read_bytes()).hexdigest()==x['sha256']
 if ok():return
 for rep in range(3):
  tmp=path.with_suffix('.part')
  r=subprocess.run(['curl','-fsSL','--max-time','75',x['url'],'-o',str(tmp)],capture_output=True)
  if not r.returncode:
   tmp.replace(path)
   if ok():print('OK',x['key'],flush=True);return
  time.sleep(2+rep)
 print('FAILED',x['key'],r.stderr[:120],flush=True)
if __name__=='__main__':
 xs=json.load(open('manifest.json'))
 with concurrent.futures.ThreadPoolExecutor(7) as pool:list(pool.map(get,xs))
