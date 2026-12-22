<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>BRAWLIDOSKI</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900;1000&display=swap');

:root{
  --bg:#10142b;--panel:#1b2142;--panel2:#252d55;
  --yellow:#ffcf32;--orange:#ff8b28;--blue:#39bfff;
  --green:#51df91;--red:#ff5b70;--text:#fff;--muted:#aab3d4;
}
*{box-sizing:border-box}
body{
  margin:0;background:radial-gradient(circle at 15% 5%,#303b79 0,transparent 30%),
  radial-gradient(circle at 90% 30%,#40275f 0,transparent 28%),var(--bg);
  color:var(--text);font-family:'Nunito',sans-serif;min-height:100vh
}
button,input,select{font:inherit}
button{cursor:pointer}
header{
  height:76px;padding:0 6%;display:flex;align-items:center;justify-content:space-between;
  background:#111630ed;border-bottom:2px solid #ffffff12;position:sticky;top:0;
  z-index:20;backdrop-filter:blur(14px)
}
.logo{font-size:25px;font-weight:1000;color:var(--yellow);text-shadow:0 3px 0 #a95b13;letter-spacing:1px}
.logo span{color:white}
nav{display:flex;gap:10px;align-items:center}
.nav-btn{border:0;background:transparent;color:#dce3ff;padding:11px 15px;border-radius:12px;font-weight:900}
.nav-btn:hover,.nav-btn.active{background:#ffffff16;color:var(--yellow)}
main{max-width:1250px;margin:auto;padding:35px 22px 70px}
.page{display:none}.page.active{display:block}
.hero{
  min-height:270px;padding:38px;border-radius:28px;
  background:linear-gradient(120deg,#ff9b27,#ffce38 55%,#ff7b32);
  color:#382044;position:relative;overflow:hidden;box-shadow:0 12px 0 #a34b21
}
.hero:after{content:"★";position:absolute;right:50px;top:-65px;font-size:280px;color:#ffffff22;transform:rotate(15deg)}
.hero h1{font-size:clamp(36px,6vw,65px);line-height:1;margin:0 0 14px;font-weight:1000}
.hero p{font-size:18px;font-weight:800;max-width:570px}
.hero-tag{display:inline-block;background:#37234b;color:white;padding:8px 15px;border-radius:30px;font-size:12px;font-weight:1000}
.section-title{font-size:27px;font-weight:1000;margin:35px 0 17px}
.section-title span{color:var(--yellow)}
.panel{background:linear-gradient(145deg,var(--panel),#171d39);border:1px solid #ffffff14;border-radius:22px;padding:23px;box-shadow:0 9px 25px #0002}
.search-row{display:flex;gap:10px;flex-wrap:wrap}
input,select{background:#101630;color:white;border:2px solid #39436e;border-radius:13px;padding:13px 15px;outline:none;min-width:0}
input:focus,select:focus{border-color:var(--yellow)}
.search-input{flex:1;min-width:220px}
.primary{border:0;color:#35203e;background:linear-gradient(#ffe36a,#ffb92d);border-radius:13px;padding:13px 22px;font-weight:1000;box-shadow:0 4px 0 #a9651c}
.primary:hover{filter:brightness(1.08);transform:translateY(-1px)}
.secondary{border:1px solid #ffffff20;background:#ffffff12;color:white;border-radius:12px;padding:11px 16px;font-weight:900}
.secondary:hover{background:#ffffff22}
.grid-3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.feature{padding:20px;border-radius:18px;background:linear-gradient(145deg,#29345f,#1a2143);border:1px solid #ffffff15}
.feature .emoji{font-size:32px}.feature h3{margin:8px 0 4px;font-size:19px}
.feature p{margin:0;color:var(--muted);font-weight:700}
.toolbar{display:flex;gap:10px;flex-wrap:wrap;align-items:center}
.toolbar select{flex:1;min-width:150px}
.letters{display:flex;gap:6px;flex-wrap:wrap;margin:15px 0}
.letter{width:34px;height:34px;border:0;border-radius:9px;color:#dce4ff;background:#30395f;font-weight:1000}
.letter.active{background:var(--yellow);color:#34203c}
.country-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(145px,1fr));gap:8px;margin-top:12px}
.country{border:1px solid #ffffff16;border-radius:10px;padding:10px;background:#ffffff08;color:white;text-align:left;font-weight:800}
.country:hover,.country.selected{background:#ffcf3225;border-color:var(--yellow)}
.ranking-list{display:flex;flex-direction:column;gap:9px;margin-top:18px}
.rank-row{display:grid;grid-template-columns:48px 1fr auto;align-items:center;gap:12px;padding:13px;background:#ffffff09;border:1px solid #ffffff12;border-radius:14px}
.rank-number{width:38px;height:38px;border-radius:12px;display:grid;place-items:center;background:#30395f;font-weight:1000}
.rank-row:nth-child(1) .rank-number{background:#ffcf32;color:#38213c}
.rank-row:nth-child(2) .rank-number{background:#c9d5e8;color:#202744}
.rank-row:nth-child(3) .rank-number{background:#c98254;color:#271c2d}
.rank-name{font-weight:1000}.rank-sub{font-size:12px;color:var(--muted);font-weight:800}
.rank-value{font-weight:1000;color:var(--yellow)}
.player-open{border:0;background:transparent;color:inherit;text-align:left;display:flex;align-items:center;gap:12px;min-width:0}
.player-open:hover .rank-name{color:var(--yellow)}
.avatar{width:43px;height:43px;border-radius:13px;display:grid;place-items:center;background:#394575;font-size:21px;flex-shrink:0}
.status{color:var(--muted);font-weight:800;padding:18px 4px}
.profile-top{background:linear-gradient(120deg,#293b78,#452b70,#a04b64);border-radius:24px;padding:25px;margin-bottom:18px;border:1px solid #ffffff20}
.profile-head{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.profile-avatar{width:82px;height:82px;border-radius:22px;background:#ffcf32;color:#3b2541;display:grid;place-items:center;font-size:38px;font-weight:1000}
.profile-name{font-size:30px;font-weight:1000}.profile-tag{color:#d5ddff;font-weight:800}
.profile-actions{margin-left:auto}
.stat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:22px}
.stat{background:#10163080;border:1px solid #ffffff16;padding:15px;border-radius:15px}
.stat-label{font-size:12px;color:#c5cdec;font-weight:900}
.stat-value{font-size:25px;font-weight:1000;color:var(--yellow);margin-top:4px}

/* RANKED */
.ranked-panel{margin-top:18px;padding:22px;border-radius:20px;background:linear-gradient(130deg,#252d55,#171d39);border:1px solid #ffcf3240}
.ranked-heading{display:flex;align-items:center;gap:18px;flex-wrap:wrap;margin-bottom:18px}
.ranked-badge{width:105px;height:105px;object-fit:contain;filter:drop-shadow(0 5px 8px #0008)}
.ranked-title{font-size:25px;font-weight:1000;color:var(--yellow)}
.ranked-elo{font-size:36px;font-weight:1000;color:white}
.ranked-elo-label{color:var(--muted);font-size:12px;font-weight:900}
.ranked-records{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
.ranked-record{background:#101630a8;border:1px solid #ffffff15;padding:15px;border-radius:14px}
.ranked-record-label{color:var(--muted);font-size:12px;font-weight:900}
.ranked-record-value{color:var(--yellow);font-size:20px;font-weight:1000;margin-top:5px}
.ranked-no-data{color:var(--muted);font-weight:800;padding:12px 0}
.ranked-comparison{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:15px;margin-bottom:18px}
.ranked-card{background:#101630a8;border:1px solid #ffffff18;border-radius:17px;padding:18px;display:flex;align-items:center;gap:14px;min-width:0}
.ranked-card .ranked-badge{width:85px;height:85px;flex-shrink:0}
.ranked-card-title{color:var(--muted);font-size:12px;font-weight:1000}
.ranked-card-name{color:var(--yellow);font-size:22px;font-weight:1000;overflow-wrap:anywhere}

/* PESTAÑAS Y BRAWLERS */
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin:18px 0}
.tab{border:0;border-radius:12px;padding:12px 18px;background:#30395f;color:white;font-weight:1000}
.tab.active{background:var(--yellow);color:#38203d}
.tab-content{display:none}.tab-content.active{display:block}
.brawler-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.brawler-card{
  width:100%;color:white;font-family:inherit;cursor:pointer;
  background:linear-gradient(145deg,#303c70,#1c2347);
  border:1px solid #ffffff16;border-radius:17px;padding:12px;
  text-align:center;overflow:hidden;transition:transform .18s,border-color .18s
}
.brawler-card:hover{transform:translateY(-5px);border-color:var(--yellow)}
.brawler-card img{width:100%;height:125px;object-fit:contain;filter:drop-shadow(0 5px 5px #0006)}
.brawler-card h4{margin:6px 0 3px;font-size:15px}
.brawler-card p{margin:0;color:var(--yellow);font-weight:900;font-size:13px}
.prestige-mini{display:inline-block;margin-top:7px;padding:4px 9px;border-radius:20px;background:#ffcf3220;color:var(--yellow);font-size:11px;font-weight:1000}
.prestige-badge{display:inline-block;background:linear-gradient(120deg,#ffcf32,#ff8b28);color:#38203d;border-radius:20px;padding:5px 11px;font-size:12px;font-weight:1000}
.stat-detail-grid{display:grid;grid-template-columns:repeat(2,1fr);gap:10px}
.detail{background:#ffffff09;padding:15px;border-radius:13px;display:flex;justify-content:space-between;gap:10px;font-weight:900}
.detail span:last-child{color:var(--yellow)}
.battle{display:flex;justify-content:space-between;gap:12px;align-items:center;padding:14px;margin-bottom:9px;background:#ffffff09;border-radius:13px}
.battle-result{font-weight:1000}.win{color:var(--green)}.loss{color:var(--red)}
.small{font-size:12px;color:var(--muted);font-weight:800}
.empty{text-align:center;padding:35px 15px;color:var(--muted);font-weight:900;background:#ffffff08;border-radius:15px}
footer{text-align:center;color:#8792ba;padding:30px;font-size:12px;font-weight:800}
.hidden{display:none!important}

/* NUEVA PANTALLA DEL BRAWLER */
.brawler-detail-hero{
  background:linear-gradient(130deg,#293b78,#452b70,#a04b64);
  border:1px solid #ffffff20;border-radius:25px;padding:25px;margin-top:18px
}
.brawler-detail-main{display:grid;grid-template-columns:minmax(180px,300px) 1fr;gap:25px;align-items:center}
.brawler-detail-art{width:100%;max-height:310px;object-fit:contain;filter:drop-shadow(0 10px 12px #0008)}
.brawler-detail-name{font-size:clamp(30px,5vw,48px);font-weight:1000}
.brawler-detail-section{margin-top:20px}
.brawler-detail-section h3{color:var(--yellow)}
.brawler-detail-skin{display:flex;align-items:center;gap:20px;flex-wrap:wrap;background:#101630a8;border:1px solid #ffffff18;border-radius:18px;padding:18px;margin-top:20px}
.brawler-skin-image{width:150px;height:150px;object-fit:contain;filter:drop-shadow(0 8px 8px #0008)}
.brawler-detail-items{display:flex;flex-wrap:wrap;gap:9px}
.brawler-detail-item{background:#30395f;border:1px solid #ffffff15;padding:11px 15px;border-radius:12px;font-weight:900}
.brawler-ability{display:flex;align-items:center;gap:12px;background:#ffffff09;padding:10px;border-radius:12px}
.brawler-ability img{width:48px;height:48px;object-fit:contain}
.skin-unavailable{color:var(--muted);font-weight:800}

@media(max-width:750px){
  header{height:auto;min-height:70px;padding:12px 4%;gap:8px;flex-wrap:wrap}
  .logo{font-size:20px}nav{width:100%;overflow-x:auto}
  .nav-btn{white-space:nowrap;padding:9px}
  main{padding:22px 13px 50px}.hero{padding:25px;min-height:240px}
  .grid-3{grid-template-columns:1fr}
  .stat-grid{grid-template-columns:repeat(2,1fr)}
  .stat-detail-grid{grid-template-columns:1fr}
  .profile-name{font-size:24px}
  .rank-row{grid-template-columns:40px 1fr auto}
  .ranked-records,.ranked-comparison{grid-template-columns:1fr}
  .brawler-detail-main{grid-template-columns:1fr;text-align:center}
  .brawler-detail-art{max-height:230px}
}
</style>
</head>
<body>

<header>
  <div class="logo">⚡ BRAWL<span>IDOSKI</span></div>
  <nav>
    <button class="nav-btn active" data-page="home">Inicio</button>
    <button class="nav-btn" data-page="players">Jugadores</button>
    <button class="nav-btn" data-page="ranking">Top Mundial</button>
    <button class="nav-btn" data-page="shield">Brawl Shield</button>
  </nav>
</header>

<main>

<section id="home" class="page active">
  <div class="hero">
    <span class="hero-tag">LA COMUNIDAD BRAWL STARS</span>
    <h1>BRAWLIDOSKI</h1>
    <p>Explora jugadores, descubre estadísticas, consulta rankings mundiales y conoce a los mejores Brawlers.</p>
    <button class="primary" onclick="showPage('ranking')">EXPLORAR TOP MUNDIAL →</button>
  </div>

  <h2 class="section-title">¿QUÉ QUIERES <span>EXPLORAR?</span></h2>
  <div class="grid-3">
    <div class="feature"><div class="emoji">🌍</div><h3>Top Mundial</h3><p>Consulta los rankings disponibles por país y categoría.</p><button class="secondary" onclick="showPage('ranking')" style="margin-top:15px">Ver rankings</button></div>
    <div class="feature"><div class="emoji">👤</div><h3>Perfiles</h3><p>Busca jugadores y revisa sus estadísticas y Brawlers.</p><button class="secondary" onclick="showPage('players')" style="margin-top:15px">Buscar jugador</button></div>
    <div class="feature"><div class="emoji">🛡️</div><h3>Brawl Shield</h3><p>Información sobre análisis y revisión de actividad.</p><button class="secondary" onclick="showPage('shield')" style="margin-top:15px">Ver sección</button></div>
  </div>

  <h2 class="section-title">BUSCAR <span>JUGADOR</span></h2>
  <div class="panel">
    <div class="search-row">
      <input id="homeTag" class="search-input" placeholder="Introduce una etiqueta. Ejemplo: #ABC123">
      <button class="primary" onclick="searchPlayer('homeTag')">BUSCAR</button>
    </div>
    <div id="homeSearchStatus" class="status"></div>
  </div>
</section>

<section id="players" class="page">
  <h1 class="section-title">BUSCADOR DE <span>JUGADORES</span></h1>
  <div class="panel">
    <div class="search-row">
      <input id="playerTag" class="search-input" placeholder="Etiqueta del jugador: #ABC123">
      <button class="primary" onclick="searchPlayer('playerTag')">BUSCAR JUGADOR</button>
    </div>
    <div id="playerSearchStatus" class="status"></div>
  </div>
</section>

<section id="ranking" class="page">
  <h1 class="section-title">🌍 TOP <span>MUNDIAL</span></h1>
  <div class="panel">
    <div class="toolbar">
      <select id="rankType" onchange="loadRanking()">
        <option value="players">🏆 Jugadores</option>
        <option value="clubs">🛡️ Clubs</option>
        <option value="brawlers">⭐ Ranking de Brawlers</option>
      </select>
      <select id="rankBrawler" class="hidden" onchange="loadRanking()"><option value="">Selecciona un Brawler</option></select>
      <button class="primary" onclick="loadRanking()">ACTUALIZAR</button>
    </div>
    <h3 style="margin:22px 0 5px">Selecciona un país</h3>
    <div class="small">Elige una letra para filtrar los países o selecciona Mundial.</div>
    <div class="letters" id="letters"></div>
    <div class="toolbar">
      <input id="countrySearch" placeholder="Buscar país..." oninput="filterCountries()" style="flex:1">
      <button class="secondary" onclick="selectCountry('global','🌍 Mundial')">🌍 Mundial</button>
    </div>
    <div id="countryGrid" class="country-grid"></div>
    <div style="margin-top:15px" class="small">País seleccionado: <strong id="selectedCountryName">🌍 Mundial</strong></div>
  </div>
  <h2 class="section-title">CLASIFICACIÓN</h2>
  <div class="panel">
    <div id="rankingStatus" class="status">Selecciona una categoría para cargar el ranking.</div>
    <div id="rankingList" class="ranking-list"></div>
  </div>
</section>

<section id="profile" class="page">
  <button class="secondary" onclick="goBack()">← VOLVER</button>
  <div id="profileContent" style="margin-top:18px"><div class="empty">Cargando perfil...</div></div>
</section>

<!-- NUEVA PANTALLA COMPLETA DEL BRAWLER -->
<section id="brawlerDetail" class="page">
  <button class="secondary" onclick="showPage('profile')">← VOLVER AL PERFIL</button>
  <div id="brawlerDetailContent" style="margin-top:18px">
    <div class="empty">Selecciona un Brawler.</div>
  </div>
</section>

<section id="shield" class="page">
  <h1 class="section-title">🛡️ BRAWL <span>SHIELD</span></h1>
  <div class="panel">
    <h2>Protección y análisis de jugadores</h2>
    <p style="color:var(--muted);font-weight:800">
      Brawl Shield es una sección informativa para organizar futuras herramientas de análisis.
      Las estadísticas públicas no permiten confirmar por sí solas que una cuenta utiliza trampas.
    </p>
  </div>
  <div class="grid-3" style="margin-top:17px">
    <div class="feature"><div class="emoji">📊</div><h3>Análisis estadístico</h3><p>Consultar datos públicos del perfil.</p></div>
    <div class="feature"><div class="emoji">🔎</div><h3>Revisión de actividad</h3><p>Revisar la información disponible de partidas recientes.</p></div>
    <div class="feature"><div class="emoji">🚧</div><h3>Funciones futuras</h3><p>Las herramientas avanzadas todavía no están activas.</p></div>
  </div>
</section>

</main>
<footer>BRAWLIDOSKI · Comunidad Brawl Stars · Datos sujetos a disponibilidad de la API</footer>

<script>
const $=id=>document.getElementById(id);

let currentPage="home";
let previousPage="home";
let selectedCountry="global";
let selectedCountryName="🌍 Mundial";
let selectedLetter="A";
let currentPlayer=null;
let allBrawlers=[];
let selectedBrawler=null;

const countries=[
["AF","Afganistán"],["AL","Albania"],["DE","Alemania"],["AD","Andorra"],
["AO","Angola"],["AG","Antigua y Barbuda"],["SA","Arabia Saudí"],["DZ","Argelia"],
["AR","Argentina"],["AM","Armenia"],["AU","Australia"],["AT","Austria"],
["AZ","Azerbaiyán"],["BS","Bahamas"],["BD","Bangladés"],["BB","Barbados"],
["BH","Baréin"],["BE","Bélgica"],["BZ","Belice"],["BJ","Benín"],
["BY","Bielorrusia"],["BO","Bolivia"],["BA","Bosnia y Herzegovina"],["BW","Botsuana"],
["BR","Brasil"],["BN","Brunéi"],["BG","Bulgaria"],["BF","Burkina Faso"],
["BI","Burundi"],["BT","Bután"],["CV","Cabo Verde"],["KH","Camboya"],
["CM","Camerún"],["CA","Canadá"],["QA","Catar"],["TD","Chad"],
["CL","Chile"],["CN","China"],["CY","Chipre"],["CO","Colombia"],
["KM","Comoras"],["CG","Congo"],["KP","Corea del Norte"],["KR","Corea del Sur"],
["CR","Costa Rica"],["CI","Costa de Marfil"],["HR","Croacia"],["CU","Cuba"],
["DK","Dinamarca"],["DM","Dominica"],["EC","Ecuador"],["EG","Egipto"],
["SV","El Salvador"],["AE","Emiratos Árabes Unidos"],["ER","Eritrea"],["SK","Eslovaquia"],
["SI","Eslovenia"],["ES","España"],["US","Estados Unidos"],["EE","Estonia"],
["ET","Etiopía"],["PH","Filipinas"],["FI","Finlandia"],["FJ","Fiyi"],
["FR","Francia"],["GA","Gabón"],["GM","Gambia"],["GE","Georgia"],
["GH","Ghana"],["GD","Granada"],["GR","Grecia"],["GT","Guatemala"],
["GN","Guinea"],["GW","Guinea-Bisáu"],["GQ","Guinea Ecuatorial"],["GY","Guyana"],
["HT","Haití"],["HN","Honduras"],["HU","Hungría"],["IN","India"],
["ID","Indonesia"],["IQ","Irak"],["IR","Irán"],["IE","Irlanda"],
["IS","Islandia"],["IL","Israel"],["IT","Italia"],["JM","Jamaica"],
["JP","Japón"],["JO","Jordania"],["KZ","Kazajistán"],["KE","Kenia"],
["KG","Kirguistán"],["KI","Kiribati"],["KW","Kuwait"],["LA","Laos"],
["LS","Lesoto"],["LV","Letonia"],["LB","Líbano"],["LR","Liberia"],
["LY","Libia"],["LI","Liechtenstein"],["LT","Lituania"],["LU","Luxemburgo"],
["MK","Macedonia del Norte"],["MG","Madagascar"],["MY","Malasia"],["MW","Malaui"],
["MV","Maldivas"],["ML","Malí"],["MT","Malta"],["MA","Marruecos"],
["MU","Mauricio"],["MR","Mauritania"],["MX","México"],["FM","Micronesia"],
["MD","Moldavia"],["MC","Mónaco"],["MN","Mongolia"],["ME","Montenegro"],
["MZ","Mozambique"],["MM","Myanmar"],["NA","Namibia"],["NR","Nauru"],
["NP","Nepal"],["NI","Nicaragua"],["NE","Níger"],["NG","Nigeria"],
["NO","Noruega"],["NZ","Nueva Zelanda"],["OM","Omán"],["NL","Países Bajos"],
["PK","Pakistán"],["PW","Palaos"],["PA","Panamá"],["PG","Papúa Nueva Guinea"],
["PY","Paraguay"],["PE","Perú"],["PL","Polonia"],["PT","Portugal"],
["GB","Reino Unido"],["CF","República Centroafricana"],["CZ","República Checa"],
["DO","República Dominicana"],["RO","Rumanía"],["RU","Rusia"],["RW","Ruanda"],
["WS","Samoa"],["SM","San Marino"],["SN","Senegal"],["RS","Serbia"],
["SC","Seychelles"],["SL","Sierra Leona"],["SG","Singapur"],["SY","Siria"],
["SO","Somalia"],["LK","Sri Lanka"],["ZA","Sudáfrica"],["SD","Sudán"],
["SE","Suecia"],["CH","Suiza"],["SR","Surinam"],["TH","Tailandia"],
["TW","Taiwán"],["TZ","Tanzania"],["TJ","Tayikistán"],["TL","Timor Oriental"],
["TG","Togo"],["TO","Tonga"],["TT","Trinidad y Tobago"],["TN","Túnez"],
["TM","Turkmenistán"],["TR","Turquía"],["TV","Tuvalu"],["UA","Ucrania"],
["UG","Uganda"],["UY","Uruguay"],["UZ","Uzbekistán"],["VU","Vanuatu"],
["VA","Vaticano"],["VE","Venezuela"],["VN","Vietnam"],["YE","Yemen"],
["DJ","Yibuti"],["ZM","Zambia"],["ZW","Zimbabue"]
].sort((a,b)=>a[1].localeCompare(b[1],"es"));

function showPage(page){
  document.querySelectorAll(".page").forEach(p=>p.classList.remove("active"));
  $(page).classList.add("active");
  document.querySelectorAll(".nav-btn").forEach(b=>b.classList.toggle("active",b.dataset.page===page));
  currentPage=page;
  window.scrollTo({top:0,behavior:"smooth"});
}
document.querySelectorAll(".nav-btn").forEach(btn=>btn.addEventListener("click",()=>showPage(btn.dataset.page)));
function goBack(){showPage(previousPage)}

async function api(url){
  const response=await fetch(url);
  let data;
  try{data=await response.json()}catch{throw new Error("Respuesta inválida del servidor")}
  if(!response.ok||data.error)throw new Error(data.error||"Error al consultar los datos");
  return data;
}
function cleanTag(value){return value.trim().replace(/^#/,"").toUpperCase()}
async function searchPlayer(inputId){
  const tag=cleanTag($(inputId).value);
  const statusId=inputId==="homeTag"?"homeSearchStatus":"playerSearchStatus";
  if(!tag){$(statusId).textContent="Introduce una etiqueta de jugador.";return}
  $(statusId).textContent="Buscando jugador...";
  try{
    const player=await api("/api/player/"+encodeURIComponent(tag));
    openProfile(player);
  }catch(error){$(statusId).textContent="No se ha podido encontrar el jugador: "+error.message}
}
function openProfile(player){
  previousPage=currentPage==="profile"?previousPage:currentPage;
  currentPlayer=player;
  showPage("profile");
  renderProfile(player);
  loadBattlelog(player.tag);
}
function number(value){
  if(value===undefined||value===null||value==="")return "—";
  const parsed=Number(value);
  return Number.isFinite(parsed)?parsed.toLocaleString("es-ES"):escapeHTML(value);
}
function escapeHTML(value){
  return String(value??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
}

/* INSIGNIAS RANKED */
function getRankedBadge(rank){
  const value=String(rank||"").toUpperCase();
  const tiers=[
    ["PRO","pro"],["MASTERS","masters"],["LEGENDARY","legendary"],
    ["MYTHIC","mythic"],["DIAMOND","diamond"],["GOLD","gold"],
    ["SILVER","silver"],["BRONZE","bronze"]
  ];
  const found=tiers.find(([name])=>value.includes(name));
  if(!found)return null;
  return "https://cdn.brawlhub.gg/assets/player-icons/ranked-"+found[1]+"-26.webp";
}
function rankedDetail(label,value){
  const shown=value===undefined||value===null||value===""
    ?"No disponible":typeof value==="number"?number(value):String(value);
  return `<div class="detail"><span>${escapeHTML(label)}</span><span>${escapeHTML(shown)}</span></div>`;
}

/* PERFIL */
function renderProfile(p){
  const brawlers=p.brawlers||[];
  const rankedName=p.rankedRankName||p.ranked?.league||p.ranked?.rankName||p.ranked?.rank||"No disponible";
  const rankedElo=p.rankedElo;
  const seasonElo=p.highestSeasonRankedElo;
  const allTimeElo=p.highestAllTimeRankedElo;
  const maxRankName=p.highestAllTimeRankedRankName||p.highestAllTimeRankedRank||
    p.highestAllTimeRankName||p.ranked?.highestAllTimeRankedRankName||
    p.ranked?.highestAllTimeRank||"No disponible";

  function rankedCard(title,rank,elo,eloLabel){
    const badge=getRankedBadge(rank);
    return `<div class="ranked-card">
      ${badge?`<img class="ranked-badge" src="${badge}" alt="Insignia ${escapeHTML(rank)}" onerror="this.style.display='none'">`:
      `<div class="ranked-badge" style="display:grid;place-items:center;font-size:38px">🏆</div>`}
      <div>
        <div class="ranked-card-title">${title}</div>
        <div class="ranked-card-name">${escapeHTML(rank)}</div>
        <div class="ranked-elo-label">${eloLabel}</div>
        <div style="font-size:23px;font-weight:1000">${elo!==undefined&&elo!==null?number(elo):"—"}</div>
      </div>
    </div>`;
  }

  const rankedPanel=`<div class="ranked-panel">
    <h2 style="margin:0 0 17px;color:var(--yellow)">🏆 RANKED</h2>
    <div class="ranked-comparison">
      ${rankedCard("RANGO ACTUAL",rankedName,rankedElo,"ELO ACTUAL")}
      ${rankedCard("RANGO MÁXIMO HISTÓRICO",maxRankName,allTimeElo,"ELO MÁXIMO")}
    </div>
    <div class="ranked-records">
      <div class="ranked-record">
        <div class="ranked-record-label">🏆 MEJOR ELO DE TEMPORADA</div>
        <div class="ranked-record-value">${seasonElo!==undefined&&seasonElo!==null?number(seasonElo):"No disponible"}</div>
      </div>
    </div>
  </div>`;

  $("profileContent").innerHTML=`
    <div class="profile-top">
      <div class="profile-head">
        <div class="profile-avatar">👤</div>
        <div>
          <div class="profile-name">${escapeHTML(p.name||"Jugador")}</div>
          <div class="profile-tag">#${escapeHTML(p.tag||"")}</div>
          <div class="small">Nivel ${number(p.expLevel)} · ${escapeHTML(p.club?.name||"Sin club")}</div>
        </div>
        <div class="profile-actions"><button class="secondary" onclick="copyTag('${escapeHTML(p.tag||"")}')">COPIAR ETIQUETA</button></div>
      </div>
      <div class="stat-grid">
        <div class="stat"><div class="stat-label">TROFEOS</div><div class="stat-value">${number(p.trophies)}</div></div>
        <div class="stat"><div class="stat-label">RÉCORD</div><div class="stat-value">${number(p.highestTrophies)}</div></div>
        <div class="stat"><div class="stat-label">BRAWLERS</div><div class="stat-value">${number(brawlers.length)}</div></div>
        <div class="stat"><div class="stat-label">RANKED ELO</div><div class="stat-value" style="font-size:21px">${number(rankedElo)}</div></div>
      </div>
    </div>
    ${rankedPanel}
    <div class="tabs">
      <button class="tab active" data-tab="brawlersTab">⭐ Brawlers (${brawlers.length})</button>
      <button class="tab" data-tab="statsTab">📊 Estadísticas</button>
      <button class="tab" data-tab="battlesTab">⚔️ Partidas</button>
    </div>
    <div id="brawlersTab" class="tab-content active">
      <div class="brawler-grid">
        ${brawlers.length?brawlers.slice().sort((a,b)=>(b.trophies||0)-(a.trophies||0)).map(b=>{
          const prestige=Number(b.prestigeLevel);
          const prestigeAvailable=b.prestigeLevel!==undefined&&b.prestigeLevel!==null;
          return `<button type="button" class="brawler-card" onclick="openBrawlerDetail(${Number(b.id)})">
            <img src="https://cdn.brawlify.com/brawlers/borderless/${Number(b.id)}.png" alt="${escapeHTML(b.name)}" onerror="this.style.display='none'">
            <h4>${escapeHTML(b.name)}</h4>
            <p>🏆 ${number(b.trophies)} copas</p>
            ${prestigeAvailable&&prestige>0?`<span class="prestige-mini">PRESTIGIO ${number(prestige)}</span>`:
              `<span class="small">${prestigeAvailable?"Sin prestigio":"Prestigio no disponible"}</span>`}
            <div class="small">Récord: ${number(b.highestTrophies)}</div>
            <div class="small" style="margin-top:8px">VER BRAWLER →</div>
          </button>`;
        }).join(""):`<div class="empty">No hay Brawlers disponibles.</div>`}
      </div>
    </div>
    <div id="statsTab" class="tab-content">
      <h3>📊 Estadísticas generales</h3>
      <div class="stat-detail-grid">
        ${detail("Victorias 3 contra 3",p["3vs3Victories"])}
        ${detail("Victorias en solitario",p.soloVictories)}
        ${detail("Victorias en dúo",p.duoVictories)}
        ${detail("Experiencia",p.expPoints)}
        ${detail("Nivel de experiencia",p.expLevel)}
        ${detail("Trofeos actuales",p.trophies)}
        ${detail("Récord de trofeos",p.highestTrophies)}
        ${detail("Número de Brawlers",brawlers.length)}
        ${detail("Prestigio total",p.totalPrestigeLevel)}
      </div>
      <h3 style="margin-top:25px">🏆 Estadísticas Ranked</h3>
      <div class="stat-detail-grid">
        ${detail("ELO actual",rankedElo)}
        ${rankedDetail("Rango actual",rankedName)}
        ${rankedDetail("Rango máximo histórico",maxRankName)}
        ${detail("Mejor ELO de temporada",seasonElo)}
        ${detail("Mejor ELO histórico",allTimeElo)}
      </div>
    </div>
    <div id="battlesTab" class="tab-content"><div id="battleList" class="status">Cargando partidas recientes...</div></div>
  `;

  document.querySelectorAll(".tab").forEach(btn=>{
    btn.addEventListener("click",()=>{
      document.querySelectorAll(".tab").forEach(t=>t.classList.remove("active"));
      document.querySelectorAll(".tab-content").forEach(t=>t.classList.remove("active"));
      btn.classList.add("active");
      $(btn.dataset.tab).classList.add("active");
    });
  });
}

/* NUEVA PANTALLA DE BRAWLER */
function openBrawlerDetail(brawlerId){
  if(!currentPlayer||!currentPlayer.brawlers)return;
  const b=currentPlayer.brawlers.find(item=>Number(item.id)===Number(brawlerId));
  if(!b)return;
  selectedBrawler=b;
  showPage("brawlerDetail");
  renderBrawlerDetail(b);
}

function renderBrawlerDetail(b){
  const prestigeAvailable=b.prestigeLevel!==undefined&&b.prestigeLevel!==null;
  const prestige=Number(b.prestigeLevel);
  const skin=b.skin||null;
  const gadgets=b.gadgets||[];
  const starPowers=b.starPowers||[];
  const gears=b.gears||[];
  const hyperCharges=b.hyperCharges||[];

  const brawlerImage=`https://cdn.brawlify.com/brawlers/borderless/${Number(b.id)}.png`;

  // Si el objeto de skin incluye una URL de imagen, la usamos.
  // La API oficial normalmente proporciona el nombre y el ID, no la imagen.
  const skinImage=skin?.imageUrl||skin?.image||null;

  function abilityList(items){
    if(!items.length)return `<div class="small">No disponible</div>`;
    return items.map(item=>`
      <div class="brawler-ability">
        ${item.imageUrl?`<img src="${escapeHTML(item.imageUrl)}" alt="" onerror="this.style.display='none'">`:""}
        <div>
          <div style="font-weight:1000">${escapeHTML(item.name||"Habilidad")}</div>
          ${item.level?`<div class="small">Nivel ${number(item.level)}</div>`:""}
        </div>
      </div>
    `).join("");
  }

  $("brawlerDetailContent").innerHTML=`
    <div class="brawler-detail-hero">
      <div class="brawler-detail-main">
        <div>
          <img class="brawler-detail-art" src="${brawlerImage}" alt="${escapeHTML(b.name)}" onerror="this.style.display='none'">
        </div>
        <div>
          <div class="small">PERFIL DEL BRAWLER</div>
          <div class="brawler-detail-name">${escapeHTML(b.name)}</div>
          <div style="margin-top:12px">
            ${prestigeAvailable&&prestige>0
              ?`<span class="prestige-badge">PRESTIGIO ${number(prestige)}</span>`
              :`<span class="small">${prestigeAvailable?"SIN PRESTIGIO":"PRESTIGIO NO DISPONIBLE"}</span>`}
          </div>
          <div class="stat-grid">
            <div class="stat"><div class="stat-label">COPAS</div><div class="stat-value">${number(b.trophies)}</div></div>
            <div class="stat"><div class="stat-label">RÉCORD</div><div class="stat-value">${number(b.highestTrophies)}</div></div>
            <div class="stat"><div class="stat-label">FUERZA</div><div class="stat-value">${number(b.power)}</div></div>
            <div class="stat"><div class="stat-label">RANGO</div><div class="stat-value">${number(b.rank)}</div></div>
          </div>
        </div>
      </div>

      <div class="brawler-detail-section">
        <h3>🎨 SKIN EQUIPADA</h3>
        ${skin?`
          <div class="brawler-detail-skin">
            ${skinImage?`
              <img class="brawler-skin-image" src="${escapeHTML(skinImage)}" alt="${escapeHTML(skin.name||"Skin equipada")}" onerror="this.style.display='none'">
            `:`
              <img class="brawler-skin-image" src="${brawlerImage}" alt="${escapeHTML(b.name)}">
            `}
            <div>
              <div class="small">SKIN ACTUAL</div>
              <div style="font-size:23px;font-weight:1000">${escapeHTML(skin.name||"Skin equipada")}</div>
              <div class="small">ID: ${number(skin.id)}</div>
              ${!skinImage?`<div class="skin-unavailable small">La API no ha proporcionado una imagen propia de esta skin.</div>`:""}
            </div>
          </div>
        `:`
          <div class="empty">La API no ha proporcionado información de la skin equipada.</div>
        `}
      </div>
    </div>

    <div class="panel brawler-detail-section">
      <h3>⚙️ HABILIDADES Y EQUIPAMIENTO</h3>
      <h4>⭐ Gadgets</h4>
      <div class="brawler-detail-items">${abilityList(gadgets)}</div>
      <h4>🌟 Habilidades estelares</h4>
      <div class="brawler-detail-items">${abilityList(starPowers)}</div>
      <h4>🔧 Engranajes</h4>
      <div class="brawler-detail-items">${abilityList(gears)}</div>
      <h4>⚡ Hipercargas</h4>
      <div class="brawler-detail-items">${abilityList(hyperCharges)}</div>
    </div>

    <div class="panel brawler-detail-section">
      <h3>📊 ESTADÍSTICAS</h3>
      <div class="stat-detail-grid">
        ${detail("Copas actuales",b.trophies)}
        ${detail("Récord de copas",b.highestTrophies)}
        ${detail("Nivel de fuerza",b.power)}
        ${detail("Rango",b.rank)}
        ${rankedDetail("Prestigio",prestigeAvailable?prestige:"No disponible")}
        ${detail("Racha actual",b.currentWinStreak)}
        ${detail("Racha máxima",b.maxWinStreak)}
      </div>
    </div>
  `;
}

function detail(label,value){
  return `<div class="detail"><span>${escapeHTML(label)}</span><span>${number(value)}</span></div>`;
}

async function copyTag(tag){
  try{await navigator.clipboard.writeText("#"+tag);alert("Etiqueta copiada")}
  catch{alert("No se pudo copiar la etiqueta")}
}

async function loadBattlelog(tag){
  const target=$("battleList");
  if(!target)return;
  try{
    const data=await api("/api/battlelog/"+encodeURIComponent(tag));
    const battles=data.items||[];
    if(!battles.length){target.innerHTML='<div class="empty">No hay partidas recientes disponibles.</div>';return}
    target.innerHTML=battles.map(item=>{
      const battle=item.battle||{};
      const result=battle.result||"Partida";
      const won=String(result).toLowerCase().includes("victory")||String(result).toLowerCase().includes("victoria");
      const mode=battle.mode||"Modo desconocido";
      const map=battle.map||"Mapa desconocido";
      const trophy=battle.trophyChange;
      return `<div class="battle">
        <div><strong>${escapeHTML(mode)}</strong><div class="small">${escapeHTML(map)}</div></div>
        <div style="text-align:right">
          <div class="battle-result ${won?"win":""}">${escapeHTML(result)}</div>
          <div class="small">${trophy===undefined?"":(trophy>0?"+":"")+trophy+" trofeos"}</div>
        </div>
      </div>`;
    }).join("");
  }catch(error){
    target.innerHTML=`<div class="empty">No se pudieron cargar las partidas: ${escapeHTML(error.message)}</div>`;
  }
}

/* PAÍSES */
function createLetters(){
  const letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("");
  $("letters").innerHTML=letters.map(letter=>
    `<button class="letter ${letter===selectedLetter?"active":""}" onclick="chooseLetter('${letter}')">${letter}</button>`
  ).join("");
  renderCountries();
}
function chooseLetter(letter){
  selectedLetter=letter;
  $("letters").querySelectorAll(".letter").forEach(b=>b.classList.toggle("active",b.textContent===letter));
  filterCountries();
}
function renderCountries(list){
  const items=list||countries.filter(c=>c[1].toLocaleUpperCase("es").startsWith(selectedLetter));
  $("countryGrid").innerHTML=items.map(c=>`
    <button class="country ${selectedCountry===c[0]?"selected":""}" onclick="selectCountry('${c[0]}','${escapeHTML(c[1])}')">${escapeHTML(c[1])}</button>
  `).join("")||'<div class="status">No hay países con esa letra.</div>';
}
function filterCountries(){
  const q=$("countrySearch").value.trim().toLocaleLowerCase("es");
  const items=countries.filter(c=>c[1].toLocaleLowerCase("es").includes(q)&&(q.length>0||c[1].toLocaleUpperCase("es").startsWith(selectedLetter)));
  renderCountries(items);
}
function selectCountry(code,name){
  selectedCountry=code;
  selectedCountryName=name;
  $("selectedCountryName").textContent=name;
  $("countrySearch").value="";
  renderCountries();
  loadRanking();
}

/* BRAWLERS Y RANKINGS */
async function loadBrawlers(){
  try{
    const data=await api("/api/brawlers");
    allBrawlers=data.items||[];
    $("rankBrawler").innerHTML='<option value="">Selecciona un Brawler</option>'+
      allBrawlers.map(b=>`<option value="${Number(b.id)}">${escapeHTML(b.name)}</option>`).join("");
  }catch(error){console.error("No se pudieron cargar los Brawlers",error)}
}
async function loadRanking(){
  const type=$("rankType").value;
  const brawlerSelect=$("rankBrawler");
  brawlerSelect.classList.toggle("hidden",type!=="brawlers");
  $("rankingList").innerHTML="";
  $("rankingStatus").textContent="Cargando clasificación...";
  if(type==="brawlers"&&!brawlerSelect.value){
    $("rankingStatus").textContent="Selecciona un Brawler para consultar su ranking.";
    return;
  }
  let url;
  if(type==="brawlers")url=`/api/rankings/${selectedCountry}/brawlers/${brawlerSelect.value}`;
  else url=`/api/rankings/${selectedCountry}/${type}`;
  try{
    const data=await api(url);
    const items=data.items||[];
    if(!items.length){$("rankingStatus").textContent="No hay resultados disponibles para esta selección.";return}
    $("rankingStatus").textContent=`Mostrando ${items.length} resultados · ${selectedCountryName}`;
    $("rankingList").innerHTML=items.map((item,index)=>{
      const isClub=type==="clubs";
      const name=isClub?(item.name||"Club"):(item.name||"Jugador");
      const tag=item.tag||"";
      const value=item.trophies;
      const subtitle=isClub?`${item.members?.length??"?"} miembros`:tag?"#"+tag:"Ranking oficial";
      return `<div class="rank-row">
        <div class="rank-number">${index+1}</div>
        ${isClub?`
          <div class="player-open"><div class="avatar">🛡️</div><div><div class="rank-name">${escapeHTML(name)}</div><div class="rank-sub">${escapeHTML(subtitle)}</div></div></div>
        `:`
          <button class="player-open" onclick="openRankedPlayer('${escapeHTML(tag)}')">
            <div class="avatar">👤</div><div><div class="rank-name">${escapeHTML(name)}</div><div class="rank-sub">${escapeHTML(subtitle)}</div></div>
          </button>
        `}
        <div class="rank-value">🏆 ${number(value)}</div>
      </div>`;
    }).join("");
  }catch(error){$("rankingStatus").textContent="No se pudo cargar el ranking: "+error.message}
}
async function openRankedPlayer(tag){
  if(!tag)return;
  previousPage="ranking";
  showPage("profile");
  $("profileContent").innerHTML='<div class="empty">Cargando perfil del jugador...</div>';
  try{
    const player=await api("/api/player/"+encodeURIComponent(tag));
    currentPlayer=player;
    renderProfile(player);
    loadBattlelog(player.tag);
  }catch(error){
    $("profileContent").innerHTML=`<div class="empty">No se pudo abrir el perfil: ${escapeHTML(error.message)}</div>`;
  }
}

createLetters();
loadBrawlers();
</script>
</body>
</html>
