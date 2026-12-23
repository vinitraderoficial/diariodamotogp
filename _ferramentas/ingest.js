const fs=require('fs');const F=require('path').join(__dirname,'..','loja','produtos.js');const src=fs.readFileSync(F,'utf8');
eval(src+';globalThis.P=PRODUTOS');
const fix={8:["821219-MLA99416682440_112025","918659-MLA85887486697_062025","655347-MLA85579149666_062025","726008-MLA85887525699_062025","851603-MLA85887294375_062025","845038-MLA85579256636_062025","943172-MLA85887313463_062025"],
9:["727565-MLB83528352986_042025","948269-MLB83462922698_042025","650080-MLB83705026331_042025","919515-MLB83412601024_042025","722281-MLB83412630610_042025","808246-MLB83412689836_042025","655039-MLB83704899833_042025"],
10:["643344-MLA118976217089_102026","705138-MLA118975609615_102026","823059-MLA117378818962_102026","730450-MLA117378790714_102026","801299-MLA118975929781_102026"]};
const U=x=>`https://http2.mlstatic.com/D_NQ_NP_2X_${x}-F.webp`;
let list=P.map(p=>{const o={...p};delete o.id;return o});
for(const [i,ids] of Object.entries(fix)) list[i].fotos=ids.map(U);
const items=fs.readFileSync(require('path').join(__dirname,'items.jsonl'),'utf8').trim().split('\n').filter(Boolean).map(JSON.parse);
const have=new Set(list.map(p=>p.link));
const novos=[];
for(const it of items){const o=it.o;if(!o.link||have.has(o.link))continue;
 const e={n:it.n,p:o.p,cat:it.cat,sub:it.sub,marca:it.marca,loja:'ml',ic:it.ic,link:o.link,real:1,vendedor_nota:(o.r?String(o.r).replace('.',',')+' ':'')+(o.v?'('+o.v.replace('Novo  |  ','').replace(/^\+/,'mais de ')+')':''),atualizado:(process.env.DATA||'2026-12-10'),fotos:o.ids.map(U),specs:o.specs};
 if(o.de&&+o.de>o.p)e.de=+o.de; for(const k of['genero','tag','flash'])if(it[k])e[k]=it[k];
 const intro={celulares:'Celular novo, vendido no Mercado Livre com garantia.',tenis:'Calçado original, vendido no Mercado Livre.',moto:'Produto para moto e piloto, vendido no Mercado Livre.',ferramentas:'Ferramenta vendida no Mercado Livre.',eletronicos:'Produto eletrônico novo, vendido no Mercado Livre.',eletrodomesticos:'Eletrodoméstico novo, vendido no Mercado Livre.',casa:'Produto para casa, vendido no Mercado Livre.'}[it.cat]||'Produto vendido no Mercado Livre.';
 e.desc=intro+'\n\n'+((o.k&&o.k.length?o.k:o.specs.map(s=>s[0]+': '+s[1])).map(x=>'• '+x.replace(/\.$/,'')).join('\n'))+'\n\nConfira tamanho, cor e prazo de entrega direto no anúncio.';
 novos.push(e);have.add(o.link)}
// tira exemplos da mesma subcategoria
const subsNovos=new Set(novos.map(e=>e.cat+'/'+e.sub));
list=list.filter(p=>p.real||!subsNovos.has(p.cat+'/'+p.sub));
const reais=list.filter(p=>p.real),ex=list.filter(p=>!p.real);
const out=[...reais,...novos,...ex].map(o=>' '+JSON.stringify(o)+',');
const a=src.indexOf('const PRODUTOS=[\n')+'const PRODUTOS=[\n'.length,b=src.indexOf('].map((x,i)=>');
fs.writeFileSync(F,src.slice(0,a)+out.join('\n')+'\n'+src.slice(b));
console.log('novos',novos.length,'total',out.length,'exemplos',ex.length);
