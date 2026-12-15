import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';
const [exe, profile, outDir, page, mode] = process.argv.slice(2);
mkdirSync(outDir, { recursive: true });
const p = spawn(exe, ['--headless=new', '--remote-debugging-port=9377', `--user-data-dir=${profile}`, '--no-first-run', '--hide-scrollbars', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws;
try {
  let t;
  for (let i = 0; i < 40 && !t; i++) { await sleep(250); try { t = (await (await fetch('http://127.0.0.1:9377/json')).json()).find(x => x.type === 'page'); } catch {} }
  ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.onopen = r);
  let id = 0; const wait = new Map();
  ws.onmessage = e => { const m = JSON.parse(e.data); if (wait.has(m.id)) { wait.get(m.id)(m); wait.delete(m.id); } };
  const cmd = (method, params = {}) => new Promise(r => { wait.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
  const ev = async s => { const r = await cmd('Runtime.evaluate', { expression: `(async()=>{${s}})()`, awaitPromise: true, returnByValue: true }); if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails.exception?.description)); return r.result.result.value; };
  const view = (w, h, d) => cmd('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: d, mobile: w < 600 });
  const shot = async n => { const r = await cmd('Page.captureScreenshot', { format: 'jpeg', quality: 80 }); writeFileSync(`${outDir}/${n}.jpg`, Buffer.from(r.result.data, 'base64')); };
  await cmd('Page.enable');
  const go = async () => { await cmd('Page.navigate', { url: page }); await sleep(2500); await ev(`await Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode().catch(()=>0)}))`); };
  const M = `const meas=async ms=>{const ts=[];let l=performance.now();const t0=l;while(performance.now()-t0<ms){await new Promise(r=>requestAnimationFrame(r));const n=performance.now();ts.push(n-l);l=n;}ts.sort((a,b)=>a-b);return {fps:Math.round(1000*ts.length/ms),med:+ts[ts.length>>1].toFixed(1),p95:+ts[Math.floor(ts.length*.95)].toFixed(1)};};const s=document.querySelector('.splat');const an=()=>s.getAnimations({subtree:true});`;

  const W = 390, D = 2.5; await view(W, 900, D); await go();
  await ev(`document.querySelectorAll('[data-reveal]').forEach(e=>{e.style.transition='none';e.classList.add('is-visible')});document.querySelectorAll('.arm').forEach(e=>e.style.transition='none');await document.fonts.ready;
    for(const x of document.getAnimations()){x.pause();const tm=x.effect.getComputedTiming(),n=x.animationName,d=tm.duration,dl=tm.delay;let f=.25;if(n==='peek')f=.5;else if(/rise|tbub/.test(n))f=((-dl/d)%1+.45)%1;else if(n==='puff')f=.3;else if(n==='dash')f=0;x.currentTime=dl+f*d;}
    return 1`);
  await ev(`const st=document.createElement('style');st.textContent='.bub,.bed .tb{display:none!important}.reveal-line{visibility:hidden}';document.head.append(st);return 1`);
  const cap = async (name, sel, clear) => {
    if (clear) { await cmd('Emulation.setDefaultBackgroundColorOverride', { color: { r: 0, g: 0, b: 0, a: 0 } }); await ev(`const st=document.createElement('style');st.id='clr';st.textContent='html,body,.sheet,section,header{background:transparent!important}';document.head.append(st);return 1`); }
    const r = await ev(`const r=document.querySelector(${JSON.stringify(sel)}).getBoundingClientRect();return {x:Math.max(0,r.left),y:r.top+scrollY,width:Math.min(${W},r.right)-Math.max(0,r.left),height:r.height}`);
    await sleep(250);
    const s = await cmd('Page.captureScreenshot', { format: 'png', clip: { ...r, scale: 1 }, captureBeyondViewport: true });
    writeFileSync(`${outDir}/${name}.png`, Buffer.from(s.result.data, 'base64')); console.log(name, JSON.stringify(r));
    if (clear) { await ev(`document.getElementById('clr').remove();return 1`); await cmd('Emulation.setDefaultBackgroundColorOverride', {}); }
  };
  await cap('squid', '.squid', 1); await cap('dock', '.dock', 1); await cap('bed', '.bed', 0); await cap('fight', '.fight', 1);
  await cap('stall', '.act .scene svg', 0); await cap('relation', '.tri', 1); await cap('end', '.end svg', 1);
  // 墨漬：從衣襟鈕扣上方到墨的下緣
  await view(W, 900, 2);
  const box = await ev(`const s=document.querySelector('.splat'),p=document.querySelector('.placket').getBoundingClientRect(),q=s.getBoundingClientRect();window.__s=s.getAnimations({subtree:true});return {x:0,y:p.top+scrollY-4,width:${W},height:q.bottom-p.top+14}`);
  console.log('ink', JSON.stringify(box));
  const times = []; for (let x = 0; x < 900; x += 60) times.push([x, 60]); for (let x = 900; x < 1800; x += 75) times.push([x, 75]); for (let x = 1800; x < 3600; x += 120) times.push([x, 120]); for (let x = 3600; x < 6000; x += 200) times.push([x, 200]);
  for (let i = 0; i < times.length; i++) { await ev(`window.__s.forEach(a=>{a.currentTime=${times[i][0]}});await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)));return 1`);
    const s = await cmd('Page.captureScreenshot', { format: 'png', clip: { ...box, scale: 1 }, captureBeyondViewport: true }); writeFileSync(`${outDir}/ink_${String(i).padStart(3, '0')}_${times[i][1]}.png`, Buffer.from(s.result.data, 'base64')); }
  console.log('frames', times.length);
  await cmd('Browser.close');
} finally { try { ws?.close(); } catch {} p.kill(); }
