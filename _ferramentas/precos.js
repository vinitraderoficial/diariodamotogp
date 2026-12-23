// Atualiza preços: node _ferramentas/precos.js upd.json DATA
// upd.json = {"indice":{"p":123,"de":150,"link":"...","fotos":[ids],"nota":"4,8 (+1000)"}}
const fs=require('fs'),path=require('path');const F=path.join(__dirname,'..','loja','produtos.js');const src=fs.readFileSync(F,'utf8');
eval(src+';globalThis.P=PRODUTOS');
const [file,data]=process.argv.slice(2);const u=JSON.parse(fs.readFileSync(file));
const U=x=>`https://http2.mlstatic.com/D_NQ_NP_2X_${x}-F.webp`;
const list=P.map(p=>{const o={...p};delete o.id;return o});const log=[];
for(const [k,x] of Object.entries(u)){if(x.p==null)continue;const o=list[+k];const old=o.p;
 o.p=+x.p; if(x.de&&+x.de>o.p*1.03)o.de=+x.de;else delete o.de;
 if(x.link){o.link=x.link;} if(x.fotos&&x.fotos.length)o.fotos=x.fotos.map(U); if(x.nota)o.vendedor_nota=x.nota; if(x.n)o.n=x.n;
 o.atualizado=data; log.push([+k,o.n.slice(0,50),old,o.p,x.link?'troca':'']);}
const rm=(x=>x?JSON.parse(fs.readFileSync(x)).remove:[])(process.argv[4]);const fin=list.filter((o,i)=>!rm.includes(i));const out=fin.map(o=>' '+JSON.stringify(o)+',');
const a=src.indexOf('const PRODUTOS=[\n')+'const PRODUTOS=[\n'.length,b=src.indexOf('].map((x,i)=>');
fs.writeFileSync(F,src.slice(0,a)+out.join('\n')+'\n'+src.slice(b));
fs.writeFileSync(file.replace(/\.json$/,'')+'.log.json',JSON.stringify(log));
console.log('atualizados',log.length,'mudaram',log.filter(l=>Math.abs(l[2]-l[3])>0.01).length);
