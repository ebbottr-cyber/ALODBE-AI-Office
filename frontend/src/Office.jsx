import React,{useEffect,useState} from 'react';
import './office.css';
const names=['director','personal','researcher','business','analyst','creative','developer','operations'];
export default function Office({token}){
 const [data,setData]=useState(null),[selected,setSelected]=useState('director'),[low,setLow]=useState(true);
 useEffect(()=>{if(!token){setData(null);return}let active=true,busy=false;async function poll(){if(busy)return;busy=true;try{const r=await fetch('/api/office/activity',{headers:{Authorization:'Bearer '+token},cache:'no-store'});if(!r.ok)throw Error();const d=await r.json();if(active)setData(d)}catch{if(active)setData(null)}finally{busy=false}}poll();const timer=setInterval(poll,5000);return()=>{active=false;clearInterval(timer)}},[token]);
 return <section className="office-view"><h2>ALODBE AI Office</h2><label><input type="checkbox" checked={low} onChange={e=>setLow(e.target.checked)}/> Düşük grafik modu</label><div className={'office-floor '+(low?'low':'')}>{names.map((name,i)=>{const a=data?.find(x=>x.id===name);return <button key={name} className={'office-desk '+(a?.running?'working':'')+(selected===name?' selected':'')} onClick={()=>setSelected(name)}><span className="office-monitor"/><span className="office-person"/><strong>{name}</strong><small>{!a?'Durum bilinmiyor':a.running?'Kayıtlı aktif görev':'Aktif görev yok'}</small></button>})}<div className="office-meeting">Toplantı alanı</div></div><p>Seçilen uzman: {selected}. Sohbet bölümünden uzmanı seçerek görev verebilirsin.</p></section>
}
