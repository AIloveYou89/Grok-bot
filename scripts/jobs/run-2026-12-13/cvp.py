import re,html,glob
sent=open('../da-gui.md').read()
seen={}
for f in sorted(glob.glob('cvk_*.html'))+['cv1.html']:
    s=open(f).read()
    for it in s.split('class="job-item')[1:]:
        t=re.search(r'class="job_link" data-id="(\w+)"[^>]*title="([^"]*)"[^>]*href="([^"]+)"',it)
        if not t: continue
        c=re.search(r'class="company-name"[^>]*title="([^"]*)"',it)
        sal=re.search(r'Lương:\s*([^<]*)<',it)
        tm=re.search(r'<time[^>]*>([^<]*)<',it)
        dates=re.findall(r'\d\d-\d\d-\d{4}',it)
        new='Mới' if '"new">Mới' in it else ''
        seen[t.group(1)]=(new,tm and tm.group(1),dates,html.unescape(c.group(1)) if c else '',html.unescape(t.group(2)),sal and sal.group(1).strip() or 'Cạnh tranh',t.group(3),'SENT' if t.group(1) in sent else '')
for k,v in seen.items():
    if v[-1]: continue
    print(k,*v,sep=' | ')
