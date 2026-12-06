import json,urllib.request,os,re,time
B='https://mastodon.social'
def g(u):
    req=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'})
    return json.load(urllib.request.urlopen(req,timeout=30))
def dl(url,path):
    if os.path.exists(path):return
    try:
        req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
        open(path,'wb').write(urllib.request.urlopen(req,timeout=60).read())
    except Exception as e: print('ERR',url,e)
accts=['annabelle_67','apicard1','charles_pi','chloepicard','camille_martin_90','JeanBenoit','s_keller','rpicard5','asta56']
summary=[]
for a in accts:
    acc=g(f'{B}/api/v1/accounts/lookup?acct={a}');aid=acc['id']
    sts=[];mx=''
    while True:
        r=g(f'{B}/api/v1/accounts/{aid}/statuses?limit=40'+(f'&max_id={mx}' if mx else ''))
        if not r:break
        sts+=r;mx=r[-1]['id']
    fol=g(f'{B}/api/v1/accounts/{aid}/followers?limit=80');fing=g(f'{B}/api/v1/accounts/{aid}/following?limit=80')
    hist={}
    for s in sts:
        if s.get('edited_at'):
            hist[s['id']]=g(f"{B}/api/v1/statuses/{s['id']}/history")
    json.dump({'account':acc,'statuses':sts,'followers':fol,'following':fing,'edit_history':hist,'fetched_at':time.strftime('%Y-%m-%dT%H:%M:%S')},open(f'{a}.json','w'),ensure_ascii=False,indent=1)
    os.makedirs(f'media/{a}',exist_ok=True)
    for k in ('avatar','header'):
        if 'missing' not in acc[k]: dl(acc[k],f"media/{a}/_{k}{os.path.splitext(acc[k])[1]}")
    for s in sts:
        for m in s['media_attachments']:
            dl(m['url'],f"media/{a}/{s['created_at'][:10]}_{s['id']}_{os.path.basename(m['url'])}")
    for sid,h in hist.items():
        for i,v in enumerate(h):
            for m in v['media_attachments']:
                dl(m['url'],f"media/{a}/EDIT_{sid}_v{i+1}_{os.path.basename(m['url'])}")
    summary.append(f"{a}: {len(sts)} posts, {len(hist)} posts edités")
print('\n'.join(summary))
