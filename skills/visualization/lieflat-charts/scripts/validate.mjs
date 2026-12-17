import fs from 'node:fs';
import path from 'node:path';
import vm from 'node:vm';
import { fileURLToPath } from 'node:url';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const failures=[],warnings=[],htmlFiles=[];
const required=[
  'README.md','LICENSE','SKILL.md','catalog.md','mono-tokens.js','agents/openai.yaml',
  'templates/lupi-gallery.html','templates/basics-gallery.html','templates/glance-gallery.html',
  'templates/big-circular.html','templates/big-force.html','templates/big-threads.html',
  'templates/ops-gallery.html','templates/ops-native.js','templates/index.html',
  'docs/ALL_TEMPLATES_GUIDE.md','docs/EDITORIAL_SKILL.md','docs/OPS_SKILL.md',
  'docs/OPS_CATALOG.md','docs/OPS_DESIGN_GUIDE.md','examples/manifest.json',
  'docs/assets/preview-ops-01.png','docs/assets/preview-ops-02.png','docs/assets/preview-ops-03.png'
];
const rel=f=>path.relative(root,f).replaceAll(path.sep,'/');
for(const f of required) if(!fs.existsSync(path.join(root,f))) failures.push(`缺少发布文件：${f}`);
function walk(d){for(const e of fs.readdirSync(d,{withFileTypes:true})){if(e.name==='.git'||e.name==='node_modules')continue;const p=path.join(d,e.name);if(e.isDirectory())walk(p);else if(e.name.endsWith('.html'))htmlFiles.push(p)}}
walk(root);

// All inline scripts parse and IDs are unique.
for(const file of htmlFiles){
  const src=fs.readFileSync(file,'utf8'); let m,i=0;
  const scripts=/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/gi;
  while((m=scripts.exec(src))){i++;if(!m[1].trim())continue;try{new vm.Script(m[1],{filename:`${rel(file)}#${i}`})}catch(e){failures.push(e.message)}}
  const ids=new Set(); const re=/\sid=(["'])([^"']+)\1/g;
  while((m=re.exec(src))){if(ids.has(m[2]))failures.push(`${rel(file)} 重复 id=${m[2]}`);ids.add(m[2])}
}

// Native Ops must not use chart libraries or external scripts.
const opsNative=fs.readFileSync(path.join(root,'templates/ops-native.js'),'utf8');
const opsGallery=fs.readFileSync(path.join(root,'templates/ops-gallery.html'),'utf8');
for(const [label,src] of [['ops-native.js',opsNative],['ops-gallery.html',opsGallery]]){
  if(/echarts\s*\.|echarts@|echarts\.min\.js/i.test(src)) failures.push(`${label} 不得加载或调用 ECharts`);
  if(/chart\.umd|chart\.js@|new\s+Chart\s*\(/i.test(src)) failures.push(`${label} 不得加载或调用 Chart.js`);
  if(/<canvas\b/i.test(src)) failures.push(`${label} 新增图表必须使用 SVG/HTML，不使用 Canvas`);
  if(/<script[^>]+src=[\"']https?:|fetch\s*\(\s*[\"']https?:|import\s+.*https?:/i.test(src)) failures.push(`${label} 不得依赖远程资源`);
  if(/Math\.random\s*\(/.test(src)) failures.push(`${label} 不得使用 Math.random()`);
}
try{new vm.Script(opsNative,{filename:'templates/ops-native.js'})}catch(e){failures.push(e.message)}
const ctx={window:{},console};ctx.window.window=ctx.window;vm.createContext(ctx);
try{
  vm.runInContext(opsNative,ctx,{filename:'templates/ops-native.js'});
  const api=ctx.window.LieflatOpsNative, examples=api?.examples;
  if(!Array.isArray(examples)||examples.length!==28) failures.push(`Ops 示例应为 28，实际 ${examples?.length??'invalid'}`);
  else{
    const expected=Array.from({length:28},(_,i)=>`O${i+1}`),ids=examples.map(x=>x.id),types=new Set(['overview','line','range','bars','hbars','stack','hist','heat','state','scatter','radar','graph','treemap','sunburst','small','gauge','table']);
    for(const id of expected)if(!ids.includes(id))failures.push(`缺少 ${id}`);
    for(const ex of examples){if(!ex.title||!ex.scene||!ex.advice||!ex.cfg)failures.push(`${ex.id} 缺少标题、场景、建议或数据配置`);if(!types.has(ex.type))failures.push(`${ex.id} 使用未知 renderer ${ex.type}`)}
    class FakeNode{constructor(tag){this.tagName=tag;this.children=[];this.attrs={};this.dataset={};this.className='';this.textContent='';this.innerHTML=''}setAttribute(k,v){this.attrs[k]=String(v)}appendChild(n){this.children.push(n);return n}}
    ctx.document={createElementNS:(_ns,t)=>new FakeNode(t),createElement:t=>new FakeNode(t)};
    for(const ex of examples){const host=new FakeNode('div');try{api.renderExample(ex,host)}catch(e){failures.push(`${ex.id} 原生 renderer 执行失败：${e.message}`);continue}if(!host.children.length&&!host.innerHTML)failures.push(`${ex.id} renderer 没有产生 SVG/HTML`)}
  }
}catch(e){failures.push(`Ops Native 执行失败：${e.message}`)}

// Unified 76-template manifest.
try{
  const manifest=JSON.parse(fs.readFileSync(path.join(root,'examples/manifest.json'),'utf8'));
  if(!Array.isArray(manifest)||manifest.length!==76) failures.push(`统一 manifest 应为 76，实际 ${manifest?.length??'invalid'}`);
  else{
    const ids=new Set(manifest.map(x=>x.id));
    for(const [p,c] of [['G',18],['L',15],['F',12],['B',3],['O',28]])for(let i=1;i<=c;i++)if(!ids.has(`${p}${i}`))failures.push(`manifest 缺少 ${p}${i}`);
    for(const x of manifest.filter(x=>x.id.startsWith('O')))if(x.engine!=='Native SVG / HTML')failures.push(`${x.id} engine 应为 Native SVG / HTML`);
  }
}catch(e){failures.push(`manifest 解析失败：${e.message}`)}

// Preview dimensions and visual consistency contract.
function pngSize(file){const b=fs.readFileSync(file);if(b.toString('ascii',1,4)!=='PNG')throw new Error('not png');return [b.readUInt32BE(16),b.readUInt32BE(20)]}
for(let i=1;i<=3;i++){
  const f=path.join(root,`docs/assets/preview-ops-0${i}.png`);
  try{const [w,h]=pngSize(f);if(w!==1600||h!==920)failures.push(`preview-ops-0${i}.png 应为 1600×920，实际 ${w}×${h}`)}catch(e){failures.push(`preview-ops-0${i}.png 无效：${e.message}`)}
}

// No stale references to removed files.
for(const f of ['SKILL.md','README.md','catalog.md','docs/OPS_SKILL.md','docs/OPS_CATALOG.md','docs/OPS_DESIGN_GUIDE.md','examples/README.md']){
  const src=fs.readFileSync(path.join(root,f),'utf8');
  if(/ops-options\.js|ops-tokens\.js/.test(src))failures.push(`${f} 仍引用已移除的 ECharts Ops 文件`);
}

// Original systems are intentionally preserved and may still use their original libraries.
const originalPages=['templates/lupi-gallery.html','templates/basics-gallery.html','templates/glance-gallery.html','templates/big-circular.html','templates/big-force.html','templates/big-threads.html'];
for(const f of originalPages)if(!fs.existsSync(path.join(root,f)))failures.push(`原模板缺失：${f}`);

if(failures.length){console.error(`检查失败（${failures.length} 项）：`);failures.forEach(x=>console.error(`- ${x}`));process.exit(1)}
console.log(`检查通过：76 张模板，28 个 Ops Native 示例，${htmlFiles.length} 个 HTML。`);
console.log('Ops O1–O28：纯 SVG/HTML，无 ECharts、Chart.js、Canvas 或远程依赖。');
console.log('Preview：preview-ops-01.png 至 03.png 均为 1600×920。');
