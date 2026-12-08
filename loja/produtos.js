/* Dados e utilidades compartilhados pela loja (index.html e produto.html) */
/* ====== PRODUTOS DA LOJA DO DIÁRIO ======
   n: nome   p: preço   de: preço antigo (opcional)
   loja: ml = Mercado Livre, sh = Shopee, ns = Netshoes
   cat: moto, celulares, eletronicos, tenis, casa, pet, beleza, games, ferramentas
   fotos: lista de endereços das fotos (opcional; sem foto aparece um ícone)
   desc: descrição   specs: lista de [característica, valor]
   link: SEU link de afiliado
   Os produtos abaixo são EXEMPLOS e serão trocados pelos reais. */
const LINK='https://meli.la/1oVrQN5';
const PRODUTOS=[
 {n:'Capacete KYT TT-Course Fuselage Yellow + Kit Viseira Extra',p:849,sub:'capacetes',marca:'KYT',loja:'ml',cat:'moto',ic:'capacete',flash:1,tag:'Indicado no canal',
  link:'https://meli.la/1abEJnv',real:1,
  fotos:["https://http2.mlstatic.com/D_NQ_NP_2X_970872-MLB104784763667_012026-F.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_757434-MLB104241286622_012026-F.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_858595-MLB104784583283_012026-F.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_861269-MLB104786787185_012026-F.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_992741-MLB104785865203_012026-F.webp", "https://http2.mlstatic.com/D_NQ_NP_2X_659662-MLB104784762071_012026-F.webp"],
  specs:[["Marca", "KYT"], ["Linha", "TT-Course"], ["Tipo de capacete", "Integral"], ["Estilo", "Esportivo"], ["Material externo", "ABS"], ["Material interno", "EPS"], ["Acabamento", "Brilhante"], ["Cor", "Amarelo (Fuselage)"], ["Inclui", "Viseira extra dourada"], ["Avaliação na loja", "4,9 de 5 (mais de 100 vendidos)"]],
  desc:"Acompanha o capacete:\n• Viseira original cristal com encaixe para Pinlock\n• Viseira extra dourada\n• Saqueto\n• Manuais e adesivos KYT\n• Caixa KYT\n\nO TT-Course é o modelo de entrada da KYT no turismo esportivo. Capacete integral em resina termoplástica com tecnologia ADT-Advanced, de alta resistência a impactos, e desenho testado em túnel de vento. Tem sistema de viseira com travamento mecânico e forro lavável.\n\nCaracterísticas:\n• Casco aerodinâmico em resina termoplástica ADT\n• Testado em túnel de vento (tecnologia WTT)\n• Várias entradas e saídas de ar\n• Forro lavável, de material antialérgico\n• Cinta jugular com engate rápido micrométrico\n• Forro preparado para intercomunicador embutido (modelos 2021 em diante)\n• Viseira com amplo campo de visão, preparada para Pinlock e antirriscos"},
 {n:'Capacete fechado esportivo com viseira fumê',p:449.9,de:599.9,sub:'capacetes',loja:'ml',cat:'moto',ic:'capacete',flash:1,tag:'Mais vendido'},
 {n:'Jaqueta motociclista impermeável com proteções',p:389.9,de:529.9,sub:'vestuario',genero:'masculino',loja:'ml',cat:'moto',ic:'jaqueta'},
 {n:'Luva de couro para moto com proteção nos dedos',p:89.9,de:139.9,sub:'protecao',loja:'sh',cat:'moto',ic:'luva',flash:1},
 {n:'Kit disco de freio dianteiro + pastilhas',p:219.9,de:289.9,sub:'pecas',loja:'ml',cat:'moto',ic:'disco',tag:'Mais vendido'},
 {n:'Kit relação corrente, coroa e pinhão',p:159.9,de:209.9,sub:'pecas',loja:'ml',cat:'moto',ic:'engrenagem'},
 {n:'Bota motociclista cano médio antiderrapante',p:329.9,de:449.9,sub:'protecao',loja:'ns',cat:'moto',ic:'bota'},
 {n:'Intercomunicador bluetooth para capacete',p:169.9,de:249.9,sub:'acessorios',loja:'sh',cat:'moto',ic:'fone',flash:1},
 {n:'Smartphone 256 GB tela AMOLED 6,7"',p:1899,de:2499,sub:'samsung',marca:'Samsung',loja:'ml',cat:'celulares',ic:'celular',flash:1},
 {n:'Smartphone 128 GB câmera tripla',p:1099,de:1399,sub:'motorola',marca:'Motorola',loja:'ml',cat:'celulares',ic:'celular'},
 {n:'Suporte de celular para guidão com carregador USB',p:59.9,de:99.9,sub:'acessorios',loja:'sh',cat:'celulares',ic:'suporte'},
 {n:'Fone bluetooth com cancelamento de ruído',p:199.9,de:299.9,sub:'audio',loja:'ml',cat:'eletronicos',ic:'fone'},
 {n:'Smart TV 50" 4K',p:2199,de:2799,sub:'tvs',loja:'ml',cat:'eletronicos',ic:'tv'},
 {n:'Câmera de ação 4K à prova d\'água',p:499.9,de:699.9,sub:'cameras',loja:'sh',cat:'eletronicos',ic:'camera',flash:1},
 {n:'Tênis de corrida masculino amortecido',p:199.99,de:349.99,sub:'corrida',genero:'masculino',loja:'ns',cat:'tenis',ic:'tenis',tag:'Mais vendido'},
 {n:'Tênis casual feminino branco',p:149.9,de:229.9,sub:'casual',genero:'feminino',loja:'ns',cat:'tenis',ic:'tenis'},
 {n:'Air fryer 4 litros antiaderente',p:299.9,de:449.9,sub:'cozinha',loja:'ml',cat:'casa',ic:'panela',flash:1},
 {n:'Jogo de panelas 5 peças',p:189.9,de:279.9,sub:'cozinha',loja:'sh',cat:'casa',ic:'panela'},
 {n:'Cama para cachorro lavável tamanho M',p:79.9,de:119.9,sub:'caes',loja:'sh',cat:'pet',ic:'pet'},
 {n:'Ração premium cães adultos 15 kg',p:189.9,de:229.9,sub:'caes',loja:'ml',cat:'pet',ic:'pet'},
 {n:'Escova secadora de cabelo',p:76.99,de:189,sub:'cabelo',loja:'ml',cat:'beleza',ic:'secador'},
 {n:'Controle sem fio para console',p:279.9,de:369.9,sub:'acessorios-games',loja:'ml',cat:'games',ic:'controle'},
 {n:'Jogo de chaves combinadas 12 peças',p:99.9,de:149.9,sub:'manuais',loja:'ml',cat:'ferramentas',ic:'chave'},
 {n:'Calibrador de pneus digital portátil',p:129.9,de:189.9,sub:'automotivas',loja:'sh',cat:'ferramentas',ic:'pneu'},
 {n:'Capa de chuva motociclista conjunto',p:119.9,de:159.9,sub:'vestuario',loja:'ml',cat:'moto',ic:'jaqueta'}
].map((x,i)=>({id:i,...x,link:x.link||LINK}));




/* Árvore de categorias da loja (menu "Categorias" e filtros).
   'topo:1' aparece na barra de cima; as demais ficam só no menu. */
const CATEGORIAS=[
 {id:'moto',nome:'Moto e piloto',curto:'Moto',topo:1,ic:'capacete',subs:[['capacetes','Capacetes'],['vestuario','Vestuário'],['protecao','Equipamentos de proteção'],['pecas','Peças'],['acessorios','Acessórios para moto']]},
 {id:'ferramentas',nome:'Ferramentas',topo:1,ic:'chave',subs:[['manuais','Ferramentas manuais'],['eletricas','Ferramentas elétricas'],['automotivas','Automotivas e oficina'],['organizacao','Caixas e organização']]},
 {id:'celulares',nome:'Celulares',topo:1,ic:'celular',subs:[['apple','iPhone'],['samsung','Samsung'],['motorola','Motorola'],['xiaomi','Xiaomi'],['acessorios','Acessórios para celular']]},
 {id:'eletronicos',nome:'Eletrônicos',topo:1,ic:'tv',subs:[['tvs','TVs'],['notebooks','Notebooks'],['computadores','Computadores'],['audio','Fones e áudio'],['cameras','Câmeras'],['smartwatch','Smartwatches']]},
 {id:'tenis',nome:'Calçados',curto:'Calçados',topo:1,ic:'tenis',genero:1,subs:[['corrida','Tênis de corrida'],['casual','Tênis casual'],['sapatenis','Sapatênis'],['sapatos','Sapatos'],['botas','Coturnos e botas']]},
 {id:'games',nome:'Games',topo:1,ic:'controle',subs:[['consoles','Consoles'],['jogos','Jogos'],['acessorios-games','Controles e acessórios']]},
 {id:'casa',nome:'Casa e cozinha',curto:'Casa',topo:1,ic:'panela',subs:[['cozinha','Cozinha'],['moveis','Móveis'],['decoracao','Decoração'],['limpeza','Limpeza']]},
 {id:'eletrodomesticos',nome:'Eletrodomésticos',ic:'tv',subs:[['geladeiras','Geladeiras'],['lavadoras','Máquinas de lavar'],['ar','Ar e ventilação'],['pequenos','Pequenos eletros']]},
 {id:'esportes',nome:'Esportes e fitness',ic:'tenis',subs:[['academia','Academia'],['ciclismo','Ciclismo'],['suplementos','Suplementos']]},
 {id:'beleza',nome:'Beleza e cuidado pessoal',ic:'secador',subs:[['cabelo','Cabelo'],['barbear','Barbear'],['perfumes','Perfumes']]},
 {id:'pet',nome:'Pet shop',ic:'pet',subs:[['caes','Cães'],['gatos','Gatos'],['acessorios-pet','Acessórios']]},
];
const LOJA={ml:['Mercado Livre','s-ml'],sh:['Shopee','s-sh'],ns:['Netshoes','s-ns']};
const R='#e30b2c',B='#1f5bff',D='#2a2e3a';
const IC={
 capacete:`<path d="M10 40a22 22 0 0 1 44 0v8H18a8 8 0 0 1-8-8z" fill="${R}"/><path d="M30 30h22v10H34a4 4 0 0 1-4-4z" fill="${D}"/><path d="M14 44h40" stroke="#fff" stroke-width="3"/>`,
 jaqueta:`<path d="M22 10h20l12 10v34H44V30v24H20V30v24H10V20z" fill="${D}"/><path d="M32 10v44" stroke="${R}" stroke-width="4"/><path d="M10 26h10M44 26h10" stroke="${R}" stroke-width="4"/>`,
 luva:`<path d="M18 56V30l-4-12a3 3 0 0 1 6-2l4 10V10a3 3 0 0 1 6 0v14-16a3 3 0 0 1 6 0v16-12a3 3 0 0 1 6 0v14-8a3 3 0 0 1 6 0v18c0 10-6 22-18 22z" fill="${D}"/><path d="M22 42h22" stroke="${R}" stroke-width="4"/>`,
 disco:`<circle cx="32" cy="32" r="24" fill="#9aa1ae"/><circle cx="32" cy="32" r="9" fill="${D}"/><g fill="${D}"><circle cx="32" cy="14" r="3"/><circle cx="50" cy="32" r="3"/><circle cx="32" cy="50" r="3"/><circle cx="14" cy="32" r="3"/></g><path d="M44 8a26 26 0 0 1 12 14l-8 3a18 18 0 0 0-8-9z" fill="${R}"/>`,
 engrenagem:`<circle cx="32" cy="32" r="18" fill="none" stroke="${D}" stroke-width="10" stroke-dasharray="7 5"/><circle cx="32" cy="32" r="10" fill="${R}"/>`,
 bota:`<path d="M20 6h18v30l16 8v12H14V12z" fill="${D}"/><path d="M14 50h40" stroke="${R}" stroke-width="5"/><path d="M22 18h14" stroke="#fff" stroke-width="3"/>`,
 fone:`<path d="M12 38v-6a20 20 0 0 1 40 0v6" fill="none" stroke="${D}" stroke-width="6"/><rect x="8" y="36" width="12" height="18" rx="5" fill="${R}"/><rect x="44" y="36" width="12" height="18" rx="5" fill="${R}"/>`,
 celular:`<rect x="18" y="4" width="28" height="56" rx="6" fill="${D}"/><rect x="21" y="10" width="22" height="40" rx="2" fill="${B}"/><circle cx="32" cy="55" r="2" fill="#fff"/>`,
 suporte:`<rect x="22" y="6" width="20" height="36" rx="4" fill="${B}"/><path d="M18 14v24h28V14" fill="none" stroke="${D}" stroke-width="4"/><path d="M32 42v10M14 56h36" stroke="${R}" stroke-width="5"/>`,
 tv:`<rect x="4" y="10" width="56" height="34" rx="3" fill="${D}"/><rect x="8" y="14" width="48" height="26" fill="${B}"/><path d="M24 52h16M32 44v8" stroke="${D}" stroke-width="4"/>`,
 camera:`<rect x="10" y="18" width="44" height="32" rx="6" fill="${D}"/><circle cx="34" cy="34" r="10" fill="${B}"/><circle cx="34" cy="34" r="4" fill="#fff"/><rect x="14" y="22" width="8" height="5" fill="${R}"/>`,
 tenis:`<path d="M6 44c0-8 4-16 10-20l8 6 10-10c6 10 14 14 24 16v10H6z" fill="${D}"/><path d="M6 46h52v6H6z" fill="#fff" stroke="${D}" stroke-width="2"/><path d="M26 34l20 4" stroke="${R}" stroke-width="4"/>`,
 panela:`<rect x="10" y="24" width="44" height="28" rx="6" fill="${D}"/><path d="M6 26h52" stroke="${R}" stroke-width="5"/><rect x="26" y="14" width="12" height="6" rx="3" fill="${D}"/>`,
 pet:`<g fill="${D}"><ellipse cx="32" cy="42" rx="12" ry="10"/><circle cx="16" cy="28" r="5"/><circle cx="25" cy="18" r="5"/><circle cx="39" cy="18" r="5"/><circle cx="48" cy="28" r="5"/></g><path d="M26 44h12" stroke="${R}" stroke-width="3"/>`,
 secador:`<rect x="26" y="4" width="12" height="40" rx="6" fill="${R}"/><path d="M24 10h16M24 18h16M24 26h16M24 34h16" stroke="${D}" stroke-width="3"/><rect x="28" y="42" width="8" height="18" rx="3" fill="${D}"/>`,
 controle:`<path d="M14 22h36a10 10 0 0 1 10 12l-2 12a6 6 0 0 1-10 3l-6-7H22l-6 7a6 6 0 0 1-10-3L4 34a10 10 0 0 1 10-12z" fill="${D}"/><path d="M16 32h8M20 28v8" stroke="#fff" stroke-width="3"/><circle cx="44" cy="30" r="3" fill="${R}"/><circle cx="50" cy="36" r="3" fill="${B}"/>`,
 chave:`<path d="M10 54l26-26" stroke="${D}" stroke-width="8" stroke-linecap="round"/><circle cx="44" cy="20" r="12" fill="${R}"/><path d="M44 8l-6 10 6 4 6-10z" fill="var(--card)"/>`,
 pneu:`<circle cx="32" cy="32" r="24" fill="${D}"/><circle cx="32" cy="32" r="12" fill="#9aa1ae"/><path d="M32 32l8-8" stroke="${R}" stroke-width="4" stroke-linecap="round"/>`
};
const svg=k=>`<svg viewBox="0 0 64 64" aria-hidden="true">${IC[k]||IC.capacete}</svg>`;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const brl=v=>v.toLocaleString('pt-BR',{style:'currency',currency:'BRL'});

const fotoOuIcone=(p,i=0)=>p.fotos&&p.fotos[i]?`<img src="${esc(p.fotos[i])}" alt="${esc(p.n)}" loading="lazy">`:svg(p.ic);
