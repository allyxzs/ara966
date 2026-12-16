"""Página do ARA 966: gravador de campo na mata, microfone parabólico.

Objeto único: caixa de gravador de fita com carretéis, VU de agulha e
etiquetas de papel, ao lado da parábola apontada para a copa; abaixo, o
espectrograma em papel milimetrado. Sem CDN, sem rede externa.
"""

PAGINA_HTML = """<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 966 — Bioacústica · gravador de campo</title>
<style>
*{box-sizing:border-box}body{margin:0;font-family:Georgia,serif;color:#2b2118;
background:#24382a;background-image:repeating-linear-gradient(93deg,#24382a 0 46px,#1f3124 46px 92px)}
header{padding:18px 26px 4px;color:#efe6cd}h1{margin:0;font-size:30px;letter-spacing:.5px}
.sub{color:#c9d4ae;font-style:italic;margin-top:2px}
.aviso{margin:12px 26px;padding:9px 14px;background:#f3ecd9;border-left:6px solid #b3542e;
border-radius:3px;font-size:14px;max-width:1180px}
main{display:grid;grid-template-columns:400px 1fr;gap:20px;padding:8px 26px 30px;max-width:1240px}
@media(max-width:900px){main{grid-template-columns:1fr}}
/* ---- o gravador de campo ---- */
.gravador{background:linear-gradient(160deg,#5d4630,#43301f);border:3px solid #2c1f13;
border-radius:14px;padding:16px;box-shadow:0 14px 30px rgba(0,0,0,.5);color:#efe6cd}
.placa{background:#e9dfc4;color:#43301f;border-radius:4px;padding:7px 10px;text-align:center;
font-variant:small-caps;letter-spacing:2px;border:1px solid #a98f5f}
.parabola{display:block;margin:6px auto 0}
.carreteis{display:flex;justify-content:space-around;margin:8px 0}
.carretel{width:104px;height:104px;border-radius:50%;background:#241a10;border:5px solid #8a6b42;
position:relative;animation:gira 7s linear infinite}
.carretel::before,.carretel::after{content:"";position:absolute;inset:14px;border-radius:50%;
border:9px dotted #c8a869}
.carretel::after{inset:38px;background:#e9dfc4;border:3px solid #8a6b42}
@keyframes gira{to{transform:rotate(360deg)}}
.vu{background:#f6efdb;border-radius:6px;padding:6px 10px;color:#43301f;text-align:center}
.vu .agulha{display:block;height:4px;background:#8c2f1b;transform-origin:left center;
transition:transform .5s}
label{display:block;font-size:13px;margin:12px 0 3px;color:#e6d9b8}
input[type=range]{width:100%;accent-color:#d99a3d}
button{margin-top:14px;width:100%;padding:12px;font-family:inherit;font-size:16px;cursor:pointer;
background:#b3542e;color:#fff7e6;border:2px solid #7c3519;border-radius:8px}
button:hover{background:#c4633a}
.leds{display:flex;gap:8px;justify-content:center;margin-top:10px;font-size:11px;color:#c9d4ae}
.led{width:11px;height:11px;border-radius:50%;background:#5a6b4a;display:inline-block;vertical-align:-1px}
.led.on{background:#ffb347;box-shadow:0 0 8px #ffb347}
/* ---- papel milimetrado do espectrograma ---- */
.papel{background:#f3ecd9;border-radius:6px;padding:18px 20px;
background-image:linear-gradient(#e2d5b4 1px,transparent 1px),linear-gradient(90deg,#e2d5b4 1px,transparent 1px);
background-size:22px 22px;box-shadow:0 14px 30px rgba(0,0,0,.45)}
.papel h2{margin:0 0 4px;color:#2e4630;font-size:21px}
canvas{width:100%;height:auto;display:block;background:#efe7cf;border:1px solid #a98f5f}
.resumo{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0}
.etiqueta{background:#fffaf0;border:1px solid #c9b586;border-top:5px solid #7a8c4f;border-radius:3px;
padding:8px 12px;min-width:118px;transform:rotate(-.6deg)}
.etiqueta b{display:block;font-size:21px;color:#2e4630}.etiqueta span{font-size:12px;color:#6b5a3e}
table{border-collapse:collapse;width:100%;font-size:14px;background:rgba(255,250,240,.75)}
td,th{border-bottom:1px solid #d8c69c;padding:6px 8px;text-align:left}
th{font-variant:small-caps;letter-spacing:1px;color:#5d4630}
footer{color:#aebf96;font-size:13px;padding:0 26px 24px}
</style></head><body>
<header><h1>ARA 966 · Bioacústica</h1>
<div class="sub">gravador de campo na mata — sons da natureza monitorados e interpretados</div></header>
<p class="aviso"><strong>Simulação rotulada:</strong> a paisagem sonora é procedural e as
espécies são fictícias. Nada é gravado; os índices acústicos são de brinquedo, para
aprender o método de detecção — não identificam sons reais.</p>
<main>
<section class="gravador" aria-label="Gravador de campo">
<div class="placa">Gravador de campo · fita 966</div>
<svg class="parabola" width="250" height="150" viewBox="0 0 250 150" role="img"
aria-label="Microfone parabólico apontado para a copa das árvores">
<path d="M30 140 Q60 60 40 20 M220 140 Q195 55 215 15" stroke="#7a8c4f" stroke-width="7" fill="none"/>
<circle cx="42" cy="26" r="24" fill="#46603c"/><circle cx="214" cy="22" r="27" fill="#3c5636"/>
<circle cx="128" cy="14" r="20" fill="#52704a"/>
<path d="M70 128 A62 62 0 0 1 186 62 L128 104 Z" fill="#d8cfb2" stroke="#8a6b42" stroke-width="3"/>
<path d="M84 118 A48 48 0 0 1 172 70" fill="none" stroke="#a98f5f" stroke-width="2"/>
<line x1="128" y1="104" x2="160" y2="76" stroke="#43301f" stroke-width="4"/>
<circle cx="163" cy="73" r="8" fill="#2b2118"/><rect x="118" y="102" width="9" height="42" fill="#43301f"/>
<path d="M196 44 q10 -8 20 0 M204 58 q8 -6 16 0" stroke="#d99a3d" stroke-width="3" fill="none"/>
</svg>
<div class="carreteis"><div class="carretel"></div><div class="carretel"></div></div>
<div class="vu">nível da mata<span class="agulha" id="agulha"></span>
<span id="vutxt">—</span></div>
<label>Limiar do detector <b id="vlimiar">0,62</b>
<input id="limiar" type="range" min="0.3" max="0.95" step="0.01" value="0.62"></label>
<label>Chuva (chiado agudo) <b id="vchuva">0,25</b>
<input id="chuva" type="range" min="0" max="1" step="0.05" value="0.25"></label>
<label>Vento (ronco grave) <b id="vvento">0,15</b>
<input id="vento" type="range" min="0" max="1" step="0.05" value="0.15"></label>
<button id="ouvir">▶ Ouvir a mata simulada</button>
<div class="leds"><span><span class="led on"></span> REC</span>
<span><span class="led" id="ledchuva"></span> chuva</span>
<span><span class="led" id="ledvento"></span> vento</span></div>
</section>
<section class="papel" aria-label="Espectrograma">
<h2>Espectrograma — tempo × frequência</h2>
<p style="margin:0 0 10px;color:#6b5a3e">Círculo vermelho: evento plantado (fictício).
Célula escura acima do limiar vira detecção do detector de brinquedo.</p>
<canvas id="esp" width="760" height="330"></canvas>
<div class="resumo" id="resumo"></div>
<table><thead><tr><th>Espécie fictícia</th><th>Banda</th><th>Plantados</th><th>Detectados</th></tr></thead>
<tbody id="especies"></tbody></table>
</section>
</main>
<footer>Local e privado: só 127.0.0.1:9660, sem rede externa, sem telemetria.
API: <code>GET /api/health</code> · <code>GET /api/demo</code> · <code>POST /api/analisar</code></footer>
<script>
const $=id=>document.getElementById(id);
const fmt=v=>v.toFixed(2).replace(".",",");
for(const k of["limiar","chuva","vento"])$(k).addEventListener("input",()=>{
 $("v"+k).textContent=fmt(+$(k).value);
 $("ledchuva").className="led"+(+$("chuva").value>0.4?" on":"");
 $("ledvento").className="led"+(+$("vento").value>0.4?" on":"");});
function cor(v){return v<0.35?`rgb(${232-60*v/0.35|0},${220-70*v/0.35|0},${178-90*v/0.35|0})`
 :`rgb(${172-140*(v-.35)/.65|0},${150-60*(v-.35)/.65|0},${88-40*(v-.35)/.65|0})`}
function desenhar(r){
 const c=$("esp"),x=c.getContext("2d"),dur=r.grade.length,nb=r.bandas_hz.length;
 const mx=52,my=10,gw=c.width-mx-14,gh=c.height-my-30,cw=gw/dur,ch=gh/nb;
 x.fillStyle="#efe7cf";x.fillRect(0,0,c.width,c.height);
 x.font="11px Georgia";x.fillStyle="#4a3d28";x.textAlign="right";
 r.bandas_hz.forEach((hz,b)=>{const y=my+(nb-1-b)*ch;
  x.fillText(hz,mx-6,y+ch/2+4);
  for(let t=0;t<dur;t++){x.fillStyle=cor(r.grade[t][b]);
   x.fillRect(mx+t*cw,y,cw+0.6,ch-1);}});
 x.strokeStyle="#8c2f1b";x.lineWidth=1.6;
 for(const e of r.eventos_plantados){x.beginPath();
  x.arc(mx+(e.t_s+.5)*cw,my+(nb-1-e.banda)*ch+ch/2,3.4,0,7);x.stroke();}
 x.fillStyle="#4a3d28";x.textAlign="center";
 for(let t=0;t<=dur;t+=10)x.fillText(t+"s",mx+t*cw,my+gh+18);
 const s=r.resumo;
 $("resumo").innerHTML=[["plantados",s.plantados],["detecções",s.deteccoes],
  ["precisão",fmt(s.precisao)],["revocação",fmt(s.revocacao)],
  ["falsos alarmes",s.falsos_alarmes],["ACI brinquedo",fmt(s.aci_brinquedo)],
  ["ADI brinquedo",fmt(s.adi_brinquedo)],["BI brinquedo",fmt(s.bi_brinquedo)]]
  .map(([k,v])=>`<div class="etiqueta"><b>${v}</b><span>${k}</span></div>`).join("");
 $("especies").innerHTML=r.por_especie.map(e=>
  `<tr><td>${e.especie}</td><td>${e.hz} Hz</td><td>${e.plantados}</td><td>${e.detectados}</td></tr>`).join("");
 const nivel=Math.min(1,s.deteccoes/Math.max(1,s.plantados));
 $("agulha").style.transform=`rotate(${-8+nivel*16}deg) scaleX(${0.25+nivel*0.75})`;
 $("vutxt").textContent=`${s.acertos} acertos · ${s.perdidos} perdidos na mata simulada`;
}
async function ouvir(){
 const corpo={limiar:+$("limiar").value,chuva:+$("chuva").value,vento:+$("vento").value};
 const r=await fetch("/api/analisar",{method:"POST",headers:{"Content-Type":"application/json"},
  body:JSON.stringify(corpo)});
 desenhar(await r.json());
}
$("ouvir").addEventListener("click",ouvir);
fetch("/api/demo").then(r=>r.json()).then(desenhar);
</script></body></html>
"""
