import React,{useState} from 'react';
export default function Management(){
 const [token,T]=useState(''),[tab,S]=useState('projects'),[name,N]=useState(''),[body,B]=useState(''),[kind,K]=useState('xlsx'),[result,R]=useState(null),[busy,U]=useState(false),[error,E]=useState('');
 async function request(path,method='GET',payload){const r=await fetch(path,{method,headers:{Authorization:'Bearer '+token,'Content-Type':'application/json'},...(payload?{body:JSON.stringify(payload)}:{})});if(!r.ok)throw Error('HTTP '+r.status);return r.json()}
 async function run(fn){U(true);E('');try{R(await fn())}catch(e){E(e.message)}finally{U(false)}}
 const tabs={projects:'Projeler',memory:'Hafıza',files:'Dosyalar',history:'Görev geçmişi',research:'Araştırma'};
 return <section><h2>Yönetim merkezi</h2><label>Oturum anahtarı<input type="password" value={token} onChange={e=>T(e.target.value)}/></label><nav className="management-nav">{Object.entries(tabs).map(([id,label])=><button key={id} disabled={busy} onClick={()=>{S(id);R(null);E('')}}>{label}</button>)}</nav><h3>{tabs[tab]}</h3>
 {tab!=='history'&&<><label>{tab==='memory'?'Not anahtarı':'Başlık'}<input value={name} onChange={e=>N(e.target.value)}/></label><label>İçerik<textarea value={body} onChange={e=>B(e.target.value)}/></label></>}
 {tab==='projects'&&<><button disabled={busy} onClick={()=>run(()=>request('/api/projects'))}>Listele</button><button disabled={busy} onClick={()=>run(()=>request('/api/projects','POST',{name,goal:body}))}>Proje oluştur</button></>}
 {tab==='memory'&&<><button disabled={busy} onClick={()=>run(()=>request('/api/chat/memory'))}>Notları listele</button><button disabled={busy} onClick={()=>run(()=>request('/api/chat/memory','PUT',{key:name,value:body}))}>Kaydet</button></>}
 {tab==='history'&&<button disabled={busy} onClick={()=>run(()=>request('/api/chat/history'))}>Geçmişi getir</button>}
 {tab==='research'&&<button disabled={busy} onClick={()=>run(()=>request('/api/chat','POST',{agent:'researcher',prompt:body,web:true}))}>Araştır</button>}
 {tab==='files'&&<><select value={kind} onChange={e=>K(e.target.value)}>{['xlsx','docx','pdf','pptx'].map(k=><option key={k}>{k}</option>)}</select><button disabled={busy} onClick={()=>run(()=>request('/api/tools/artifacts','POST',{kind,title:name,lines:body.split('\n')}))}>Dosya oluştur</button>{result?.filename&&<button disabled={busy} onClick={()=>run(async()=>{const r=await fetch('/api/tools/artifacts/'+encodeURIComponent(result.filename),{headers:{Authorization:'Bearer '+token}});if(!r.ok)throw Error('İndirme başarısız');const url=URL.createObjectURL(await r.blob());const a=document.createElement('a');a.href=url;a.download=result.filename;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);return result})}>İndir</button>}</>}
 {busy&&<p>İşlem sürüyor…</p>}{error&&<p role="alert">{error}</p>}{result&&<pre style={{whiteSpace:'pre-wrap',overflowWrap:'anywhere'}}>{JSON.stringify(result,null,2)}</pre>}</section>
}
