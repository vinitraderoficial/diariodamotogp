#!/usr/bin/env python3
"""Gera as páginas do portal Diário da MotoGP.

Para publicar uma notícia nova: acrescente um item em NOTICIAS (a mais nova primeiro)
e rode `python3 build.py`. As páginas .html são reescritas na pasta do site.
"""
import html, json, pathlib, datetime

ROOT = pathlib.Path(__file__).parent
# Portal de notícias desligado por enquanto: só a loja e a política de privacidade ficam no ar.
# Para religar, troque para True e rode `python3 build.py`.
PORTAL_ATIVO = False
SITE = "https://diariodamotogp.com.br"
YT = "https://www.youtube.com/@diariodamotogp"
MESES = ["janeiro","fevereiro","março","abril","maio","junho","julho","agosto","setembro","outubro","novembro","dezembro"]

def data_br(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} de {MESES[d.month-1]} de {d.year}"

# ---------- dados ----------
CLASSIFICACAO_2026 = [  # pos, piloto, nac, equipe, moto, pontos
 (1,"Marc Márquez","ESP","Ducati Lenovo Team","Ducati",459),
 (2,"Marco Bezzecchi","ITA","Aprilia Racing","Aprilia",419),
 (3,"Jorge Martín","ESP","Aprilia Racing","Aprilia",416),
 (4,"Pedro Acosta","ESP","Red Bull KTM Factory Racing","KTM",334),
 (5,"Ai Ogura","JPN","Trackhouse MotoGP Team","Aprilia",325),
 (6,"Fabio Di Giannantonio","ITA","Pertamina Enduro VR46","Ducati",310),
 (7,"Raúl Fernández","ESP","Trackhouse MotoGP Team","Aprilia",308),
 (8,"Álex Márquez","ESP","BK8 Gresini Racing","Ducati",208),
 (9,"Francesco Bagnaia","ITA","Ducati Lenovo Team","Ducati",173),
 (10,"Enea Bastianini","ITA","Red Bull KTM Tech3","KTM",167),
 (11,"Fermín Aldeguer","ESP","BK8 Gresini Racing","Ducati",148),
 (12,"Brad Binder","RSA","Red Bull KTM Factory Racing","KTM",129),
 (13,"Luca Marini","ITA","Honda HRC Castrol","Honda",125),
 (14,"Fabio Quartararo","FRA","Monster Energy Yamaha","Yamaha",87),
 (15,"Diogo Moreira","BRA","LCR Honda","Honda",82),
 (16,"Franco Morbidelli","ITA","Pertamina Enduro VR46","Ducati",71),
 (17,"Johann Zarco","FRA","LCR Honda","Honda",66),
 (18,"Joan Mir","ESP","Honda HRC Castrol","Honda",39),
 (19,"Jack Miller","AUS","Prima Pramac Yamaha","Yamaha",34),
 (20,"Álex Rins","ESP","Monster Energy Yamaha","Yamaha",31),
 (21,"Iker Lecuona","ESP","Ducati Lenovo Team","Ducati",25),
 (22,"Toprak Razgatlıoğlu","TUR","Prima Pramac Yamaha","Yamaha",18),
 (23,"Maverick Viñales","ESP","Red Bull KTM Tech3","KTM",17),
 (24,"Pol Espargaró","ESP","Red Bull KTM Tech3","KTM",11),
 (25,"Augusto Fernández","ESP","Yamaha Factory Racing","Yamaha",6),
 (26,"Somkiat Chantra","THA","Honda HRC Castrol","Honda",3),
 (27,"Takaaki Nakagami","JPN","Honda HRC","Honda",3),
 (28,"Jake Dixon","GBR","Honda HRC Castrol","Honda",2),
]

CALENDARIO_2027 = [  # etapa, data da corrida, GP, circuito, situação
 (1,"2027-03-07","Tailândia","Chang International Circuit, Buriram",""),
 (2,"2027-03-14","Catar","Lusail International Circuit",""),
 (3,"2027-04-04","Brasil","Autódromo Internacional Ayrton Senna, Goiânia",""),
 (4,"2027-04-11","Argentina","Autódromo Oscar y Juan Gálvez, Buenos Aires","Depende de homologação"),
 (5,"2027-04-25","Estados Unidos","Circuit of the Americas, Austin","Depende de contrato"),
 (6,"2027-05-09","Espanha","Circuito de Jerez – Ángel Nieto",""),
 (7,"2027-05-16","França","Le Mans",""),
 (8,"2027-05-30","Itália","Mugello",""),
 (9,"2027-06-13","Catalunha","Circuit de Barcelona-Catalunya",""),
 (10,"2027-06-27","Holanda","TT Circuit Assen",""),
 (11,"2027-07-11","Alemanha","Sachsenring",""),
 (12,"2027-07-18","República Tcheca","Autódromo de Brno",""),
 (13,"2027-08-15","Grã-Bretanha","Silverstone",""),
 (14,"2027-08-29","Áustria","Red Bull Ring",""),
 (15,"2027-09-12","San Marino","Misano World Circuit Marco Simoncelli",""),
 (16,"2027-09-19","Aragão","MotorLand Aragón",""),
 (17,"2027-10-03","Portugal","Autódromo Internacional do Algarve, Portimão",""),
 (18,"2027-10-17","Japão","Mobility Resort Motegi",""),
 (19,"2027-10-24","Malásia","Sepang International Circuit",""),
 (20,"2027-10-31","Indonésia","Pertamina Mandalika International Circuit",""),
 (21,"2027-11-14","Austrália","Adelaide Street Circuit","Depende de homologação"),
 (22,"2027-11-28","Valência","Circuit Ricardo Tormo",""),
]

NOTICIAS = [
 {
  "slug":"quartararo-lidera-teste-valencia-estreia-honda",
  "data":"2026-12-01","tag":"Teste de Valência","num":"20",
  "titulo":"Quartararo estreia na Honda já no topo do teste de Valência",
  "resumo":"O francês marcou 1min29s271 no primeiro contato com a moto 850cc. Márquez foi o 5º e Diogo Moreira terminou entre os dez primeiros.",
  "fatos":["Melhor volta de Quartararo: 1min29s271","Aldeguer ficou a 0s125, em 2º","Marc Márquez fechou em 5º","Primeira pista das motos 850cc com pneus Pirelli"],
  "texto":[
   ("", "Dois dias depois do fim da temporada 2026, o paddock voltou ao Circuito Ricardo Tormo, em Valência, para o primeiro teste da nova era da MotoGP. E quem saiu de lá com o melhor tempo foi justamente o piloto que mais mudou de vida: Fabio Quartararo, na primeira vez a bordo da Honda."),
   ("", "Depois de oito anos de Yamaha, o campeão de 2021 começou o dia longe dos ponteiros. Na sessão da manhã ele era apenas o 16º, mas baixou quase dois segundos à tarde e cravou 1min29s271, tempo que ninguém conseguiu bater até a bandeirada."),
   ("Ducati pressionou até o fim", "A Ducati passou a maior parte do dia na frente, e Fermín Aldeguer chegou a retomar a liderança na última hora, mas terminou em segundo, 0s125 atrás. Pedro Acosta, já pela Ducati, completou o trio da frente. Marc Márquez, campeão e de saída da categoria, foi o quinto mais rápido, e Johann Zarco ficou em sexto, a três milésimos dele."),
   ("O que muda em 2027", "O teste foi a estreia pública das motos de 850cc e dos pneus Pirelli, que substituem as 1000cc e a Michelin a partir da próxima temporada. Para comparação, a melhor marca do dia ficou cerca de 1,4 segundo acima do recorde da pista com as motos antigas."),
   ("E o Brasil?", "Diogo Moreira, que terminou o ano de estreia em 15º no campeonato, também fechou o teste entre os dez primeiros, com a Honda da LCR. A Honda colocou três motos no top 10: Quartararo, Zarco e Moreira. É cedo para conclusões, mas é o tipo de começo que a marca japonesa não via há anos."),
  ],
 },
 {
  "slug":"marquez-campeao-2026-virada-102-pontos",
  "data":"2026-11-29","tag":"Campeonato 2026","num":"93",
  "titulo":"Márquez tira 102 pontos de desvantagem e se despede campeão",
  "resumo":"O espanhol fechou 2026 com 459 pontos, 40 à frente de Bezzecchi. A Aprilia ficou com os títulos de construtores e de equipes.",
  "fatos":["Márquez: 459 pontos","Bezzecchi vice com 419, três à frente de Martín","Aprilia campeã de construtores","Diogo Moreira 15º no ano de estreia, com 82 pontos"],
  "texto":[
   ("", "A temporada 2026 terminou em Valência com uma história que parecia impossível no meio do ano. Marc Márquez chegou a ficar 102 pontos atrás na tabela e, mesmo assim, fechou o campeonato como campeão, com 40 pontos de folga. Foi o último ano dele na MotoGP e também o último das motos 1000cc."),
   ("Briga até a última corrida pelo vice", "A disputa pelo segundo lugar só se resolveu no domingo. Marco Bezzecchi venceu a Sprint de sábado, passou o companheiro de Aprilia, Jorge Martín, e segurou a posição no GP: terminou com 419 pontos, apenas três a mais que o espanhol. A corrida final ficou com Raúl Fernández, da Trackhouse."),
   ("Aprilia leva o resto", "Se o título de pilotos foi da Ducati, a Aprilia saiu de 2026 com o de construtores, garantido em Valência, e o de equipes, que já tinha sido confirmado uma semana antes em Portimão. Pedro Acosta, em sua última temporada pela KTM, segurou o quarto lugar contra Ai Ogura."),
   ("Brasileiro na tabela", "Na primeira temporada completa na MotoGP, Diogo Moreira terminou em 15º, com 82 pontos, à frente de nomes experientes como Franco Morbidelli, Johann Zarco e Joan Mir."),
  ],
 },
 {
  "slug":"calendario-motogp-2027-goiania-adelaide",
  "data":"2026-12-04","tag":"Calendário 2027","num":"27",
  "titulo":"Calendário 2027: 22 corridas, Goiânia em abril e estreia em Adelaide",
  "resumo":"A temporada das motos 850cc começa em 7 de março na Tailândia. O GP do Brasil, em Goiânia, é a terceira etapa, no dia 4 de abril.",
  "fatos":["Abertura: Tailândia, 7 de março","GP do Brasil: Goiânia, 4 de abril","Lançamento da temporada no Rio, 21 de fevereiro","Final: Valência, 28 de novembro"],
  "texto":[
   ("", "A MotoGP mantém 22 etapas em 2027, primeiro ano das motos de 850cc e dos pneus Pirelli. A temporada abre em Buriram, na Tailândia, no dia 7 de março, e fecha mais uma vez em Valência, em 28 de novembro."),
   ("Brasil logo no começo", "Para o torcedor brasileiro, a data a marcar é 4 de abril: o GP do Brasil volta a Goiânia como terceira etapa do ano. Antes disso, o lançamento oficial da temporada acontece em 21 de fevereiro, na praia de Botafogo, no Rio de Janeiro."),
   ("Duas casas novas", "Uma semana depois de Goiânia, a categoria vai para Buenos Aires, que recebe a Argentina no lugar de Termas de Río Hondo. Em novembro, Adelaide estreia como penúltima etapa, em um circuito de rua. As duas provas ainda dependem de homologação da pista, e a dos Estados Unidos depende de contrato."),
   ("Quem saiu", "A Hungria deixou o calendário. Portimão passou a vir antes da sequência de corridas fora da Europa, e a Malásia agora fica entre Japão e Indonésia. O calendário completo, com todas as datas, está na nossa página de calendário."),
  ],
 },
]

LOJA_DESTAQUES = ["Capacetes", "Jaquetas", "Peças", "Celulares"]

# ---------- peças de layout ----------
def cover(num, tag, big=False):
    """Capa ilustrada: asfalto, zebra e o número do piloto (ou do ano)."""
    t = html.escape(tag)
    return f'''<div class="cover" aria-hidden="true"><svg viewBox="0 0 640 360" preserveAspectRatio="xMidYMid slice">
<defs><pattern id="z{num}" width="40" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#e30b2c"/><rect x="20" width="20" height="20" fill="#fff"/></pattern>
<linearGradient id="g{num}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f5bff" stop-opacity=".35"/><stop offset=".6" stop-color="#0d0e12" stop-opacity="0"/></linearGradient></defs>
<rect width="640" height="360" fill="#0d0e12"/><rect width="640" height="360" fill="url(#g{num})"/>
<path d="M-20 300 L660 170 L660 220 L-20 350Z" fill="#1c1f27"/>
<path d="M-20 300 L660 170" stroke="url(#z{num})" stroke-width="16"/>
<text x="610" y="250" text-anchor="end" font-family="Saira Condensed,Arial Narrow,sans-serif" font-weight="800" font-style="italic" font-size="230" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="5">{num}</text>
<text x="606" y="246" text-anchor="end" font-family="Saira Condensed,Arial Narrow,sans-serif" font-weight="800" font-style="italic" font-size="230" fill="#e30b2c" fill-opacity=".85">{num}</text>
<rect x="28" y="30" width="{len(tag)*12+34}" height="34" rx="6" fill="#fff"/>
<text x="43" y="53" font-family="Saira,Arial,sans-serif" font-weight="700" font-size="17" fill="#0d0e12">{t}</text>
</svg></div>'''

NAV = [("index.html","Notícias"),("calendario.html","Calendário"),("classificacao.html","Classificação"),("sobre.html","Sobre")]

def layout(path, title, desc, body, active="", jsonld=None):
    depth = path.count("/")
    up = "../" * depth
    nav = "".join(f'<a href="{up}{h}"{" aria-current=page" if h==active else ""}>{n}</a>' for h,n in NAV) if PORTAL_ATIVO else ""
    prox = CALENDARIO_2027[0]
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    secoes = (f'''<div><b>Seções</b><a href="{up}index.html">Notícias</a><a href="{up}calendario.html">Calendário 2027</a><a href="{up}classificacao.html">Classificação</a><a href="{up}loja/">Loja</a></div>
<div><b>Institucional</b><a href="{up}sobre.html">Sobre</a><a href="{up}contato.html">Contato</a><a href="{up}privacidade.html">Política de privacidade</a></div>
''' if PORTAL_ATIVO else f'<div><b>Loja do Diário</b><a href="{up}loja/">Ver a loja</a><a href="{up}privacidade.html">Política de privacidade</a></div>')
    canon = SITE + "/" + ("" if path=="index.html" else path)
    return f'''<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}"><link rel="icon" href="{up}assets/favicon.png">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:image" content="{SITE}/assets/logo.jpg"><meta property="og:locale" content="pt_BR">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@700;800&family=Saira:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/site.css">{ld}
</head><body>
<header class="top"><div class="wrap">
<a class="brand" href="{up}{'index.html' if PORTAL_ATIVO else 'loja/'}"><img src="{up}assets/logo-sm.jpg" alt=""><b>Diário da MotoGP</b></a>
<nav class="nav" aria-label="Seções">{nav}</nav>
<a class="shop" href="{up}loja/">Loja</a>
</div></header>
{'<div class="ticker"><div class="wrap">' if PORTAL_ATIVO else '<!--'}<span class="tag">Próxima etapa</span><span><b>{gp_nome(prox[2])}</b> · {data_br(prox[1])}</span><span>Campeão 2026: <b>Marc Márquez</b></span><span>Diogo Moreira: <b>15º</b> em 2026</span>{'</div></div>' if PORTAL_ATIVO else '-->'}
<main class="wrap">{body}</main>
<footer><div class="wrap cols">
<div><b>Diário da MotoGP</b>Notícias da MotoGP em português, de forma simples e direta. Também no YouTube: <a href="{YT}" style="display:inline;color:#fff">@diariodamotogp</a>.</div>
{secoes}</div></footer>
</body></html>
'''

ARTIGO = {"Brasil":"do","Catar":"do","Japão":"do","Estados Unidos":"dos","San Marino":"de","Aragão":"de","Portugal":"de","Valência":"de"}
def gp_nome(gp):
    return f"GP {ARTIGO.get(gp,'da')} {gp}"

def write(path, content):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")

# ---------- páginas ----------
def mini_tabela(n=10):
    rows = "".join(f"<tr><td>{p}</td><td>{html.escape(nm)}</td><td>{pts}</td></tr>" for p,nm,_,_,_,pts in CLASSIFICACAO_2026[:n])
    return f'<table class="mini">{rows}</table>'

def lateral(up=""):
    prox = CALENDARIO_2027[0]
    return f'''<aside>
<div class="box next"><div class="meta" style="color:#c9ceda">Próxima corrida · Etapa 1 de 22</div><div class="gp">{gp_nome(prox[2])}</div><div style="color:#c9ceda;font-size:15px">{prox[3]} · {data_br(prox[1])}</div>
<div class="clock" id="clock" data-alvo="{prox[1]}T00:00:00"><div><span>--</span><small>dias</small></div><div><span>--</span><small>horas</small></div><div><span>--</span><small>min</small></div></div></div>
<div class="box"><h2>Classificação final 2026</h2>{mini_tabela()}<a class="more" href="{up}classificacao.html">Tabela completa</a></div>
<div class="box"><a class="promo" href="{up}loja/"><img src="{up}assets/logo-sm.jpg" alt=""><span><b>Loja do Diário</b><span class="meta">Capacete, jaqueta, peça e muito mais, com o preço do Mercado Livre.</span></span></a></div>
<div class="ad"><!-- espaço AdSense lateral --></div>
</aside>
<script>{{const c=document.getElementById('clock');if(c){{const alvo=new Date(c.dataset.alvo);const s=c.querySelectorAll('span');const t=()=>{{let d=Math.max(0,alvo-new Date());const D=Math.floor(d/864e5),H=Math.floor(d%864e5/36e5),M=Math.floor(d%36e5/6e4);s[0].textContent=D;s[1].textContent=H;s[2].textContent=M}};t();setInterval(t,30000)}}}}</script>'''

def home():
    a = NOTICIAS[0]
    lead = f'''<a class="lead" href="noticias/{a["slug"]}.html">{cover(a["num"],a["tag"])}<div class="txt"><span class="kicker">{a["tag"]}</span><h2>{html.escape(a["titulo"])}</h2><p>{html.escape(a["resumo"])}</p><div class="meta">{data_br(a["data"])}</div></div></a>'''
    items = "".join(f'''<a class="item" href="noticias/{n["slug"]}.html">{cover(n["num"],n["tag"])}<div class="txt"><span class="kicker">{n["tag"]}</span><h3>{html.escape(n["titulo"])}</h3><p>{html.escape(n["resumo"])}</p><div class="meta" style="margin-top:8px">{data_br(n["data"])}</div></div></a>''' for n in NOTICIAS[1:])
    body = f'''<h1 class="cond" style="position:absolute;left:-9999px">Diário da MotoGP: notícias da MotoGP em português</h1>
<div class="grid"><div>{lead}<div class="ad"><!-- espaço AdSense topo --></div><div class="list">{items}</div></div>{lateral()}</div>'''
    write("index.html", layout("index.html","Diário da MotoGP – Notícias da MotoGP em português","Notícias, calendário e classificação da MotoGP em português, de forma simples e direta.",body,"index.html",
        {"@context":"https://schema.org","@type":"WebSite","name":"Diário da MotoGP","url":SITE}))

def artigo(n):
    paras = ""
    for i,(h,t) in enumerate(n["texto"]):
        if h: paras += f"<h2>{html.escape(h)}</h2>"
        paras += f"<p>{html.escape(t)}</p>"
        if i == 1: paras += '<div class="ad"><!-- espaço AdSense no meio do texto --></div>'
    fatos = "".join(f"<li>{html.escape(f)}</li>" for f in n["fatos"])
    outras = "".join(f'<li><a href="{o["slug"]}.html">{html.escape(o["titulo"])}</a></li>' for o in NOTICIAS if o is not n)
    body = f'''<div class="grid"><div class="page"><span class="kicker">{n["tag"]}</span><h1>{html.escape(n["titulo"])}</h1><p class="sub">{html.escape(n["resumo"])}</p>
<div class="meta">Por Diário da MotoGP · {data_br(n["data"])}</div>{cover(n["num"],n["tag"])}
<article><div class="facts"><b>Em resumo</b><ul>{fatos}</ul></div>{paras}
<p class="meta">Assista também às análises no canal <a href="{YT}">Diário da MotoGP no YouTube</a>.</p>
<h2>Leia também</h2><ul>{outras}</ul></article></div>{lateral("../")}</div>'''
    ld = {"@context":"https://schema.org","@type":"NewsArticle","headline":n["titulo"],"datePublished":n["data"],"author":{"@type":"Organization","name":"Diário da MotoGP"},"publisher":{"@type":"Organization","name":"Diário da MotoGP","logo":{"@type":"ImageObject","url":SITE+"/assets/logo.jpg"}}}
    write(f'noticias/{n["slug"]}.html', layout(f'noticias/{n["slug"]}.html', n["titulo"]+" | Diário da MotoGP", n["resumo"], body, "", ld))

def calendario():
    hoje = datetime.date.today().isoformat()
    prox = next((c for c in CALENDARIO_2027 if c[1] >= hoje), None)
    rows = ""
    for e,d,gp,circ,sit in CALENDARIO_2027:
        dd = datetime.date.fromisoformat(d)
        pill = f' <span class="pill">{sit}</span>' if sit else ""
        hl = " hl" if gp=="Brasil" else ""
        rows += f'<div class="race{hl}"><div class="rd">{e}</div><div><b>{gp_nome(gp)}</b>{pill}<div class="meta">{circ}</div></div><div class="dt">{dd.day} {MESES[dd.month-1][:3]}</div></div>'
    body = f'''<div class="page"><h1>Calendário da MotoGP 2027</h1><p class="sub">22 etapas, de 7 de março a 28 de novembro. Primeiro ano das motos 850cc e dos pneus Pirelli. As datas são dos domingos de corrida; o calendário ainda é provisório.</p>
<div class="facts"><b>Datas para o torcedor brasileiro</b><ul><li>21 de fevereiro: lançamento da temporada no Rio de Janeiro</li><li>4 de abril: GP do Brasil, em Goiânia</li></ul></div>
<div class="ad"><!-- espaço AdSense --></div>{rows}
<p class="meta" style="margin-top:16px">Calendário provisório divulgado pela FIM e pela MotoGP em 25 de setembro de 2026. Pode mudar.</p></div>'''
    write("calendario.html", layout("calendario.html","Calendário MotoGP 2027: todas as datas | Diário da MotoGP","Calendário completo da MotoGP 2027: 22 etapas, GP do Brasil em Goiânia no dia 4 de abril.",body,"calendario.html"))

def classificacao():
    rows = ""
    for p,nm,nac,eq,moto,pts in CLASSIFICACAO_2026:
        cls = "top3" if p<=3 else ""
        if nac=="BRA": cls += " br"
        dif = "" if p==1 else f"-{CLASSIFICACAO_2026[0][5]-pts}"
        rows += f'<tr class="{cls}"><td>{p}</td><td><b>{html.escape(nm)}</b> <span class="flag">{nac}</span></td><td class="hide">{html.escape(eq)}</td><td>{moto}</td><td class="n">{pts}</td><td class="n hide" style="color:var(--mut);font-weight:500">{dif}</td></tr>'
    body = f'''<div class="page"><h1>Classificação final da MotoGP 2026</h1><p class="sub">Marc Márquez é o campeão, com 40 pontos de vantagem sobre Marco Bezzecchi. A Aprilia ficou com os títulos de construtores e de equipes.</p>
<div class="ad"><!-- espaço AdSense --></div>
<div class="scroll"><table class="std"><thead><tr><th>Pos</th><th>Piloto</th><th class="hide">Equipe</th><th>Moto</th><th style="text-align:right">Pontos</th><th class="hide" style="text-align:right">Dif.</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="meta" style="margin-top:14px">Classificação após a 22ª e última etapa, em Valência. Em destaque, o brasileiro Diogo Moreira.</p></div>'''
    write("classificacao.html", layout("classificacao.html","Classificação MotoGP 2026: tabela final | Diário da MotoGP","Tabela final do campeonato de pilotos da MotoGP 2026, com Marc Márquez campeão e Diogo Moreira em 15º.",body,"classificacao.html"))

def institucionais():
    sobre = f'''<div class="page"><article><h1>Sobre o Diário da MotoGP</h1>
<p>O Diário da MotoGP nasceu no YouTube, no canal <a href="{YT}">@diariodamotogp</a>, com uma proposta simples: contar tudo o que acontece na MotoGP em português, de forma direta e sem enrolação.</p>
<p>Aqui no site você encontra as notícias escritas pela nossa equipe, o calendário da temporada, a classificação do campeonato e a Loja do Diário, com produtos que indicamos nos vídeos.</p>
<h2>Como trabalhamos</h2><p>Todos os textos são escritos pela equipe do Diário da MotoGP a partir de resultados oficiais e informações públicas da categoria. Não reproduzimos textos de outros veículos.</p>
<h2>Loja e links de afiliado</h2><p>A Loja do Diário usa links de afiliado de lojas como Mercado Livre, Shopee e Netshoes. Quando alguém compra por esses links, podemos receber uma comissão, sem custo extra para quem compra. Isso ajuda a manter o site e o canal.</p>
<p>O Diário da MotoGP é um projeto independente e não tem ligação oficial com a MotoGP, a Dorna Sports ou a FIM.</p></article></div>'''
    write("sobre.html", layout("sobre.html","Sobre | Diário da MotoGP","Quem faz o Diário da MotoGP, como trabalhamos e como funciona a loja.",sobre,"sobre.html"))
    contato = f'''<div class="page"><article><h1>Contato</h1>
<p>Quer mandar uma sugestão de pauta, apontar um erro ou falar de parcerias? Fale com a gente:</p>
<div class="facts"><ul><li>YouTube: <a href="{YT}">youtube.com/@diariodamotogp</a></li><li>E-mail: em breve</li></ul></div>
<p>Respondemos o mais rápido possível.</p></article></div>'''
    write("contato.html", layout("contato.html","Contato | Diário da MotoGP","Fale com o Diário da MotoGP.",contato,""))
    priv = '''<div class="page"><article><h1>Política de privacidade</h1><p class="meta">Atualizada em 4 de dezembro de 2026</p>
<p>Esta política explica quais dados o site diariodamotogp.com.br coleta e como eles são usados, de acordo com a Lei Geral de Proteção de Dados (Lei nº 13.709/2018).</p>
<h2>Dados que coletamos</h2><p>O site não pede cadastro nem coleta nome, e-mail ou endereço dos visitantes. Na loja, a lista de favoritos fica guardada só no seu navegador e não é enviada para nós.</p>
<h2>Cookies e publicidade</h2><p>Podemos exibir anúncios do Google AdSense. O Google e seus parceiros usam cookies para mostrar anúncios com base nas suas visitas a este e a outros sites. Você pode desativar a publicidade personalizada nas <a href="https://adssettings.google.com">Configurações de anúncios do Google</a> e saber mais em <a href="https://policies.google.com/technologies/ads">Como o Google usa cookies em publicidade</a>.</p>
<h2>Medição de audiência</h2><p>Podemos usar ferramentas de estatística, como o Google Analytics, para entender quantas pessoas visitam o site e quais páginas são mais lidas. Esses dados são agregados e não identificam você.</p>
<h2>Links de afiliado</h2><p>A Loja do Diário leva você para lojas como Mercado Livre, Shopee e Netshoes por meio de links de afiliado. Ao clicar, a loja pode registrar um cookie para identificar que a visita veio daqui. A compra, o pagamento e a entrega acontecem inteiramente na loja, sob a política de privacidade dela.</p>
<h2>Seus direitos</h2><p>Você pode pedir informações sobre seus dados ou a exclusão deles pelo nosso canal no YouTube, <a href="https://www.youtube.com/@diariodamotogp">@diariodamotogp</a>.</p></article></div>'''
    write("privacidade.html", layout("privacidade.html","Política de privacidade | Diário da MotoGP","Como o Diário da MotoGP trata dados, cookies, anúncios e links de afiliado.",priv,""))

def sitemap():
    urls = ["", "calendario.html","classificacao.html","sobre.html","contato.html","privacidade.html","loja/"] + [f'noticias/{n["slug"]}.html' for n in NOTICIAS]
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(f"<url><loc>{SITE}/{u}</loc></url>" for u in urls) + "</urlset>\n"
    write("sitemap.xml", xml)
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

def so_loja():
    """Com o portal desligado: a raiz leva para a loja e só a privacidade continua publicada."""
    for f in ["calendario.html","classificacao.html","sobre.html","contato.html"]:
        (ROOT/f).unlink(missing_ok=True)
    for f in (ROOT/"noticias").glob("*.html"): f.unlink()
    write("index.html", '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Loja Diário da MotoGP</title><meta http-equiv="refresh" content="0; url=loja/"><link rel="canonical" href="'+SITE+'/loja/"></head><body><a href="loja/">Ir para a loja</a></body></html>\n')
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}/loja/</loc></url><url><loc>{SITE}/privacidade.html</loc></url></urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")

if __name__ == "__main__":
    institucionais()
    if PORTAL_ATIVO:
        home(); [artigo(n) for n in NOTICIAS]; calendario(); classificacao(); sitemap()
    else:
        so_loja()
    print("ok")
