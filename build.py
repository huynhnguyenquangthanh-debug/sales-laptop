#!/usr/bin/env python3
import pathlib, re, shutil
SRC=pathlib.Path.home()/'workspace/build-apk-local/src/app/src/main/assets/www/index.html'
OUT=pathlib.Path(__file__).parent
s=SRC.read_text(encoding='utf-8')
# strip real-data seeds (public Pages): real data comes from Supabase after login
s=re.sub(r"const CKQ3_2026=\[.*?\];","const CKQ3_2026=[];",s,flags=re.S)
s=re.sub(r"const CK_LOCK_SEED=\[[^\]]*\];","const CK_LOCK_SEED=[];",s)
s=re.sub(r"const raceSeed=\(\)=>\[.*?\];","const raceSeed=()=>[];",s,flags=re.S)
s=s.replace('<meta name="mobile-web-app-capable" content="yes">',
 '<meta name="mobile-web-app-capable" content="yes"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon.svg">')
css=r'''
<style id="laptop-css">
/* Nen xam dam theo mau user chot 30/12: bg #2b2b2b, sidebar #232323, the #363636, chu sang */
:root,:root[data-theme="dark"],:root[data-theme="light"]{--bg:#2b2b2b;--bg-grad:none;--card:#363636;--card-hi:#3d3d3d;--card2:#404040;--nav-bg:#232323;--nav-bd:#454545;--nav-sh:0 10px 28px rgba(0,0,0,.35);--nav-pill:rgba(240,100,0,.25);--nav-pill-sh:none;--nav-on:#fb923c;--tx:#f5f5f5;--mu:#c9c9c9;--ac:#fb923c;--ac2:#f5f5f5;--ic-d:#c9c9c9;--on:#18181b;--bd:#4a4a4a;--bd-in:#4a4a4a;--card-bd:#4a4a4a;--hc-bd:#4a4a4a;--hc-sh:0 2px 10px rgba(0,0,0,.28);--hc-sh-hv:0 6px 18px rgba(0,0,0,.36);--hc-sh-act:0 2px 8px rgba(0,0,0,.32);--chip-bg:#404040;--chip-tx:#f5f5f5;--chip-in:#4a4a4a;--wa:#fb923c;--ok:#f5f5f5;--p1:#404040;--p2:rgba(240,100,0,.22);--p3:#404040;--p4:#404040;--p5:rgba(240,100,0,.22);--p6:#404040;--rd:#f5f5f5;--sh:rgba(0,0,0,.30);--sh-hi:rgba(0,0,0,.42);--bar-bg:#4a4a4a;--hv-bg:rgba(251,146,60,.18);--ok-bg:#404040;--wa-bg:rgba(251,146,60,.20);--del-bg:rgba(248,113,113,.18);--del-tx:#fca5a5;--ov:rgba(0,0,0,.55);--rpl:rgba(255,255,255,.14);color-scheme:dark}
html,body{background:#2b2b2b;color:#f5f5f5}
.sub-opt.on,.lf-chip.on{background:#111111!important;color:#ffffff!important;border-color:#111111!important}
@media(min-width:900px){
 :root{--sat:0px;--navh:0px}
 body{padding:24px 28px 40px 238px!important;max-width:1280px;margin:0 auto;font-size:15px}
 nav#nv{left:0!important;right:auto!important;top:0!important;bottom:0!important;width:210px;height:100vh!important;border-radius:0!important;display:flex!important;flex-direction:column;align-items:stretch;gap:6px;padding:86px 16px 20px;background:#232323;border:0;border-right:1px solid #454545;box-shadow:none}
 nav#nv::before{content:"✓  SALES";position:absolute;top:24px;left:20px;color:#fff;font:950 24px system-ui;letter-spacing:.5px}
 nav#nv button,nav#nv button.nv-fab{flex:none;min-height:50px;height:50px;flex-direction:row;justify-content:flex-start;gap:12px;padding:0 14px;border-radius:12px;color:#e8e8e8}
 nav#nv .ic,nav#nv button.nv-fab .ic{width:26px;height:26px;background:none;color:inherit;box-shadow:none;border-radius:0}
 nav#nv .nv-lb{font-size:15px;font-weight:700;text-align:left}
 nav#nv button.on{background:#f06400;color:#000}
 nav#nv .nv-ind{display:none}
 body.kb nav#nv,body.navhide nav#nv{transform:none!important;opacity:1!important;pointer-events:auto!important}
 body::before{display:none!important}
 .sub-seg{top:12px}.sub-seg.rep-seg{grid-template-columns:repeat(9,minmax(0,1fr))}.rep-seg .sub-opt{grid-column:auto}
 #undo{left:238px;right:28px;bottom:24px}
 .order-foot{bottom:18px}
 #ts{bottom:24px}
}
#laptools{position:fixed;right:16px;bottom:16px;z-index:9990;display:flex;gap:8px}
#laptools button{background:#f06400;color:#000;border:0;border-radius:12px;padding:11px 14px;font-weight:900;box-shadow:0 8px 24px rgba(0,0,0,.35);cursor:pointer}
#laptools button.alt{background:#404040;color:#fff}
#laplogin{position:fixed;inset:0;z-index:9995;background:#2b2b2b;color:#fff;display:none;place-items:center;padding:20px}
#laplogin .box{width:min(400px,100%);background:#363636;border:1px solid #454545;border-radius:20px;padding:26px}
#laplogin input{width:100%;box-sizing:border-box;margin:8px 0;padding:14px;border-radius:12px;border:1px solid #555;background:#2b2b2b;color:#fff;font-size:16px}
#laplogin button{width:100%;padding:14px;border:0;border-radius:12px;background:#f06400;color:#000;font-weight:950;margin-top:8px;cursor:pointer}
</style>
'''
s=s.replace('</head>',css+'</head>',1)
shim=r'''
<script>
/* SALES laptop PWA shim: web download/share, install, floating window, shortcuts */
(function(){
 const dl=async(name,blob)=>{if(window.showSaveFilePicker){try{const ext=(name.split('.').pop()||'').toLowerCase(),types=ext?[{description:'File SALES',accept:{[blob.type||'application/octet-stream']:['.'+ext]}}]:undefined;const h=await showSaveFilePicker({id:'sales-luu-file',suggestedName:name,types});const w=await h.createWritable();await w.write(blob);await w.close();return}catch(e){if(e&&e.name==='AbortError')return}}const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},800)};
 window.__LAPTOP_VER='v3.76';
 if(!window.AndroidBridge)window.AndroidBridge={
  getAppVersion:()=>'{"name":"1.276","code":277}',
  isSystemDark:()=>matchMedia('(prefers-color-scheme:dark)').matches,
  setTheme:()=>{},ensureNoMedia:()=>{},consumePhotoTicks:()=>'[]',
  openUrl:u=>window.open(u,'_blank'),
  shareText:t=>{if(navigator.share)navigator.share({text:t}).catch(()=>{});else if(navigator.clipboard)navigator.clipboard.writeText(t)},
  saveBase64File:(name,b64,mime)=>{try{const bin=atob(b64),arr=new Uint8Array(bin.length);for(let i=0;i<bin.length;i++)arr[i]=bin.charCodeAt(i);dl(name,new Blob([arr],{type:mime||'application/octet-stream'}));return true}catch(e){return false}},
  saveBackupFile:(name,text)=>{dl(name,new Blob([text],{type:'application/json'}));return true},
  listBackupFiles:()=>'[]',readBackupFile:()=>'',
  b2LocalCount:()=>'{"count":0}',
  b2Sync:async(id,key,mode)=>{
   const done=(state,msg,extra)=>{try{window.__onB2(JSON.stringify(Object.assign({state,mode,msg},extra||{})))}catch(e){}};
   try{
    const enc=new TextEncoder(),hex=b=>[...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,'0')).join('');
    const sha=async t=>hex(await crypto.subtle.digest('SHA-256',typeof t==='string'?enc.encode(t):t));
    const hmac=async(k,t)=>crypto.subtle.sign('HMAC',await crypto.subtle.importKey('raw',typeof k==='string'?enc.encode(k):k,{name:'HMAC',hash:'SHA-256'},false,['sign']),enc.encode(t));
    const now=new Date(),amz=now.toISOString().replace(/[:-]|\.\d{3}/g,''),day=amz.slice(0,8);
    const host='pharmacist-anh.s3.us-west-004.backblazeb2.com',qs='list-type=2&max-keys=1000';
    const payload=await sha('');
    const canon='GET\n/\n'+qs+'\nhost:'+host+'\nx-amz-content-sha256:'+payload+'\nx-amz-date:'+amz+'\n\nhost;x-amz-content-sha256;x-amz-date\n'+payload;
    const scope=day+'/us-west-004/s3/aws4_request';
    const sts='AWS4-HMAC-SHA256\n'+amz+'\n'+scope+'\n'+await sha(canon);
    let k=await hmac('AWS4'+key,day);k=await hmac(k,'us-west-004');k=await hmac(k,'s3');k=await hmac(k,'aws4_request');
    const sig=hex(await hmac(k,sts));
    const r=await fetch('https://'+host+'/?'+qs,{headers:{Authorization:'AWS4-HMAC-SHA256 Credential='+id+'/'+scope+', SignedHeaders=host;x-amz-content-sha256;x-amz-date, Signature='+sig,'x-amz-content-sha256':payload,'x-amz-date':amz}});
    if(!r.ok)throw new Error('B2 HTTP '+r.status);
    const xml=await r.text(),remote=(xml.match(/<Key>/g)||[]).length;
    done('done',mode==='test'?'Đã kết nối kho ảnh B2 · '+remote+' ảnh trên kho':'Kho B2 có '+remote+' ảnh. Laptop chưa giữ ảnh local nên chưa đẩy/tải thêm.',{local:0,remote,missingUp:0,missingDown:remote});
   }catch(e){done('error','Chưa nối được B2 trên laptop ('+e.message+'). Có thể bucket chưa mở CORS cho trang này.',{errors:[String(e.message||e)]})}
  },
cleanupStats:()=>'{}',cleanupRun:()=>{},
  ycCheckImages:()=>'{}',ycZipPick:()=>{},ycZipPickUpgrade:()=>{},ycZipCancel:()=>{},ycImgDelete:()=>{},ycEditExternal:()=>{},
    
  pinHomeWidget:()=>false,pinDailyReportWidget:()=>false,pinDiscountPhotoWidget:()=>false,pinPhotoCheckWidget:()=>false,
  updateWidgetSummary:()=>{},updateDailyReportWidget:()=>{},updateDiscountPhotoWidget:()=>{},updatePhotoCheckWidget:()=>{}
 };
 try{const d=JSON.parse(localStorage.getItem('dh-dev')||'null');if(!d)localStorage.setItem('dh-dev',JSON.stringify({id:'laptop-'+Math.random().toString(36).slice(2,9),label:'Laptop'}))}catch(e){}
 if('serviceWorker' in navigator){let swReloaded=false;navigator.serviceWorker.addEventListener('controllerchange',()=>{if(swReloaded)return;swReloaded=true;location.reload()});addEventListener('load',()=>navigator.serviceWorker.register('sw.js',{updateViaCache:'none'}).then(reg=>{reg.update().catch(()=>{});setInterval(()=>reg.update().catch(()=>{}),60000)}).catch(()=>{}));}
 window.__lapReload=async()=>{try{const ks=await caches.keys();await Promise.all(ks.map(k=>caches.delete(k)))}catch(e){}try{const regs=await navigator.serviceWorker.getRegistrations();await Promise.all(regs.map(r=>r.unregister()))}catch(e){}location.reload()};
 document.addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-lapreload]'))window.__lapReload()});
 let deferred=null;
 addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferred=e;const b=document.getElementById('lapinstall');if(b)b.style.display=''});
 document.addEventListener('DOMContentLoaded',()=>{
  const tools=document.createElement('div');tools.id='laptools';
  tools.innerHTML='<button id="lapinstall" style="display:none">Cài đặt ứng dụng</button><button id="lapfloat" class="alt">Cửa sổ nổi</button>';
  document.body.appendChild(tools);
  const ib=document.getElementById('lapinstall');
  if(matchMedia('(display-mode: standalone)').matches)ib.style.display='none';
  ib.onclick=async()=>{if(deferred){deferred.prompt();await deferred.userChoice;deferred=null;ib.style.display='none'}
   else alert('Chrome/Edge: bấm biểu tượng Cài đặt ở thanh địa chỉ, hoặc menu ⋮ → Cài đặt SALES / Lưu và chia sẻ → Cài đặt trang này dưới dạng ứng dụng. Xong ghim biểu tượng SALES lên Desktop/taskbar.')};
  if(!deferred&&!matchMedia('(display-mode: standalone)').matches)ib.style.display='';
  document.getElementById('lapfloat').onclick=async()=>{
   try{
    if(window.documentPictureInPicture&&documentPictureInPicture.requestWindow){
     const pip=await documentPictureInPicture.requestWindow({width:420,height:720});
     const f=pip.document.createElement('iframe');f.src=location.href;f.style.cssText='border:0;width:100vw;height:100vh';
     pip.document.body.style.margin='0';pip.document.body.appendChild(f);return;
    }
   }catch(e){}
   window.open(location.href,'sales-float','popup,width=430,height=760');
  };
  /* login gate: real data only after Supabase login (existing sbLogin flow in Settings) */
  let authed=false;try{const a=JSON.parse(localStorage.getItem('dh-sb-auth')||'null');authed=!!(a&&a.access_token)}catch(e){}
  if(!authed&&!new URLSearchParams(location.search).has('mini')){
   const ov=document.createElement('div');ov.id='laplogin';ov.style.display='grid';
   ov.innerHTML='<div class="box"><div style="font-size:28px;font-weight:950">✓ SALES</div><p style="color:#a1a1aa">Đăng nhập để đồng bộ dữ liệu thật với điện thoại.</p><input id="lapem" type="email" placeholder="Email" autocomplete="username"><input id="lappw" type="password" placeholder="Mật khẩu" autocomplete="current-password"><div id="lapmsg" style="color:#fb923c;min-height:20px"></div><button id="lapgo">Đăng nhập</button></div>';
   document.body.appendChild(ov);
   document.getElementById('lapgo').onclick=async()=>{
    const em=document.getElementById('lapem').value.trim(),pw=document.getElementById('lappw').value;
    if(!em||!pw)return document.getElementById('lapmsg').textContent='Nhập email và mật khẩu.';
    document.getElementById('lapmsg').textContent='Đang đăng nhập…';
    try{
     const SB='https://gkchzzyaigmdwcawsbsu.supabase.co',KEY='sb_publishable_UgsMeZkau7OHk2T-SdzgqQ_KQA_URPL';
     const r=await fetch(SB+'/auth/v1/token?grant_type=password',{method:'POST',headers:{apikey:KEY,'Content-Type':'application/json'},body:JSON.stringify({email:em,password:pw})});
     const j=await r.json();if(!r.ok||!j.access_token)throw new Error('Sai email hoặc mật khẩu.');
     localStorage.setItem('dh-sb-auth',JSON.stringify({access_token:j.access_token,refresh_token:j.refresh_token,expires_at:j.expires_at||Math.floor(Date.now()/1000)+(j.expires_in||3600),user:j.user?{id:j.user.id,email:j.user.email}:null}));try{localStorage.setItem('dh-sb-email',em);localStorage.setItem('dh-lap-first-sync','1')}catch(e){}
     location.reload();
    }catch(e){document.getElementById('lapmsg').textContent=e.message}
   };
  }
 });
 document.addEventListener('keydown',e=>{
  const tag=(e.target.tagName||'').toLowerCase(),typing=tag==='input'||tag==='textarea'||tag==='select';
  if(e.ctrlKey&&e.key.toLowerCase()==='k'){e.preventDefault();const i=document.querySelector('input[type=search],input[placeholder*="Tìm"]');if(i)i.focus()}
  else if(e.ctrlKey&&e.key.toLowerCase()==='n'){e.preventDefault();const b=document.querySelector('nav button[data-t="o"]');if(b)b.click()}
  else if(e.ctrlKey&&e.key==='Enter'){const b=document.querySelector('[data-sv="1"]');if(b)b.click()}
  else if(e.altKey&&['1','2','3','4','5'].includes(e.key)){e.preventDefault();const bs=document.querySelectorAll('nav#nv button[data-t]');const b=bs[+e.key-1];if(b)b.click()}
  else if(e.key==='/'&&!typing){e.preventDefault();const i=document.querySelector('input[placeholder*="sản phẩm" i],input[placeholder*="Tìm"]');if(i)i.focus()}
 });
})();
</script>
'''
s=s.replace('</head>',shim+'</head>',1)

# Laptop fresh-login fix: empty local must pull cloud, never push empty over cloud.
s=s.replace("async function sbSync(manual,first,quiet){",
"async function sbSync(manual,first,quiet){try{if(localStorage.getItem('dh-lap-first-sync')==='1'){first=1;localStorage.removeItem('dh-lap-first-sync')}}catch(e){}")
s=s.replace("  const cloudAt=Date.parse(row.updated_at)||0;",
"  const cloudAt=Date.parse(row.updated_at)||0;\n  if(!sbHasData(S)&&sbHasData(row.data)){sbMeta.dirty=0;sbPull(row);sbSetStatus('Đã kéo dữ liệu cloud về lúc '+sbTime());toast('Đã kéo dữ liệu từ điện thoại');return}\n  if(!sbHasData(S)&&!sbHasData(row.data)){sbMeta.cloudAt=cloudAt;sbMeta.uid=sbAuth.user.id;sbMeta.dirty=0;sbMeta.lastAt=Date.now();sbSaveMeta();sbSetStatus('Cloud chưa có dữ liệu. Mở điện thoại bấm Đồng bộ ngay trước.');if(manual)toast('Cloud chưa có dữ liệu');return}")

# If app_state is empty/missing but local is empty, restore latest app_history with data.
s=s.replace("sbMeta.cloudAt=cloudAt;sbMeta.uid=sbAuth.user.id;sbMeta.dirty=0;sbMeta.lastAt=Date.now();sbSaveMeta();sbSetStatus('Cloud chưa có dữ liệu.",
"try{const hs=await sbFetch('/rest/v1/app_history?user_id=eq.'+encodeURIComponent(sbAuth.user.id)+'&select=day,data,created_at&order=day.desc&limit=30');const h=(hs||[]).find(x=>sbHasData(x.data));if(h){sbMeta.dirty=0;sbPull({data:h.data,updated_at:h.created_at||row.updated_at});await sbPush();sbSetStatus('Đã khôi phục dữ liệu cloud ngày '+h.day.split('-').reverse().join('/'));toast('Đã khôi phục dữ liệu từ cloud');return}}catch(e){}sbMeta.cloudAt=cloudAt;sbMeta.uid=sbAuth.user.id;sbMeta.dirty=0;sbMeta.lastAt=Date.now();sbSaveMeta();sbSetStatus('Cloud chưa có dữ liệu.")
s=s.replace("if(!mrows||!mrows[0]){await sbPush();",
"if(!mrows||!mrows[0]){if(!sbHasData(S)){try{const hs=await sbFetch('/rest/v1/app_history?user_id=eq.'+encodeURIComponent(sbAuth.user.id)+'&select=day,data,created_at&order=day.desc&limit=30');const h=(hs||[]).find(x=>sbHasData(x.data));if(h){sbMeta.dirty=0;sbPull({data:h.data,updated_at:h.created_at});await sbPush();sbSetStatus('Đã khôi phục dữ liệu cloud ngày '+h.day.split('-').reverse().join('/'));toast('Đã khôi phục dữ liệu từ cloud');return}}catch(e){}sbSetStatus('Cloud chưa có dữ liệu. Mở điện thoại bấm Đồng bộ ngay trước.');if(manual)toast('Cloud chưa có dữ liệu');return}await sbPush();")

# Already-logged-in empty laptop: never early-return, never push empty.
s=s.replace("async function sbSync(manual,first,quiet){try{if(localStorage.getItem('dh-lap-first-sync')==='1')",
"async function sbSync(manual,first,quiet){if(!sbHasData(S))first=1;try{if(localStorage.getItem('dh-lap-first-sync')==='1')")
s=s.replace("async function sbPush(){const now=",
"async function sbPush(){if(!sbHasData(S))throw new Error('laptop đang trống, không đẩy đè cloud');const now=")
assert 'const CKQ3_2026=[];' in s and 'const CK_LOCK_SEED=[];' in s
for d in ['ctv','cktm','fonts','js','css']:
    src=SRC.parent/d
    if src.exists():shutil.copytree(src,OUT/d,dirs_exist_ok=True)
(OUT/'index.html').write_text(s,encoding='utf-8')
print('index',len(s))
