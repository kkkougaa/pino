import fs from 'fs';
const dir=process.argv[2];
function read(f){ const b=fs.readFileSync(f); let o=12, fmt, data; while(o<b.length){ const id=b.toString('ascii',o,o+4), sz=b.readUInt32LE(o+4); if(id==='fmt ') fmt={ch:b.readUInt16LE(o+10),sr:b.readUInt32LE(o+12),bits:b.readUInt16LE(o+22),tag:b.readUInt16LE(o+8)}; if(id==='data') data=b.subarray(o+8,o+8+sz); o+=8+sz+(sz&1); }
  const n=data.length/(fmt.bits/8)/fmt.ch, x=new Float32Array(n);
  for(let i=0;i<n;i++){ let s=0; for(let c=0;c<fmt.ch;c++){ const p=(i*fmt.ch+c)*(fmt.bits/8); s+= fmt.bits===16? data.readInt16LE(p)/32768 : fmt.bits===32&&fmt.tag===3? data.readFloatLE(p): data.readInt32LE(p)/2147483648; } x[i]=s/fmt.ch; }
  return {fmt,x}; }
for(const f of fs.readdirSync(dir).filter(f=>f.endsWith('.wav')).sort()){ const {fmt,x}=read(dir+'/'+f); let pk=0,ss=0; for(const v of x){pk=Math.max(pk,Math.abs(v)); ss+=v*v;} const rms=Math.sqrt(ss/x.length);
  // env in 20ms windows
  const w=Math.round(fmt.sr*0.02), env=[]; for(let i=0;i<x.length;i+=w){ let m=0; for(let j=i;j<Math.min(x.length,i+w);j++) m=Math.max(m,Math.abs(x[j])); env.push(m); }
  const on=env.findIndex(v=>v>pk*0.1)*20;
  console.log(f.padEnd(16), (x.length/fmt.sr).toFixed(2)+'s', fmt.sr, fmt.ch+'ch', fmt.bits+'b', 'pk', (20*Math.log10(pk)).toFixed(1), 'rms', (20*Math.log10(rms)).toFixed(1), 'on', on+'ms', process.argv[3]&&f.startsWith(process.argv[3])? '\n'+env.map(v=>Math.round(v/pk*9)).join(''):'');
}
