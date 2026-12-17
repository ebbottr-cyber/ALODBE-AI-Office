import React,{useEffect,useState} from 'react';
import {createRoot} from 'react-dom/client';
import './style.css';
import Chat from './Chat.jsx';
import Office from './Office.jsx';
import Management from './Management.jsx';
const titles={director:'Genel müdür',personal:'Kişisel asistan',researcher:'Araştırma',business:'İş geliştirme',analyst:'Analiz',creative:'Kreatif',developer:'Yazılım',operations:'Operasyon'};
function App(){
 const [data,setData]=useState(null),[error,setError]=useState('');
 useEffect(()=>{const controller=new AbortController();let active=true;
 async function load(){try{const results=await Promise.all(['/health','/agents','/models'].map(async path=>{const r=await fetch(path,{signal:controller.signal});if(!r.ok)throw Error(path);return r.json()}));if(active){setData(results);setError('')}}catch(e){if(active)setError('Backend bağlantısı kurulamadı.')}}load();const timer=setInterval(load,15000);return()=>{active=false;controller.abort();clearInterval(timer)}},[]);
 const [health,agents,models]=data||[null,[],null];
 return <main><header><h1>ALODBE AI OFFICE</h1><p>Kişisel yapay zekâ çalışma alanı</p></header>{error&&<p role="alert">{error} Gösterilen son veriler güncel olmayabilir.</p>}<section className="metrics"><article><small>Backend</small><h2>{error?'Bağlantı yok':health?.ok?'Çevrimiçi':'Kontrol ediliyor'}</h2></article><article><small>Boş sistem belleği</small><h2>{health?(health.resources.host_available_bytes/1073741824).toFixed(1)+' GB':'—'}</h2></article><article><small>Ollama</small><h2>{models?.available?'Erişilebilir':models?'Erişilemiyor':'—'}</h2></article></section><h2>Uzman ekip</h2><section className="agents">{agents.map(a=><article key={a.id}><h3>{titles[a.id]||a.id}</h3><small>{a.enabled?'Tanımlı':'Devre dışı'} · çalışma durumu doğrulanmadı</small></article>)}</section><Office/><Chat/><Management/></main>
}
createRoot(document.getElementById('root')).render(<App/>);