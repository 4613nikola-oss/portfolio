import json,html
D=json.load(open('data.json'))
D['banka']['sk'][0]=['Klientský servis','komunikace s klienty · vysvětlení bez odborných slov · diskrétnost a ochrana údajů · kontrola údajů dvakrát']
F={
'kanc':('Administrativa · Back-office',['Mám praxi s fakturací, zpracováním požadavků v interním systému a s vyřizováním reklamací. Jsem pečlivá a trpělivá, to mě naučila už umělecká škola, kde jsem restaurovala kámen.','Jsem kolegyně, na kterou se dá spolehnout: termíny hlídám, dokumenty mám v pořádku a co převezmu, dotáhnu. Ráda zjednoduším rutinu, tabulky a formuláře umím zautomatizovat.'],['Spolehlivost','Pořádek v dokumentech','Excel a automatizace','Diskrétnost']),
'eshop':('Zákaznická péče · E-shop',['Tři roky jsem pracovala v zákaznické podpoře e-shopu: reklamace, vratky, fakturace a komunikace e-mailem i po telefonu. Potom jsem vedla vlastní e-shop na Shoptetu a teď stavím další na Shopify.','Zákazník u mě nečeká na odpověď do zítřka. Umím uklidnit naštvaného člověka, vyřešit reklamaci podle pravidel a přitom ho neztratit.'],['Rychlá a vlídná komunikace','Reklamace a vratky','Shoptet a Shopify','Klid pod tlakem']),
'banka':('Banka · Klientský servis',['Pracuji přesně a diskrétně. Mám praxi s fakturací, kontrolou údajů v interním systému a komunikací s klienty. Na webu finančního poradce jsem se naučila vysvětlit složité věci jednoduše.','Klient u mě dostane klidné vysvětlení bez odborných slov a jistotu, že jeho údaje jsou v pořádku. Čísla si kontroluju dvakrát a citlivé informace držím v bezpečí.'],['Přesnost','Diskrétnost','Klidná komunikace','Excel a přehledy']),
'tester':('Junior tester softwaru (QA) · Web a e-shop',['Baví mě hledat, kde věci nefungují, a popsat to tak, aby to šlo rychle opravit. Z let v zákaznické podpoře e-shopu vím, jak chyby vypadají z pohledu zákazníka.','Najdu chybu, kterou ostatní přehlédnou, a popíšu ji tak, aby ji vývojář zopakoval napoprvé. Připravuji se na certifikaci ISTQB CTFL 4.0.'],['Pečlivost na detail','Jasný bug report','Uživatelský pohled','Jira a ISTQB'])}
TOOLS={'kanc':['Excel','Google Sheets','Word','Outlook','PowerPoint','Teams','OneDrive','Notion','Make','Jira','Shoptet','Shopify','Figma','Canva'],
'banka':['Excel','Google Sheets','Word','Outlook','PowerPoint','Teams','OneDrive','Notion','Make','Jira','Figma'],
'eshop':['Shopify','Shoptet','Google Sheets','Excel','Make','Calendly','TidyCal','Outlook','Teams','Notion','Figma','Framer','Procreate'],
'tester':['Jira','Chrome DevTools','GitHub','Git','VS Code','Cursor','HTML','CSS','JavaScript','Excel','Google Sheets','Figma','Framer','Claude']}
LANG=['Čeština: rodilá mluvčí','Angličtina: B1/B2 · domluvím se, rozumím a přečtu i delší text']
fonts=''
for w in ['400','600','700','800']:
  fonts+="@font-face{font-family:M;font-weight:%s;src:url(manrope-latin-ext-%s-normal.woff2)}@font-face{font-family:M;font-weight:%s;src:url(manrope-latin-%s-normal.woff2)}"%(w,w,w,w)
for w in ['600','700']:
  fonts+="@font-face{font-family:Fr;font-weight:%s;src:url(fraunces-latin-ext-%s-normal.woff2)}@font-face{font-family:Fr;font-weight:%s;src:url(fraunces-latin-%s-normal.woff2)}@font-face{font-family:Fr;font-style:italic;font-weight:%s;src:url(fraunces-latin-%s-italic.woff2)}"%(w,w,w,w,w,w)
e=html.escape
def build(k):
  d=D[k]; role,about,chk=F[k]
  css=fonts+"""
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:400 10pt/1.5 M,sans-serif;color:#3a3a38;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{width:210mm;min-height:297mm;padding:14mm 15mm 12mm;position:relative;page-break-after:always;overflow:hidden}
.pg::before{content:"";position:absolute;left:0;top:0;bottom:0;width:6mm;background:linear-gradient(#7a4152,#9a4f62)}
.hd{display:grid;grid-template-columns:30mm 1fr auto;gap:7mm;align-items:center;padding-bottom:6mm;border-bottom:1.5px solid #ece3f6}
.hd img{width:30mm;height:30mm;border-radius:50%;object-fit:cover;border:3px solid #c8b4e6}
h1{font:700 26pt/1.05 Fr,serif;color:#26241f;margin:0}
.role{display:inline-block;margin-top:3mm;font:700 10.5pt M;color:#fff;background:#7a4152;padding:1.6mm 4mm;border-radius:99px}
.ct{text-align:right;font:600 8.8pt/1.75 M;color:#444441}.ct b{color:#7a4152}
h2{font:800 8.5pt M;letter-spacing:.16em;text-transform:uppercase;color:#7a4152;margin:6.5mm 0 3mm;display:flex;align-items:center;gap:3mm}
h2::after{content:"";flex:1;height:1px;background:#ece3f6}
.ab p{margin:0 0 2mm}.ab p:first-child{font-weight:600;color:#26241f}
.chk{display:flex;flex-wrap:wrap;gap:2mm;margin-top:3mm}.chk span{background:#f3ecfb;border:1px solid #ddd0f2;color:#4b3a63;font:700 8.6pt M;padding:1.3mm 3.2mm;border-radius:99px}
.chk span::before{content:"✓ ";color:#7a4152}
.sk{display:grid;grid-template-columns:1fr 1fr;gap:3.5mm 7mm}.sk div{border-left:3px solid #c8b4e6;padding-left:3.5mm}.sk b{display:block;font:700 italic 11.5pt Fr;color:#7a4152}.sk span{font-size:9.2pt}
.tl{display:flex;flex-wrap:wrap;gap:1.6mm}.tl span{border:1px solid #c6c0b4;border-radius:99px;padding:.8mm 3mm;font:600 8.5pt M;color:#444441;background:#f8f6f2}
.it{display:grid;grid-template-columns:25mm 1fr;gap:4mm;padding:2.6mm 0;border-bottom:1px dashed #e6e0d6}.it:last-child{border-bottom:0}
.yr{font:800 8.4pt M;color:#7a4152;background:#f6eef1;border-radius:99px;padding:.8mm 2.6mm;align-self:start;text-align:center}
.it b{display:block;font:700 10.2pt M;color:#26241f}.it span{font-size:9.2pt;color:#5a5751}
.two{display:grid;grid-template-columns:1fr 1fr;gap:7mm}
.lg div,.zj div{padding:1.6mm 0;font-size:9.3pt}.lg b,.zj b{color:#26241f}
.ft{position:absolute;left:15mm;right:15mm;bottom:9mm;display:flex;justify-content:space-between;font:600 7.8pt M;color:#9a948a}
"""
  wk=''.join('<div class="it"><div class="yr">%s</div><div><b>%s</b><span>%s</span></div></div>'%(e(a or '·'),e(b),e(c)) for a,b,c in d['wk'])
  ed=''.join('<div class="it"><div class="yr">%s</div><div><b>%s</b><span>%s</span></div></div>'%(e(a or 'kurz'),e(b),e(c)) for a,b,c in d['ed'])
  sk=''.join('<div><b>%s</b><span>%s</span></div>'%(e(a),e(b)) for a,b in d['sk'])
  lang=''.join('<div><b>%s</b>%s</div>'%(e(x.split(':')[0]+':'),e(x.split(':',1)[1])) for x in LANG)
  zj=''.join('<div><b>%s:</b> %s</div>'%(e(a),e(b)) for a,b in d['zaj'])
  hd='<div class="hd"><img src="face.jpg" alt=""><div><h1>Nikola Palusková</h1><span class="role">%s</span></div><div class="ct"><b>Praha 8</b><br>+420 722 688 004<br>nikola.paluskova@seznam.cz<br>linkedin.com/in/nikola-palu-59a353363</div></div>'%e(role)
  p1='<div class="pg">'+hd+'<h2>O mně</h2><div class="ab">'+''.join('<p>%s</p>'%e(x) for x in about)+'<div class="chk">'+''.join('<span>%s</span>'%e(c) for c in chk)+'</div></div><h2>Dovednosti</h2><div class="sk">'+sk+'</div><h2>Nástroje</h2><div class="tl">'+''.join('<span>%s</span>'%e(t) for t in TOOLS[k])+'</div><h2>Pracovní zkušenosti</h2>'+wk+'<div class="ft"><span>Nikola Palusková · životopis</span><span>1 / 2</span></div></div>'
  p2='<div class="pg"><h2 style="margin-top:0">Vzdělání a kurzy</h2>'+ed+'<div class="two" style="margin-top:2mm"><div><h2>Jazyky</h2><div class="lg">'+lang+'</div></div><div><h2>Zájmy</h2><div class="zj">'+zj+'</div></div></div><div class="ft"><span>Nikola Palusková · životopis</span><span>2 / 2</span></div></div>'
  open('cv_%s.html'%k,'w',encoding='utf8').write('<!doctype html><html lang="cs"><head><meta charset="utf-8"><style>'+css+'</style></head><body>'+p1+p2+'</body></html>')
for k in F: build(k)
