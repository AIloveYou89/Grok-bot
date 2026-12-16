import re,html,subprocess,sys,json,time
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131 Safari/537.36"
def get(u): return subprocess.run(["curl","-sL","-m","30","-A",UA,u],capture_output=True,text=True).stdout
out={}
# careerviet
CV=["https://careerviet.vn/viec-lam/kinh-doanh-ban-hang-tai-ha-noi-c31,1-l4-trang-%d-vi.html","https://careerviet.vn/viec-lam/thuong-mai-dien-tu-tai-ha-noi-c4,1-l4-trang-%d-vi.html" ,"https://careerviet.vn/viec-lam/ban-le-ban-si-tai-ha-noi-c22,1-l4-trang-%d-vi.html"]
for base in CV:
  for p in (1,2,3):
    t=get(base%p)
    for b in t.split('class="job-item')[1:]:
      u=re.search(r'class="job_link" data-id="(\w+)"[^>]*title="([^"]*)"[^>]*href="([^"]+)"',b)
      if not u: continue
      co=re.search(r'class="company-name"[^>]*>(?:<[^>]+>)*\s*([^<]+)',b)
      sal=re.search(r'Lương:\s*([^<]+)',b); d=re.search(r'Cập nhật.*?<time>([^<]+)',b)
      out['cv'+u.group(1)]=dict(src='cv',t=html.unescape(u.group(2)),c=html.unescape(co.group(1)).strip() if co else '',s=sal.group(1) if sal else '',d=d.group(1) if d else '',u='https://careerviet.vn'+u.group(3))
    time.sleep(1)
# 123job
for q in ["trưởng phòng kinh doanh","sales manager","trưởng nhóm kinh doanh","thương mại điện tử","e-commerce","key account","business development","nhân viên kinh doanh","shopee","tiktok shop","AI automation","giám đốc kinh doanh"]:
  t=get("https://123job.vn/tuyen-dung?q=%s&l=H%%C3%%A0+N%%E1%%BB%%99i&sort=new"%q.replace(' ','+'))
  for m in re.finditer(r'<a href="(https://123job.vn/viec-lam/[^"]+)"[^>]*>([^<]+)</a>\s*</div>\s*</div>\s*<p[^>]*>([^<]*)</p>(.*?)</div>\s*</div>',t,re.S):
    rest=re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','|',m.group(4)))); rest=re.sub(r'(\|\s*)+','|',rest)
    out['123'+m.group(1)[-10:]]=dict(src='123',t=html.unescape(m.group(2)).strip(),c=html.unescape(m.group(3)).strip(),s=rest[:120],d='',u=m.group(1))
  time.sleep(1)
json.dump(out,open('lists.json','w'),ensure_ascii=False,indent=0)
for k,v in out.items(): print(v['src'],v['d'],'|',v['t'][:70],'|',v['c'][:35],'|',v['s'][:60],'|',v['u'][-55:])
