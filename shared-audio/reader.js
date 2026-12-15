/* Sanskrit synchronized reading, v0.1. No external dependencies. */
(function(global){
'use strict';
const norm=s=>String(s).normalize('NFC').replace(/[\s।॥0-9०-९\-\u200b\u200c\u200d]/g,'');
function resolve(manifest, targets, duration=Infinity){
 if(!manifest||!Array.isArray(manifest.segments)||!manifest.segments.length)throw Error('No alignment segments.');
 const byId=new Map(),byText=new Map();
 for(const t of targets){if(byId.has(t.id))throw Error('Duplicate target ID: '+t.id);byId.set(t.id,t);const k=norm(t.text);if(!byText.has(k))byText.set(k,[]);byText.get(k).push(t);}
 let last=0;const used=new Set();return manifest.segments.map((s,i)=>{
  if(typeof s.text!=='string'||!norm(s.text)||!Number.isFinite(s.start)||!Number.isFinite(s.end)||s.start<0||s.end<=s.start||s.start<last||s.end>duration+.05)throw Error('Invalid or overlapping time at segment '+(i+1));
  let t=byId.get(s.id);if(!t||norm(t.text)!==norm(s.text)){const m=byText.get(norm(s.text))||[];if(m.length!==1)throw Error('Cannot uniquely match Sanskrit at segment '+(i+1)+': '+s.text);t=m[0];}
  if(used.has(t.id))throw Error('Repeated target: '+t.id);used.add(t.id);last=s.end;return {...s,target:t};
 });
}
function at(rows,t){let a=0,b=rows.length-1;while(a<=b){let m=(a+b)>>1,s=rows[m];if(t<s.start)b=m-1;else if(t>=s.end)a=m+1;else return m;}return -1;}
function mount(root,options={}){
 const q=s=>root.querySelector(s), audio=q('audio'), status=q('[data-audio-status]'), targetRoot=options.targetRoot||root, nodes=[...targetRoot.querySelectorAll('[data-audio-id]')], targets=nodes.map(el=>({id:el.dataset.audioId,text:el.textContent.trim(),el}));
 let rows=[], active=-1, objectURL=null, loop=null, frame=0, draft=null, sourceToken=0, audioFile=null;
 function message(s){status.textContent=s;}
 function clear(){if(active>=0)rows[active]?.target.el.classList.remove('audio-active');active=-1;rows=[];loop=null;targets.forEach(t=>{t.el.classList.remove('audio-ready');t.el.removeAttribute('data-audio-bound');});}
 function highlight(){if(!rows.length)return;let t=audio.currentTime;if(loop&&t>=loop.end){audio.currentTime=loop.start;t=loop.start;}const i=at(rows,t);if(i===active)return;if(active>=0)rows[active].target.el.classList.remove('audio-active');active=i;if(i>=0){const el=rows[i].target.el;if(options.onActivate)options.onActivate(el);el.classList.add('audio-active');if(q('[data-audio-scroll]')?.checked)el.scrollIntoView({block:'nearest',behavior:'auto'});}}
 function tick(){highlight();if(!audio.paused&&!audio.ended)frame=requestAnimationFrame(tick);}
 function sync(){if(!draft||!Number.isFinite(audio.duration))return;try{rows=resolve(draft,targets,audio.duration);rows.forEach(r=>{r.target.el.classList.add('audio-ready');r.target.el.dataset.audioBound='true';});message(rows.length+' अंशाः · '+(draft.status||'unverified'));highlight();}catch(e){clear();message(e.message);}}
 async function verifyAndSync(){const token=++sourceToken;clear();if(!draft||!audioFile||!Number.isFinite(audio.duration))return;if(draft.audioSha256){if(!global.crypto?.subtle){message('Audio checksum unavailable in this browser. Use a secure origin or localhost.');return;}try{const digest=await global.crypto.subtle.digest('SHA-256',await audioFile.arrayBuffer());if(token!==sourceToken)return;const actual=Array.from(new Uint8Array(digest),b=>b.toString(16).padStart(2,'0')).join('');if(actual.toLowerCase()!==draft.audioSha256.toLowerCase()){message('Audio checksum mismatch.');return;}}catch(e){if(token===sourceToken)message('Could not verify audio: '+e.message);return;}}if(token===sourceToken)sync();}
 q('[data-audio-file]')?.addEventListener('change',e=>{const f=e.target.files[0];if(!f)return;sourceToken++;audio.pause();clear();if(objectURL)URL.revokeObjectURL(objectURL);audioFile=f;objectURL=URL.createObjectURL(f);audio.src=objectURL;message('ध्वनिः आनीतः · कालाङ्कसञ्चिका अपेक्षिता');});
 q('[data-audio-json]')?.addEventListener('change',async e=>{const f=e.target.files[0];if(!f)return;const token=++sourceToken;audio.pause();clear();draft=null;try{const data=JSON.parse(await f.text());if(token!==sourceToken)return;draft=data;verifyAndSync();}catch(err){if(token===sourceToken)message('Invalid JSON: '+err.message);}});
 audio.addEventListener('loadedmetadata',()=>audioFile?verifyAndSync():sync());audio.addEventListener('error',()=>{clear();message('Audio could not be loaded.');});audio.addEventListener('timeupdate',highlight);audio.addEventListener('seeked',highlight);audio.addEventListener('play',()=>{cancelAnimationFrame(frame);tick();});audio.addEventListener('pause',()=>{cancelAnimationFrame(frame);highlight();});audio.addEventListener('ended',()=>{cancelAnimationFrame(frame);highlight();});
 q('[data-audio-speed]')?.addEventListener('change',e=>{audio.playbackRate=Number(e.target.value);});
 q('[data-audio-repeat]')?.addEventListener('click',()=>{if(active<0){message('Select a timed passage first.');return;}loop=rows[active];audio.currentTime=loop.start;audio.play().catch(e=>message(e.message));});
 q('[data-audio-stop-repeat]')?.addEventListener('click',()=>{loop=null;});
 targetRoot.addEventListener('click',e=>{const el=e.target.closest('[data-audio-id]');if(!el||!targetRoot.contains(el))return;const r=rows.find(r=>r.target.el===el);if(r){loop=null;audio.currentTime=r.start;highlight();audio.play().catch(e=>message(e.message));}});
 targetRoot.addEventListener('keydown',e=>{if((e.key==='Enter'||e.key===' ')&&e.target.matches('[data-audio-bound]')){e.preventDefault();e.target.click();}});
 function loadTrustedLocal(manifest,url){clear();draft=manifest;audioFile=null;audio.src=url;message('स्थानीयप्रयोगः · अपरीक्षितकालाङ्काः');}
 return {loadTrustedLocal,resolve:()=>rows.slice()};
}
const api={resolve,at,norm,mount};if(typeof module!=='undefined'&&module.exports)module.exports=api;else global.SanskritAudio=api;
})(typeof window==='undefined'?globalThis:window);
