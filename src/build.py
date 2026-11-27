"""Generator za Psilijum.rs (demo).
Pokretanje iz korena repozitorijuma:  python3 src/build.py
Pravi index.html i recepti/<slug>/index.html. Podatke menjajte ovde (RECEPTI, FAQ, RECENZIJE...)."""
import json, html, pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE = 'https://psilijum.rs/'
BUY50 = 'https://beyond.rs/shop/superhrana/psilijum-psyllium-organski-50g/'
BUY100 = 'https://beyond.rs/shop/superhrana/psilijum-psyllium-organski-100g/'
YT_ID = 'WFXA-WmwJ7E'   # video-recept sa Beyond stranice proizvoda
e = html.escape

# ------------------------------------------------------------------ RECEPTI
RECEPTI = [
 dict(slug='hleb-bez-brasna-sa-psilijumom', cover='foto-hleb', naslov='Hleb bez brašna sa psilijumom',
      opis='Hrskav hleb od ovsa i semenki koji drži oblik zahvaljujući psilijumu – bez brašna i bez kvasca.',
      tagovi=['bez brašna','bez kvasca','vlakna'], priprema='10 min + noć', pecenje='50 min', ukupno='PT11H', porcije='1 vekna (oko 12 kriški)', tezina='Lako',
      sastojci=['100 g ovsenih pahuljica','100 g suncokreta','50 g susama','50 g lanenog semena','4 kašike psilijum ljuspica','1 kašika maslinovog ulja','1 kašičica meda','300 ml vode','2 kašičice praška za pecivo','1 kašičica soli ili po ukusu'],
      koraci=['Odvojeno pomešajte suve i tečne sastojke (bez praška za pecivo), pa ih sjedinite i dobro izmešajte.','Ostavite smesu da odstoji preko noći – psilijum za to vreme upije vodu i poveže semenke.','Ujutru dodajte prašak za pecivo i ravnomerno umešajte.','Smesu prebacite u kalup oko 23 × 9 cm obložen papirom za pečenje.','Pecite u zagrejanoj rerni na 200 °C 20 minuta.','Izvadite hleb sa papirom, stavite ga direktno na rešetku i pecite još oko 30 minuta, dok lepo ne porumeni.','Pre sečenja ostavite da se potpuno ohladi.'],
      savet='Hleb je najlepši sutradan; čuvajte ga umotanog u platneni ubrus do 4 dana ili isečenog u zamrzivaču.',
      izvor='Recept sa stranice proizvoda Beyond psilijum, uz video-recept.', video=True),
 dict(slug='keto-lepinje-sa-psilijumom', cover='cover-lepinje', naslov='Keto lepinje sa psilijumom',
      opis='Mekane lepinje od bademovog brašna, bez glutena i sa malo ugljenih hidrata – psilijum im daje teksturu pravog peciva.',
      tagovi=['keto','bez glutena','bez kvasca'], priprema='15 min', pecenje='55 min', ukupno='PT70M', porcije='6 lepinja', tezina='Srednje',
      sastojci=['150 g bademovog brašna','5 kašika psilijum ljuspica (oko 25 g)','2 kašičice praška za pecivo','1 kašičica soli','2 kašičice jabukovog sirćeta','3 belanca','240 ml ključale vode','susam za posipanje'],
      koraci=['Zagrejte rernu na 175 °C i obložite pleh papirom za pečenje.','U činiji pomešajte bademovo brašno, psilijum, prašak za pecivo i so.','Dodajte sirće i belanca, pa kratko umutite.','Sipajte ključalu vodu i mešajte varjačom oko 30 sekundi dok testo ne postane kompaktno.','Navlaženim rukama oblikujte 6 lepinja i poređajte ih na pleh.','Pospite susamom i pecite 50–60 minuta, dok ne dobiju šupalj zvuk kada lupnete po dnu.'],
      savet='Ako koristite psilijum u prahu, stavite oko trećinu manje nego ljuspica.', izvor='Demo recept – za proveru nutricioniste.'),
 dict(slug='jutarnji-napitak-sa-psilijumom', cover='cover-napitak', naslov='Jutarnji napitak sa psilijumom i bananom',
      opis='Kremasti smuti za doručak koji daje osećaj sitosti do ručka – gotov za dva minuta.',
      tagovi=['doručak','brzo','vlakna'], priprema='2 min', pecenje='—', ukupno='PT2M', porcije='1 čaša', tezina='Lako',
      sastojci=['1 zrela banana','200 ml biljnog mleka ili jogurta','1 kašika ovsenih pahuljica','2 kafene kašičice psilijum ljuspica (4 g)','prstohvat cimeta','1 kašičica meda (po želji)'],
      koraci=['U blender stavite bananu, mleko ili jogurt, ovsene pahuljice, cimet i med.','Izblendirajte do glatke smese.','Dodajte psilijum i kratko promešajte kašikom.','Popijte odmah, pre nego što se napitak zgusne.','Posle napitka popijte još jednu čašu vode.'],
      savet='Psilijum brzo vezuje tečnost – ako napitak odstoji, dodajte malo mleka i promešajte.', izvor='Demo recept – za proveru nutricioniste.'),
 dict(slug='bezglutenske-palacinke-sa-psilijumom', cover='cover-palacinke', naslov='Bezglutenske palačinke sa psilijumom',
      opis='Tanke i elastične palačinke od pirinčanog brašna koje se ne cepaju pri okretanju.',
      tagovi=['bez glutena','desert','porodično'], priprema='20 min', pecenje='20 min', ukupno='PT40M', porcije='oko 8 palačinki', tezina='Lako',
      sastojci=['150 g pirinčanog brašna','1 kašika psilijum ljuspica','2 jaja','350 ml mleka','1 kašika ulja','prstohvat soli','voće i med za serviranje'],
      koraci=['Umutite jaja sa mlekom, uljem i solju.','Postepeno dodajte pirinčano brašno i psilijum, mešajući da ne bude grudvica.','Ostavite smesu 15 minuta da psilijum nabubri.','Ako je smesa pregusta, dodajte malo mleka.','Pecite palačinke na blago nauljenom tiganju, oko minut sa svake strane.','Služite sa svežim voćem i medom.'],
      savet='Psilijum daje elastičnost koju inače daje gluten, pa palačinke lakše okrećete i punite.', izvor='Demo recept – za proveru nutricioniste.'),
 dict(slug='chia-puding-sa-psilijumom', cover='cover-puding', naslov='Chia puding sa psilijumom i bobicama',
      opis='Puding preko noći, pun vlakana, za doručak ili užinu u teglici.',
      tagovi=['preko noći','vegan','užina'], priprema='5 min + noć', pecenje='—', ukupno='PT8H5M', porcije='2 teglice', tezina='Lako',
      sastojci=['2 kašike chia semenki','1 kafena kašičica psilijum ljuspica (2 g)','250 ml biljnog mleka','1 kašičica javorovog sirupa ili meda','par kapi ekstrakta vanile','bobičasto voće i nana za ukrašavanje'],
      koraci=['U teglu sipajte mleko, sirup i vanilu.','Dodajte chia semenke i psilijum, pa odmah dobro promešajte ili protresite zatvorenu teglu.','Posle 10 minuta promešajte još jednom.','Ostavite u frižideru preko noći.','Ujutru rasporedite u dve teglice i ukrasite bobicama i nanom.'],
      savet='Za gušći puding dodajte još pola kašičice psilijuma; za ređi – malo mleka.', izvor='Demo recept – za proveru nutricioniste.'),
]

FAQ = [
 ('Šta je psilijum?','Psilijum su ljuspice semena biljke Plantago ovata, poznate i kao indijska bokvica (u Indiji isabgol). Bogate su prirodnim biljnim vlaknima i u vodi stvaraju gel.'),
 ('Kako se koriste psilijum ljuspice?','Za odrasle i adolescente preporučuju se 2 kafene kašičice (4 g), a za decu od 6 do 12 godina 1 kafena kašičica (2 g). Rastvorite u 2 dl vode, soka ili čaja, ostavite nekoliko minuta i popijte, a zatim popijte još jednu čašu vode.'),
 ('Zašto uz psilijum treba piti više vode?','Psilijum upija tečnost i bubri. Dovoljna količina vode tokom dana pomaže da vlakna rade svoj posao i smanjuje osećaj nadutosti.'),
 ('Da li je psilijum pogodan za keto ishranu?','Da. Na 100 g ima samo 2,5 g ugljenih hidrata, pa se često koristi u keto ishrani kojoj inače nedostaju vlakna.'),
 ('Može li psilijum da zameni gluten u pečenju?','Psilijum vezuje testo slično glutenu, pa bezglutenski hlebovi i peciva lakše drže oblik i ne raspadaju se posle pečenja.'),
 ('Koja je razlika između ljuspica i praha?','Prah je samleveni psilijum i brže upija tečnost. U receptima stavite oko trećinu manje praha nego ljuspica.'),
 ('U kakvim pakovanjima se prodaje Beyond psilijum?','U kesicama od 50 g i 100 g.'),
 ('Koliki je rok upotrebe?','Psilijum se obično deklariše na 2 godine. Tačan rok je označen na svakom pakovanju.'),
 ('Gde mogu da kupim Beyond psilijum?','U bolje snabdevenim prodavnicama zdrave hrane, u Mercatoru i većim supermarketima, kao i onlajn na beyond.rs, uz isporuku do 4 radna dana.'),
 ('Da li psilijum mogu da koriste trudnice i osobe koje piju lekove?','Vlakna mogu da utiču na upijanje nekih lekova, pa se lekovi obično uzimaju razmaknuto od psilijuma. U trudnoći, dojenju i uz terapiju posavetujte se sa lekarom ili farmaceutom.'),
]

RECENZIJE = [  # DEMO – izmišljeni primeri, zameniti stvarnim recenzijama uz saglasnost kupaca
 ('Jelena M.','Keto ishrana', 'Konačno hleb koji se ne raspada! Pravim keto lepinje svake nedelje, a psilijum je tajni sastojak.'),
 ('Marko P.','Bez glutena', 'Bezglutenske palačinke sa psilijumom su elastične i lako se okreću. Deca ne primećuju razliku.'),
 ('Snežana R.','Varenje', 'Ujutru kašičica u čaši vode i jutarnji smuti – osećam se lakše i duže sam sita.'),
 ('Ivana T.','Recepti', 'Hleb bez brašna iz video-recepta mi je ispao iz prve. Pravim ga sa duplom količinom semenki.'),
]

# ------------------------------------------------------------------ CSS
CSS = """
:root{--cream:#faf6ec;--paper:#fffdf8;--sand:#efe4cf;--husk:#e4d4b4;--green:#3d7020;--green-d:#23421a;--leaf:#8cbf5f;--orange:#a84808;--ink:#22301c;--muted:#5d6a55;--line:#e5dcc8;--max:1180px;--serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--cream);color:var(--ink);font:400 17px/1.7 var(--sans)}
img{max-width:100%;height:auto;display:block}
figure{margin:0}
a{color:var(--green)}
:focus-visible{outline:3px solid var(--orange);outline-offset:3px}
h1,h2,h3{font-family:var(--serif);line-height:1.12;margin:0 0 .5em;letter-spacing:-.01em;color:var(--green-d);text-wrap:balance}
h2{font-size:clamp(1.9rem,4vw,2.7rem)}
h3{font-size:1.25rem}
p{margin:0 0 1em}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
.demo{background:var(--green-d);color:#f1f6ea;font-size:.85rem;text-align:center;padding:8px 16px}
.demo b{color:#ffd59a}
.top{position:sticky;top:0;z-index:30;background:rgba(250,246,236,.92);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;height:66px;gap:14px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--green-d);font:700 1.3rem/1 var(--serif)}
.logo svg{width:34px;height:34px}
.logo .lt span{color:var(--green)}
.menu{display:flex;gap:2px;align-items:center}
.menu a{color:var(--ink);text-decoration:none;font-weight:600;font-size:.94rem;padding:8px 11px;border-radius:999px}
.menu a:hover{background:var(--sand)}
.btn{display:inline-flex;align-items:center;gap:.5em;border-radius:999px;padding:.9em 1.5em;font:700 1rem/1 var(--sans);text-decoration:none;border:0;cursor:pointer;transition:transform .15s,background .15s}
.btn-g{background:var(--green);color:#fff}.btn-g:hover{background:var(--green-d);transform:translateY(-1px)}
.btn-o{background:var(--orange);color:#fff}.btn-o:hover{background:#863905}
.btn-l{color:var(--green-d);box-shadow:inset 0 0 0 2px var(--green-d)}.btn-l:hover{background:var(--green-d);color:#fff}
.menu .btn{padding:.7em 1.1em;margin-left:6px;color:#fff}
.mob{display:none}
@media (max-width:960px){.menu{display:none}.mob{display:block}
 .mob summary{list-style:none;cursor:pointer;font-weight:700;padding:8px 14px;border-radius:999px;background:var(--green-d);color:#fff}
 .mob summary::-webkit-details-marker{display:none}
 .mob nav{position:absolute;left:0;right:0;top:66px;background:var(--cream);border-bottom:1px solid var(--line);padding:6px 20px 20px}
 .mob nav a{display:block;padding:11px 0;border-bottom:1px solid var(--line);color:var(--ink);text-decoration:none;font:600 1.1rem var(--serif)}
 .mob nav .btn{display:flex;justify-content:center;margin-top:14px;color:#fff;font-family:var(--sans)}}
section{padding:84px 0}
.alt{background:var(--paper);border-block:1px solid var(--line)}
.kick{display:inline-block;font:700 .78rem/1 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--orange);margin-bottom:14px}
.lede{color:var(--muted);max-width:680px;font-size:1.08rem}
.hero{padding:48px 0 70px;background:linear-gradient(180deg,var(--cream),var(--sand))}
.hero .wrap{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:center}
.hero h1{font-size:clamp(2.4rem,5.6vw,4rem);margin-bottom:.35em}
.hero h1 em{font-style:italic;color:var(--green)}
.hero .lede{font-size:1.15rem}
.acts{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 30px}
.badges{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:0}
.badges li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 14px;font-size:.88rem;font-weight:600;color:var(--green-d)}
.badges b{color:var(--green)}
.hero figure{margin:0;border-radius:32px;overflow:hidden;box-shadow:0 30px 60px -30px rgba(70,55,25,.45)}
.hero-photo{position:relative;padding:0;min-height:clamp(560px,50vw,760px);display:flex;align-items:center;overflow:hidden;background:#f3efe7}
.hero-photo .hbg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:68% 50%}
@media (min-width:881px){.hero-photo{background:linear-gradient(180deg,#ede6dc,#e9e3dc)}.hero-photo .hbg{inset:auto 0 0 auto;height:80%;width:auto;max-width:none;aspect-ratio:1672/941;object-position:50% 50%;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 22%),linear-gradient(180deg,transparent 0,#000 16%);-webkit-mask-composite:source-in;mask-image:linear-gradient(90deg,transparent 0,#000 22%),linear-gradient(180deg,transparent 0,#000 16%);mask-composite:intersect}}
.hero-photo::before{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(250,247,240,.94) 0%,rgba(250,247,240,.82) 34%,rgba(250,247,240,.25) 52%,rgba(250,247,240,0) 62%)}
.hero-photo .wrap{position:relative;z-index:2;display:block;width:100%}
.htxt{max-width:540px;padding:40px 0}
.hero-photo .badges li{background:rgba(255,255,255,.9)}
@media (max-width:880px){.hero.hero-photo{display:block;min-height:0;padding:0}.hero-photo .hbg{position:relative;height:auto;aspect-ratio:16/10;object-position:78% 50%}.hero-photo::before{display:none}.htxt{padding:26px 0 34px}}
@media (max-width:880px){.hero .wrap{grid-template-columns:1fr}.hero{padding-top:30px}}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}
@media (max-width:880px){.grid2{grid-template-columns:1fr;gap:28px}section{padding:64px 0}}
.card{background:#fff;border:1px solid var(--line);border-radius:24px;padding:26px}
.info{margin-top:44px}
.infog{background:#fff;border:1px solid var(--line);border-radius:24px;padding:24px}
.infog svg{width:100%;height:auto;display:block}
.infog figcaption{font-size:.85rem;color:var(--muted);margin-top:10px}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:14px;list-style:none;padding:0;margin:26px 0 0;counter-reset:s}
.steps li{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px;position:relative}
.steps li::before{counter-increment:s;content:counter(s);position:absolute;top:-14px;left:18px;width:30px;height:30px;border-radius:50%;background:var(--green);color:#fff;display:grid;place-items:center;font-weight:700;font-size:.9rem}
.steps svg{width:56px;height:56px;margin:6px 0 10px}
.steps b{display:block;font-family:var(--serif);font-size:1.1rem;color:var(--green-d)}
.steps span{font-size:.92rem;color:var(--muted)}
@media (max-width:880px){.steps{grid-template-columns:1fr 1fr}}
@media (max-width:480px){.steps{grid-template-columns:1fr}}
.who{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin-top:22px}
.who div{background:var(--sand);border-radius:18px;padding:18px}
.who b{display:block;font-family:var(--serif);font-size:1.1rem;color:var(--green-d)}
.who span{font-size:.92rem;color:var(--muted)}
table{width:100%;border-collapse:collapse;font-size:.95rem}
th,td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)}
th{color:var(--muted);font-weight:600;font-size:.82rem;text-transform:uppercase;letter-spacing:.06em}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
tr.hl td{font-weight:700;color:var(--green-d);background:#f2f7ec}
.packs{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px;margin-top:26px}
.pack{background:#fff;border:1px solid var(--line);border-radius:24px;padding:22px;display:grid;grid-template-columns:110px 1fr;gap:16px;align-items:center}
.pack b{font-family:var(--serif);font-size:1.3rem;color:var(--green-d);display:block}
.pack .btn{padding:.6em 1em;font-size:.86rem}
.pack .price{font-size:1.5rem;font-weight:800;color:var(--orange);margin:4px 0 10px;display:block}
.dose{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.dose .card{display:flex;gap:18px;align-items:center}
.dose svg{flex:none;width:84px;height:84px}
.dose b{font-family:var(--serif);font-size:1.6rem;color:var(--green-d);display:block;line-height:1.1}
@media (max-width:700px){.dose{grid-template-columns:1fr}}
.warn{margin-top:22px;border-left:4px solid var(--orange);background:#fff7ee;padding:14px 18px;border-radius:0 14px 14px 0;font-size:.95rem}
.video{position:relative;border-radius:26px;overflow:hidden;aspect-ratio:16/9;background:#2a2a24;box-shadow:0 30px 60px -30px rgba(40,30,10,.5)}
.video img,.video iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0}
.video button{position:absolute;inset:0;width:100%;height:100%;border:0;background:linear-gradient(180deg,rgba(0,0,0,.05),rgba(0,0,0,.45));cursor:pointer;display:grid;place-items:center;color:#fff;font:700 1.05rem var(--sans)}
.video button span{display:flex;flex-direction:column;align-items:center;gap:12px}
.video button i{width:84px;height:84px;border-radius:50%;background:#e62117;display:grid;place-items:center;box-shadow:0 10px 30px rgba(0,0,0,.35);font-style:normal}
.video button i::after{content:"";border-left:26px solid #fff;border-top:16px solid transparent;border-bottom:16px solid transparent;margin-left:6px}
.vnote{font-size:.82rem;color:var(--muted);margin-top:10px}
.recipes{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:22px;margin-top:30px}
.rc{background:#fff;border:1px solid var(--line);border-radius:24px;overflow:hidden;text-decoration:none;color:var(--ink);display:flex;flex-direction:column;transition:transform .2s,box-shadow .2s}
.rc:hover{transform:translateY(-4px);box-shadow:0 24px 40px -26px rgba(60,45,15,.5)}
.rc img{aspect-ratio:3/2;object-fit:cover;width:100%}
.rc>div{padding:18px 20px 22px}
.rc h3{margin-bottom:.35em}
.rc p{font-size:.95rem;color:var(--muted);margin:0 0 12px}
.tags{display:flex;flex-wrap:wrap;gap:6px}
.tags span{font-size:.76rem;font-weight:700;background:var(--sand);color:var(--green-d);border-radius:999px;padding:4px 10px}
.reviews{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:18px;margin-top:28px}
.rv{background:#fff;border:1px solid var(--line);border-radius:22px;padding:24px;position:relative}
.rv .st{color:#d89b12;letter-spacing:2px}
.rv blockquote{margin:10px 0 14px;font:italic 1.05rem/1.6 var(--serif)}
.rv figcaption{font-weight:700;font-size:.92rem}
.rv figcaption span{display:block;font-weight:400;color:var(--muted);font-size:.85rem}
.rv .dm{position:absolute;top:14px;right:14px;font-size:.68rem;font-weight:800;letter-spacing:.08em;background:#fff1d6;color:#8a5a00;border-radius:6px;padding:3px 7px}
.faq{max-width:860px}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:18px 44px 18px 0;font:700 1.1rem/1.35 var(--serif);color:var(--green-d);position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:14px;width:30px;height:30px;border-radius:50%;background:var(--sand);display:grid;place-items:center;font:500 1.3rem var(--sans);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg);background:var(--leaf);color:#fff}
.faq details p{color:var(--muted);margin:0 0 18px}
.cta{background:var(--green-d);color:#eef5e6;text-align:center;border-radius:32px;padding:50px 24px;margin:0 auto;max-width:var(--max)}
.cta h2{color:#fff}
.cta p{color:#cfe0c2}
footer{padding:40px 0 50px;color:var(--muted);font-size:.88rem}
footer .wrap{display:grid;gap:10px}
footer a{color:var(--green-d)}
/* recipe page */
.crumbs{font-size:.88rem;color:var(--muted);margin:22px 0 10px}
.crumbs a{color:var(--muted)}
.rhead{display:grid;grid-template-columns:1.05fr .95fr;gap:36px;align-items:center;padding:10px 0 40px}
.rhead img{border-radius:28px;box-shadow:0 30px 60px -30px rgba(70,55,25,.45)}
.meta{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:20px 0}
.meta div{background:#fff;border:1px solid var(--line);border-radius:16px;padding:10px 12px}
.meta small{display:block;color:var(--muted);font-size:.72rem;text-transform:uppercase;letter-spacing:.08em}
.meta b{font-size:.98rem;color:var(--green-d)}
@media (max-width:880px){.rhead{grid-template-columns:1fr}.meta{grid-template-columns:1fr 1fr}}
.rbody{display:grid;grid-template-columns:.85fr 1.15fr;gap:34px;align-items:start;padding-bottom:50px}
@media (max-width:880px){.rbody{grid-template-columns:1fr}}
.ing{position:sticky;top:90px}
.ing ul{padding-left:0;list-style:none;margin:0}
.ing li{padding:9px 0 9px 30px;border-bottom:1px dashed var(--line);position:relative}
.ing li::before{content:"";position:absolute;left:4px;top:15px;width:12px;height:12px;border-radius:50%;border:2px solid var(--leaf)}
.how ol{padding-left:0;list-style:none;counter-reset:k;margin:0}
.how li{counter-increment:k;padding:0 0 18px 54px;position:relative;min-height:40px}
.how li::before{content:counter(k);position:absolute;left:0;top:-2px;width:38px;height:38px;border-radius:50%;background:var(--green);color:#fff;display:grid;place-items:center;font-weight:800}
.tip{background:var(--sand);border-radius:18px;padding:16px 20px;margin-top:10px}
.src{font-size:.85rem;color:var(--muted);margin-top:14px}
@media (prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
"""

LOGO = '<svg viewBox="0 0 48 48" aria-hidden="true"><circle cx="24" cy="24" r="23" fill="#23421a"/><path d="M24 39V15" stroke="#8cbf5f" stroke-width="2.4" stroke-linecap="round"/>' + ''.join(f'<ellipse cx="{24+(3 if i%2 else -3)}" cy="{14+i*3.2:.1f}" rx="3.4" ry="2.2" fill="#e4d4b4"/>' for i in range(7)) + '<path d="M24 39c-6-3-10-8-11-14 5 2 9 6 11 14zM24 39c6-3 10-8 11-14-5 2-9 6-11 14z" fill="#8cbf5f"/></svg>'

def head(title, desc, canonical, depth, extra_ld, og_img='img/foto-hero-og.jpg'):
    return f'''<!doctype html>
<html lang="sr-Latn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<!-- DEMO: noindex dok nutricionista ne potvrdi podatke. Pre objave ukloniti. -->
<meta name="robots" content="noindex, nofollow">
<link rel="canonical" href="{canonical}">
<meta name="theme-color" content="#23421a">
<link rel="icon" href="data:image/svg+xml,{LOGO.replace('"',"'").replace('#','%23').replace('<','%3C').replace('>','%3E').replace(' aria-hidden=%27true%27','').replace('viewBox','xmlns=%27http://www.w3.org/2000/svg%27 viewBox')}">
<meta property="og:type" content="website">
<meta property="og:locale" content="sr_RS">
<meta property="og:site_name" content="Psilijum.rs">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{og_img}">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(extra_ld, ensure_ascii=False, separators=(',',':'))}</script>
</head>
<body>
<div class="demo"><b>DEMO</b> · Prikaz koncepta sajta. Nutritivni i zdravstveni podaci čekaju proveru nutricioniste; recenzije su primeri.</div>
<header class="top"><div class="wrap">
 <a class="logo" href="{depth}">{LOGO}<span class="lt">Psilijum<span>.rs</span></span></a>
 <nav class="menu" aria-label="Glavni meni">
  <a href="{depth}#o-psilijumu">O psilijumu</a><a href="{depth}#upotreba">Upotreba</a><a href="{depth}#recepti">Recepti</a><a href="{depth}#video">Video</a><a href="{depth}#recenzije">Utisci</a><a href="{depth}#pitanja">Pitanja</a>
  <a class="btn btn-o" href="{BUY50}" rel="noopener">Kupi psilijum</a>
 </nav>
 <details class="mob"><summary>Meni</summary><nav aria-label="Mobilni meni">
  <a href="{depth}#o-psilijumu">O psilijumu</a><a href="{depth}#upotreba">Upotreba</a><a href="{depth}#recepti">Recepti</a><a href="{depth}#video">Video</a><a href="{depth}#recenzije">Utisci</a><a href="{depth}#pitanja">Pitanja</a>
  <a class="btn btn-o" href="{BUY50}" rel="noopener">Kupi psilijum</a>
 </nav></details>
</div></header>
'''

def foot(depth):
    return f'''<footer><div class="wrap">
 <p><b>Psilijum.rs</b> – sve o psilijumu, vlaknima i receptima. Proizvod: Beyond organski psilijum (ljuspice), poreklom iz Indije. Kupovina na <a href="https://beyond.rs/" rel="noopener">beyond.rs</a>.</p>
 <p>Informacije na sajtu su opšteg karaktera i ne zamenjuju savet lekara ili nutricioniste. Fotografije na naslovnoj i u receptu za hleb su AI ilustracije za demo; ostale ilustracije: Psilijum.rs. Fotografija pakovanja: Beyond.</p>
 <p>© 2026 Psilijum.rs · demo verzija</p>
</div></footer>
<script>document.querySelectorAll('.mob nav a').forEach(function(a){{a.addEventListener('click',function(){{a.closest('details').open=false}})}});
var vb=document.getElementById('vbtn');if(vb)vb.addEventListener('click',function(){{var v=document.getElementById('vwrap'),f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/{YT_ID}?autoplay=1&rel=0';f.title='Video-recept: hleb bez brašna sa psilijumom';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;v.innerHTML='';v.appendChild(f)}});</script>
</body>
</html>'''

def pic(name, alt, sizes, small, big, w, h, eager=False, depth=''):
    lazy = '' if eager else ' loading="lazy" decoding="async"'
    pr = ' fetchpriority="high"' if eager else ''
    return f'<img src="{depth}img/{name}-{big}.webp" srcset="{depth}img/{name}-{small}.webp {small}w, {depth}img/{name}-{big}.webp {big}w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{lazy}{pr}>'

# ------------------------------------------------------------------ INFOGRAFIKE (inline SVG)
def donut():
    data=[('Biljna vlakna',87.8,'#4f8a2b'),('Ugljeni hidrati',2.5,'#e3a33a'),('Proteini',1.4,'#c4570c'),('Masti',0.2,'#7a5c3a'),('Voda i minerali',8.1,'#d9cfb9')]
    import math
    cx,cy,r,sw=150,150,104,46; C=2*math.pi*r; off=0; arcs=''
    for n,v,c in data:
        L=C*v/100; arcs+=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-dasharray="{L:.2f} {C-L:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 {cx} {cy})"/>'; off+=L
    leg=''.join(f'<g transform="translate(330 {70+i*42})"><rect width="18" height="18" rx="5" fill="{c}"/><text x="30" y="14" font-size="17" fill="#22301c" font-family="system-ui,sans-serif">{n}</text><text x="300" y="14" font-size="17" text-anchor="end" font-weight="700" fill="#22301c" font-family="system-ui,sans-serif">{str(v).replace(".",",")} g</text></g>' for i,(n,v,c) in enumerate(data))
    return f'''<figure class="infog"><svg viewBox="0 0 640 300" role="img" aria-label="Sastav 100 g psilijuma: 87,8 g biljnih vlakana, 2,5 g ugljenih hidrata, 1,4 g proteina, 0,2 g masti">
{arcs}<text x="150" y="146" text-anchor="middle" font-size="44" font-weight="800" fill="#23421a" font-family="Georgia,serif">87,8 g</text><text x="150" y="174" text-anchor="middle" font-size="15" fill="#5d6a55" font-family="system-ui,sans-serif">vlakana u 100 g</text>{leg}</svg>
<figcaption>Sastav 100 g Beyond psilijum ljuspica prema nutritivnoj deklaraciji. „Voda i minerali“ je razlika do 100 g (procena).</figcaption></figure>'''

def compare():
    rows=[('Psilijum ljuspice',87.8,True),('Chia semenke',34,False),('Laneno seme',27,False),('Ovsene mekinje',15,False),('Integralni hleb',7,False)]
    bars=''
    for i,(n,v,h) in enumerate(rows):
        y=30+i*52; w=v/90*400
        bars+=f'<text x="0" y="{y+22}" font-size="16" fill="#22301c" font-family="system-ui,sans-serif" font-weight="{700 if h else 400}">{n}</text><rect x="170" y="{y}" width="{w:.1f}" height="32" rx="8" fill="{"#4f8a2b" if h else "#d8cbb0"}"/><text x="{170+w+10:.1f}" y="{y+22}" font-size="16" font-weight="700" fill="#23421a" font-family="system-ui,sans-serif">{str(v).replace(".",",")} g</text>'
    return f'''<figure class="infog"><svg viewBox="0 0 640 300" role="img" aria-label="Vlakna na 100 g: psilijum 87,8 g, chia oko 34 g, lan oko 27 g, ovsene mekinje oko 15 g, integralni hleb oko 7 g">{bars}</svg>
<figcaption>Vlakna na 100 g namirnice. Psilijum prema deklaraciji Beyond; ostalo su približne vrednosti iz opštih tabela – za proveru nutricioniste.</figcaption></figure>'''

def journey():
    st=[('🌱','Plantago ovata','biljka iz Indije'),('🌾','~15.000 semenki','po jednoj biljci'),('☀️','Sečenje i sušenje','15 cm iznad tla'),('🫘','Mlaćenje i vejanje','izdvajaju se ljuspice'),('🛍️','Organske ljuspice','Beyond 50 g i 100 g')]
    g=''
    for i,(ic,t,s) in enumerate(st):
        x=80+i*170
        g+=f'<circle cx="{x}" cy="70" r="42" fill="{"#4f8a2b" if i==4 else "#efe4cf"}"/><text x="{x}" y="84" text-anchor="middle" font-size="36">{ic}</text><text x="{x}" y="142" text-anchor="middle" font-size="14.5" font-weight="700" fill="#23421a" font-family="system-ui,sans-serif">{t}</text><text x="{x}" y="162" text-anchor="middle" font-size="13" fill="#5d6a55" font-family="system-ui,sans-serif">{s}</text>'
        if i<4: g+=f'<path d="M{x+50} 70 H{x+112}" stroke="#8cbf5f" stroke-width="3" stroke-dasharray="4 5"/><path d="M{x+110} 64 l7 6 -7 6" fill="none" stroke="#8cbf5f" stroke-width="3"/>'
    return f'<figure class="infog"><svg viewBox="0 0 840 180" role="img" aria-label="Od biljke do kesice: Plantago ovata, seme, sečenje i sušenje, mlaćenje i vejanje, organske ljuspice">{g}</svg><figcaption>Tradicionalni način dobijanja psilijuma u Indiji, najvećem proizvođaču na svetu.</figcaption></figure>'

ICON_SPOON='<svg viewBox="0 0 56 56" aria-hidden="true"><ellipse cx="18" cy="22" rx="14" ry="10" fill="#c9965e"/><ellipse cx="18" cy="20" rx="11" ry="6" fill="#efe3c9"/><rect x="28" y="20" width="26" height="5" rx="2.5" fill="#c08a52" transform="rotate(20 28 20)"/></svg>'
ICON_GLASS='<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M14 8h28l-4 42H18z" fill="#e3f2f6" stroke="#9cc7d3" stroke-width="2"/><path d="M16 22h24l-3 28H19z" fill="#bfe0ea"/></svg>'
ICON_GEL='<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M14 8h28l-4 42H18z" fill="#f4ecd8" stroke="#d9c79f" stroke-width="2"/><path d="M16 18h24l-3 32H19z" fill="#e4d4b4"/><circle cx="24" cy="30" r="2" fill="#fff"/><circle cx="32" cy="38" r="2.4" fill="#fff"/><circle cx="27" cy="44" r="1.6" fill="#fff"/></svg>'
ICON_GUT='<svg viewBox="0 0 56 56" aria-hidden="true"><path d="M12 14c10-6 22-6 32 0v8c0 6-8 6-12 2s-12-4-12 4 10 8 16 6 10 4 6 10-18 6-26 0" fill="none" stroke="#8cbf5f" stroke-width="6" stroke-linecap="round"/></svg>'

# ------------------------------------------------------------------ NASLOVNA
def index():
    ld = {"@context":"https://schema.org","@graph":[
      {"@type":"WebSite","@id":SITE+"#website","url":SITE,"name":"Psilijum.rs","inLanguage":"sr-Latn"},
      {"@type":"Product","@id":SITE+"#product","name":"Beyond psilijum (psyllium) organski – ljuspice","brand":{"@type":"Brand","name":"Beyond"},
       "image":[SITE+"img/pakovanje-50g-600.webp",SITE+"img/pakovanje-100g-600.webp"],
       "description":"Organske ljuspice semena biljke Plantago ovata, prirodno bogate biljnim vlaknima (87,8 g na 100 g). Poreklo: Indija.",
       "sku":"1300022","category":"Superhrana",
       "offers":[{"@type":"Offer","name":"50 g","price":"430.00","priceCurrency":"RSD","availability":"https://schema.org/InStock","url":BUY50},
                 {"@type":"Offer","name":"100 g","price":"765.00","priceCurrency":"RSD","availability":"https://schema.org/InStock","url":BUY100}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]},
      {"@type":"ItemList","name":"Recepti sa psilijumom","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{SITE}recepti/{r['slug']}/","name":r['naslov']} for i,r in enumerate(RECEPTI)]}
    ]}
    cards=''.join(f'''<a class="rc" href="recepti/{r['slug']}/">{pic(r['cover'],r['naslov'],"(max-width: 700px) 92vw, 380px",600,1200,1200,800)}<div><h3>{e(r['naslov'])}</h3><p>{e(r['opis'])}</p><div class="tags">{''.join(f'<span>{e(t)}</span>' for t in r['tagovi'])}</div></div></a>''' for r in RECEPTI)
    revs=''.join(f'''<figure class="rv"><span class="dm">PRIMER</span><div class="st" aria-label="Ocena 5 od 5">★★★★★</div><blockquote>{e(t)}</blockquote><figcaption>{e(n)}<span>{e(k)}</span></figcaption></figure>''' for n,k,t in RECENZIJE)
    faqs=''.join(f'<details{" open" if i==0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i,(q,a) in enumerate(FAQ))
    body=f'''<main>
<section class="hero hero-photo">
 <img class="hbg" src="img/foto-hero-1672.webp" srcset="img/foto-hero-800.webp 800w, img/foto-hero-1280.webp 1280w, img/foto-hero-1672.webp 1672w" sizes="100vw" width="1672" height="941" alt="Beyond organski psilijum u ljuspicama na drvenoj podlozi, uz činiju ljuspica, drvenu kašiku i čašu vode" fetchpriority="high">
 <div class="wrap">
 <div class="htxt">
  <span class="kick">Organski · Bez glutena · Keto</span>
  <h1>Psilijum – <em>prirodna vlakna</em> za lako varenje i hleb koji drži oblik</h1>
  <p class="lede">Ljuspice semena indijske bokvice sa 87,8 g biljnih vlakana na 100 g. Kašičica u čaši vode ujutru ili „tajni sastojak“ u bezglutenskom i keto pečenju.</p>
  <div class="acts"><a class="btn btn-g" href="#recepti">Pogledajte recepte</a><a class="btn btn-l" href="#o-psilijumu">Sve o psilijumu</a></div>
  <ul class="badges"><li><b>87,8 g</b> vlakana / 100 g</li><li>Samo <b>2,5 g</b> UH</li><li>Organski, poreklo Indija</li></ul>
 </div>
 </div>
</div></section>

<section id="o-psilijumu"><div class="wrap">
 <div class="grid2">
  <div>
   <span class="kick">O proizvodu</span>
   <h2>Šta je psilijum i zašto ga svi dodaju u hleb?</h2>
   <p>Psilijum (<i>Psyllium</i>) su ljuspice semena biljke <b>Plantago ovata</b>, kod nas poznate kao indijska bokvica, a u Indiji kao <i>isabgol</i>. Kada dođu u dodir sa vodom, ljuspice upijaju tečnost i stvaraju mekan gel – zato su istovremeno prirodan izvor vlakana i odlično „vezivo“ u kuhinji.</p>
   <p>Beyond psilijum je <b>organski</b>: biljke se gaje bez upotrebe hemikalija u Indiji, najvećem proizvođaču psilijuma na svetu. Ljuspice imaju neutralan ukus, pa ne menjaju ukus jela.</p>
   <p>Biljna vlakna doprinose normalnoj funkciji creva i ubrzanju prolaska crevnog sadržaja. U ajurvedi se psilijum vekovima koristi kao blagi prirodni laksativ, a savremena istraživanja ispituju i njegov uticaj na osećaj sitosti, holesterol i šećer u krvi.</p>
  </div>
  {donut()}
 </div>
 <div class="info">{journey()}</div>
 <div class="info grid2">
  <div><h3>Koliko vlakana u odnosu na druge namirnice?</h3><p>Psilijum je jedan od najkoncentrovanijih prirodnih izvora vlakana: u 100 g ljuspica ima više vlakana nego u istoj količini chia semenki, lana ili ovsenih mekinja zajedno. Zato je za dnevnu porciju dovoljna jedna do dve kašičice.</p></div>
  {compare()}
 </div>
 <h3 style="margin-top:50px">Kako psilijum radi – od kašičice do creva</h3>
 <ol class="steps">
  <li>{ICON_SPOON}<b>Kašičica ljuspica</b><span>2 kafene kašičice (4 g) za odrasle</span></li>
  <li>{ICON_GLASS}<b>U 2 dl tečnosti</b><span>voda, sok ili čaj</span></li>
  <li>{ICON_GEL}<b>Nastaje gel</b><span>vlakna upijaju vodu za nekoliko minuta</span></li>
  <li>{ICON_GUT}<b>Lakše varenje</b><span>vlakna pomažu normalnom radu creva</span></li>
 </ol>
 <h3 style="margin-top:50px">Za koga je psilijum</h3>
 <div class="who">
  <div><b>Keto ishrana</b><span>vlakna kojih u keto jelovniku često nedostaje, uz samo 2,5 g UH na 100 g</span></div>
  <div><b>Bez glutena</b><span>„lepak“ koji bezglutenskim testima daje elastičnost i oblik</span></div>
  <div><b>Bez kvasca</b><span>bolja tekstura beskvasnog hleba i peciva</span></div>
  <div><b>Redovno varenje</b><span>prirodna biljna vlakna za normalnu funkciju creva</span></div>
  <div><b>Osećaj sitosti</b><span>gel u želucu daje osećaj punoće</span></div>
 </div>
 <div class="grid2 info">
  <div class="card">
   <h3>Nutritivna deklaracija</h3>
   <table><thead><tr><th>Nutritivne vrednosti</th><th class="n">100 g</th><th class="n">2 g (1 kaf. kašičica)</th></tr></thead><tbody>
    <tr><td>Energetska vrednost</td><td class="n">776 kJ / 193 kcal</td><td class="n">15,5 kJ / 3,9 kcal</td></tr>
    <tr><td>Masti</td><td class="n">0,2 g</td><td class="n">0 g</td></tr>
    <tr><td>– zasićene masne kiseline</td><td class="n">0 g</td><td class="n">0 g</td></tr>
    <tr><td>Ugljeni hidrati</td><td class="n">2,5 g</td><td class="n">0,05 g</td></tr>
    <tr><td>– šećeri</td><td class="n">0 g</td><td class="n">0 g</td></tr>
    <tr><td>Proteini</td><td class="n">1,4 g</td><td class="n">0,03 g</td></tr>
    <tr><td>So</td><td class="n">0,315 g</td><td class="n">0,006 g</td></tr>
    <tr class="hl"><td>Biljna vlakna</td><td class="n">87,8 g</td><td class="n">1,7 g</td></tr>
   </tbody></table>
  </div>
  <div>
   <h3>Pakovanja</h3>
   <div class="packs" style="margin-top:12px">
    <div class="pack">{pic('pakovanje-50g','Beyond organski psilijum 50 g',"110px",300,600,600,600)}<div><b>50 g</b><span class="price">430 RSD</span><a class="btn btn-o" href="{BUY50}" rel="noopener">Kupi na beyond.rs</a></div></div>
    <div class="pack">{pic('pakovanje-100g','Beyond organski psilijum 100 g',"110px",300,600,600,600)}<div><b>100 g</b><span class="price">765 RSD</span><a class="btn btn-o" href="{BUY100}" rel="noopener">Kupi na beyond.rs</a></div></div>
   </div>
  </div>
 </div>
</div></section>

<section class="alt" id="upotreba"><div class="wrap">
 <span class="kick">Upotreba</span>
 <h2>Koliko psilijuma i kako</h2>
 <p class="lede">Količinu rastvorite u 2 dl vode, soka ili čaja, ostavite nekoliko minuta da nabubri i popijte. Posle toga popijte još jednu čašu vode i pijte više tečnosti tokom dana.</p>
 <div class="dose">
  <div class="card"><svg viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="40" fill="#efe4cf"/><circle cx="30" cy="44" r="10" fill="#4f8a2b"/><circle cx="54" cy="44" r="10" fill="#4f8a2b"/></svg><div><b>2 kafene kašičice · 4 g</b>odrasli i adolescenti</div></div>
  <div class="card"><svg viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="40" fill="#efe4cf"/><circle cx="42" cy="44" r="10" fill="#8cbf5f"/></svg><div><b>1 kafena kašičica · 2 g</b>deca od 6 do 12 godina</div></div>
 </div>
 <p class="warn"><b>Važno:</b> uz psilijum uvek pijte dovoljno vode. Lekove uzimajte razmaknuto od psilijuma, a u trudnoći, dojenju i uz terapiju posavetujte se sa lekarom ili farmaceutom.</p>
</div></section>

<section id="recepti"><div class="wrap">
 <span class="kick">Recepti</span>
 <h2>Pet recepata sa psilijumom</h2>
 <p class="lede">Od hleba bez brašna do pudinga preko noći – svaki recept ima svoju stranicu sa sastojcima, koracima i savetima.</p>
 <div class="recipes">{cards}</div>
</div></section>

<section class="alt" id="video"><div class="wrap grid2">
 <div>
  <span class="kick">Video-recept</span>
  <h2>Hleb bez brašna sa psilijumom</h2>
  <p>Ovsene pahuljice, semenke i četiri kašike psilijuma – i hleb koji se ne mrvi. Pogledajte kako ga Beyond pravi korak po korak, a ceo recept je <a href="recepti/hleb-bez-brasna-sa-psilijumom/">ovde</a>.</p>
 </div>
 <div>
  <div class="video" id="vwrap">{pic('foto-hleb','Video-recept: hleb bez brašna sa psilijumom',"(max-width: 880px) 92vw, 560px",600,1200,1200,800)}<button type="button" id="vbtn" aria-label="Pusti video-recept"><span><i></i>Pusti video</span></button></div>
  <p class="vnote">Video se učitava sa YouTube-a tek kada kliknete.</p>
 </div>
</div></section>

<section id="recenzije"><div class="wrap">
 <span class="kick">Utisci</span>
 <h2>Šta kažu oni koji ga koriste</h2>
 <p class="lede">Ovde će stajati stvarne recenzije kupaca. Primeri ispod su ilustracija izgleda sekcije.</p>
 <div class="reviews">{revs}</div>
</div></section>

<section class="alt" id="pitanja"><div class="wrap">
 <span class="kick">Pitanja i odgovori</span>
 <h2>Česta pitanja o psilijumu</h2>
 <div class="faq">{faqs}</div>
</div></section>

<section><div class="cta">
 <h2>Probajte Beyond organski psilijum</h2>
 <p>Pakovanja od 50 g i 100 g u prodavnicama zdrave hrane, Mercatoru i onlajn.</p>
 <a class="btn btn-o" href="{BUY50}" rel="noopener">Kupi na beyond.rs</a>
</div></section>
</main>'''
    out=head('Psilijum (psyllium) – vlakna, upotreba i recepti | Psilijum.rs','Sve o psilijumu: 87,8 g vlakana na 100 g, kako se koristi, za keto i bezglutensko pečenje, 5 recepata sa psilijumom i video-recept.',SITE,'',ld)+body+foot('')
    (ROOT/'index.html').write_text(out,encoding='utf-8')

# ------------------------------------------------------------------ RECEPT
def recipe(r):
    url=f"{SITE}recepti/{r['slug']}/"; d='../../'
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"Recipe","name":r['naslov'],"description":r['opis'],"image":[f"{SITE}img/{r['cover']}-1200.webp"],
       "author":{"@type":"Organization","name":"Psilijum.rs"},"recipeYield":r['porcije'],"totalTime":r['ukupno'],
       "recipeCategory":r['tagovi'][0],"recipeCuisine":"domaća","keywords":", ".join(['psilijum']+r['tagovi']),
       "recipeIngredient":r['sastojci'],"recipeInstructions":[{"@type":"HowToStep","text":k} for k in r['koraci']]},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Psilijum.rs","item":SITE},{"@type":"ListItem","position":2,"name":"Recepti","item":SITE+"#recepti"},{"@type":"ListItem","position":3,"name":r['naslov'],"item":url}]}]}
    if r.get('video'):
        ld["@graph"][0]["video"]={"@type":"VideoObject","name":"Video-recept: "+r['naslov'],"embedUrl":f"https://www.youtube-nocookie.com/embed/{YT_ID}","thumbnailUrl":f"{SITE}img/{r['cover']}-1200.webp","description":r['opis']}
    others=''.join([f'''<a class="rc" href="{d}recepti/{o['slug']}/">{pic(o['cover'],o['naslov'],"(max-width: 700px) 92vw, 280px",600,1200,1200,800,depth=d)}<div><h3>{e(o['naslov'])}</h3><div class="tags">{''.join(f'<span>{e(t)}</span>' for t in o['tagovi'])}</div></div></a>''' for o in RECEPTI if o is not r][:3])
    video=f'''<div style="margin-top:26px"><h2 style="font-size:1.6rem">Video-recept</h2><div class="video" id="vwrap">{pic(r['cover'],'Video-recept: '+r['naslov'],"(max-width: 880px) 92vw, 640px",600,1200,1200,800,depth=d)}<button type="button" id="vbtn" aria-label="Pusti video-recept"><span><i></i>Pusti video</span></button></div><p class="vnote">Video se učitava sa YouTube-a tek kada kliknete.</p></div>''' if r.get('video') else ''
    body=f'''<main class="wrap">
<nav class="crumbs" aria-label="Putanja"><a href="{d}">Psilijum.rs</a> › <a href="{d}#recepti">Recepti</a> › {e(r['naslov'])}</nav>
<div class="rhead">
 <div>
  <div class="tags">{''.join(f'<span>{e(t)}</span>' for t in r['tagovi'])}</div>
  <h1 style="font-size:clamp(2.2rem,5vw,3.4rem);margin-top:12px">{e(r['naslov'])}</h1>
  <p class="lede">{e(r['opis'])}</p>
  <div class="meta"><div><small>Priprema</small><b>{e(r['priprema'])}</b></div><div><small>Pečenje</small><b>{e(r['pecenje'])}</b></div><div><small>Količina</small><b>{e(r['porcije'])}</b></div><div><small>Težina</small><b>{e(r['tezina'])}</b></div></div>
 </div>
 {pic(r['cover'],r['naslov'],"(max-width: 880px) 92vw, 540px",600,1200,1200,800,eager=True,depth=d)}
</div>
<div class="rbody">
 <aside class="card ing"><h2 style="font-size:1.6rem">Sastojci</h2><ul>{''.join(f'<li>{e(s)}</li>' for s in r['sastojci'])}</ul>
  <p class="src" style="margin-top:18px">Psilijum: <a href="{BUY50}" rel="noopener">Beyond organski psilijum</a> – 50 g / 100 g.</p></aside>
 <div class="how"><h2 style="font-size:1.6rem">Priprema</h2><ol>{''.join(f'<li>{e(k)}</li>' for k in r['koraci'])}</ol>
  <div class="tip"><b>Savet:</b> {e(r['savet'])}</div>
  <p class="src">{e(r['izvor'])}</p>{video}
 </div>
</div>
<h2 style="font-size:1.8rem">Još recepata sa psilijumom</h2>
<div class="recipes" style="margin-bottom:60px">{others}</div>
</main>'''
    out=head(f"{r['naslov']} – recept | Psilijum.rs",r['opis'],url,d,ld,og_img=f"img/{r['cover']}-1200.webp")+body+foot(d)
    p=ROOT/'recepti'/r['slug']; p.mkdir(parents=True,exist_ok=True); (p/'index.html').write_text(out,encoding='utf-8')

def sitemap():
    urls=[SITE]+[f"{SITE}recepti/{r['slug']}/" for r in RECEPTI]
    (ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
    (ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+SITE+'sitemap.xml\n')

if __name__=='__main__':
    index(); [recipe(r) for r in RECEPTI]; sitemap(); print('gotovo:',1+len(RECEPTI),'stranica')
