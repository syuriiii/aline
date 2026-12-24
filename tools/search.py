import sys,json,urllib.parse,subprocess
term=sys.argv[1]; extra=sys.argv[2] if len(sys.argv)>2 else ''
u=f"https://api.magnific.com/v1/videos?term={urllib.parse.quote(term)}&limit=12{extra}"
d=json.loads(subprocess.run(['curl','-s',u],capture_output=True,text=True).stdout)
if 'data' not in d: print(d); sys.exit()
for v in d['data']:
    th=[t['url'] for t in v['thumbnails'] if 'large' in t['url']] or [v['thumbnails'][-1]['url']]
    print(v['id'],'P' if v['premium'] else 'F',v['aspect_ratio'],v['quality'],v['duration'],'AI' if v.get('is_ai_generated') else '',v['name'][:80],'|',th[0])
