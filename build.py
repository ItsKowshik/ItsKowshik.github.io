import os, html

OUT = os.path.dirname(os.path.abspath(__file__))
LINKEDIN = "https://www.linkedin.com/in/kowshik-d-8595b9453/"
GITHUB = "https://github.com/ItsKowshik"
EMAIL = "kowshikisme@gmail.com"

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("education.html", "Education"),
    ("research.html", "Research"),
    ("projects.html", "Projects"),
    ("skills.html", "Skills"),
    ("contact.html", "Contact"),
]

CSS = """
:root{--scrub:#0E3B38;--deep:#06201F;--steel:#9FB4B1;--paper:#EDF3F1;--blood:#D6324A;--gauze:#F4D9CF;--ink:#0A1A19}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{animation:none!important;transition:none!important}}
body{margin:0;font-family:"Bricolage Grotesque",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:1.0625rem;line-height:1.6;color:var(--ink);background:var(--paper)}
:focus-visible{outline:3px solid var(--blood);outline-offset:3px;border-radius:4px}
a{color:var(--scrub);text-decoration-thickness:1.5px;text-underline-offset:3px}
a:hover{color:var(--blood)}
nav{background:var(--deep)}
nav .in{max-width:1120px;margin:0 auto;padding:14px clamp(18px,4vw,40px);display:flex;flex-wrap:wrap;gap:6px 22px;align-items:center}
nav b{color:var(--paper);margin-right:auto;font-weight:700}
nav a{color:var(--steel);text-decoration:none}
nav a:hover,nav a.on{color:var(--paper)}
nav a.on{box-shadow:0 2px 0 var(--blood)}
.shell{max-width:860px;margin:0 auto;padding:8px clamp(18px,4vw,24px) 60px}
h1{font-size:clamp(1.9rem,4.5vw,2.8rem);line-height:1.05;letter-spacing:-.02em;font-weight:700;margin:.9em 0 .3em}
h2{font-size:1.45rem;letter-spacing:-.01em;margin:2em 0 .6em;padding-bottom:6px;border-bottom:1.5px solid var(--ink)}
h3{font-size:1.1rem;margin:1.5em 0 .3em}
table{border-collapse:collapse;margin:14px 0;font-size:.95rem;background:#fff;display:block;width:max-content;max-width:100%;overflow-x:auto}
th,td{border:1px solid #0a1a1926;padding:7px 11px;text-align:left;vertical-align:top}
th{background:var(--scrub);color:var(--paper);font-weight:600}
img{max-width:100%;height:auto;border-radius:10px;border:1px solid #0a1a1926;margin:8px 0;background:#fff}
code,pre{font-family:ui-monospace,Consolas,Menlo,monospace;font-size:.9em;background:#fff}
pre{padding:12px;overflow-x:auto;border-radius:8px;border:1px solid #0a1a1926}
.meta{color:#3f5a57;font-size:.95rem}
.note{background:var(--gauze);border-left:5px solid var(--blood);padding:10px 14px;margin:16px 0;border-radius:0 8px 8px 0}
footer{max-width:860px;margin:30px auto 0;padding:14px clamp(18px,4vw,24px) 40px;border-top:1px solid #0a1a1930;color:#3f5a57;font-size:.9rem}
"""


def page(fname, title, body, nav_on=None, raw=False):
    nav = "".join(
        '<a href="%s"%s>%s</a>' % (f, ' class="on"' if f == (nav_on or fname) else "", t)
        for f, t in NAV
    )
    nav = '<nav aria-label="Primary"><div class="in"><b>Kowshik Arko Dey</b>' + nav + "</div></nav>"
    main = body if raw else '<div class="shell">' + body + "</div>"
    doc = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} | Kowshik Arko Dey</title>
<meta name="description" content="Kowshik Arko Dey: M.Tech Data Science and AI at IIT Madras. Machine learning for medical video.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300..800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css"></head>
<body>
{nav}
{main}
<footer>Kowshik Arko Dey &middot; <a href="{GITHUB}">GitHub</a> &middot; <a href="{LINKEDIN}">LinkedIn</a></footer>
</body></html>"""
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(doc)


def gh(repo):
    return f'<a href="{GITHUB}/{repo}">github.com/ItsKowshik/{repo}</a>'


with open(os.path.join(OUT, "style.css"), "w") as f:
    f.write(CSS)

# ---------------------------------------------------------------- projects registry
PROJECTS = [
    ("thesis.html", "Temporal detection of bleeding in laparoscopic surgery video",
     "M.Tech thesis (MTP), in progress", "Bleeding_IAE"),
    ("rewards.html", "Experiment analysis, user-value model and SQL pipeline lab", "Personal project", "rewards-ds-lab"),
    ("motor.html", "Motor insurance pricing: claim frequency, severity and a new-market test", "Personal project, public data", "Motor_pricing"),
    ("rag.html", "Grounded-RAG: question answering that cites sources and refuses", "Personal project", "Grounded_RAG"),
    ("ads.html", "Ad Variant Studio: brief to checked ad variants with a usage log", "Personal project", "Ad_Variant_Studiio"),
    ("mlops.html", "Casting defect detection: an end-to-end MLOps pipeline", "DA5402 final project", "MLOps_AI"),
    ("captioning.html", "Image captioning web app with an SRE monitoring stack", "Course assignment", "LiveImageCaptioning"),
    ("nmt.html", "Transformer for German to English translation, from scratch", "DA6401 Assignment 3", "DL_A3"),
    ("pets.html", "Multi-task pet perception with VGG11", "DA6401 Assignment 2", "DA6401_Assignmment_2"),
    ("mlp.html", "Neural network from scratch in NumPy", "DA6401 Assignment 1", "DA6401_Assignment1"),
    ("gs3d.html", "3D Gaussian Splatting super-resolution", "EE5178 Kaggle competition", "CV_Project"),
    ("ir.html", "Information retrieval on the Cranfield collection", "CS6370 NLP project", "NLP_Project"),
]

# ---------------------------------------------------------------- home
HOME_DESC = {
    "thesis.html": ("Vision", "Which seconds of a gastric bypass video contain a bleed? Frozen DINOv3 features and a 0.89M-parameter 1-D detector, tested on a second hospital."),
    "rewards.html": ("Systems", "A/B testing with CUPED and uplift, a 30-day user value model checked on later cohorts, and a SQL event pipeline, on synthetic data with a known true effect."),
    "motor.html": ("Systems", "French motor claims (678k policies): Poisson GLM against gradient boosting, decile calibration, a held-out-region test for new markets, severity and pure premium."),
    "rag.html": ("Language", "Question answering that cites sources and refuses when the evidence is missing, with an evaluation harness and 28 tests."),
    "ads.html": ("Language", "Brief to checked ad variants: rules that reject with a reason and a refill loop that lifted fully filled requests from 21% to 90%. Model parts are mocked."),
    "mlops.html": ("Systems", "Casting defect detection with MLflow, DVC, Airflow, TorchServe, FastAPI, Prometheus and Grafana."),
    "captioning.html": ("Vision", "A BLIP captioning web app with Prometheus, Grafana and Alertmanager monitoring."),
    "nmt.html": ("Language", "A Transformer for German to English translation written from scratch: about 37 BLEU with greedy decoding, five ablations."),
    "pets.html": ("Vision", "One VGG11 backbone for classification, localisation and segmentation on Oxford-IIIT Pets."),
    "mlp.html": ("From scratch", "A neural network in NumPy only, with 98.16% test accuracy on MNIST."),
    "gs3d.html": ("Vision", "A 3D Gaussian Splatting super-resolution pipeline for a Kaggle competition."),
    "ir.html": ("Language", "BM25 with Rocchio relevance feedback, evaluated on the Cranfield collection."),
}
import json as _json
home_projects = _json.dumps([
    {"n": t, "g": HOME_DESC[f][0], "d": HOME_DESC[f][1], "p": f, "r": f"{GITHUB}/{r}", "k": k}
    for f, t, k, r in PROJECTS
])

HOME_TEMPLATE = r"""
<style>
.hero{background:var(--deep);color:var(--paper);padding:clamp(28px,5vw,56px) 0 0}
.wrap{max-width:1120px;margin:0 auto;padding:0 clamp(18px,4vw,40px)}
.hero h1{font-size:clamp(2.3rem,6vw,4.9rem);line-height:.98;letter-spacing:-.025em;max-width:15ch;margin:0}
.lede{max-width:58ch;margin:20px 0 0;color:#C4D3D0}
.stage{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(20px,4vw,48px);align-items:center;padding-bottom:clamp(26px,4vw,40px)}
.scope{position:relative;aspect-ratio:1/1;width:100%;max-width:500px;justify-self:end;border-radius:50%;overflow:hidden;box-shadow:0 0 0 10px #0b2c2b,0 0 0 11px #1f5551,0 30px 80px #000a}
.scope canvas{width:100%;height:100%;display:block}
.hud{position:absolute;left:0;right:0;bottom:11%;text-align:center;pointer-events:none;font-weight:600;font-size:.95rem}
.hud span{display:inline-block;padding:5px 14px;border-radius:99px;background:#0009;transition:background .25s}
.hud.alert span{background:var(--blood);color:#fff}
.timeline{background:#0A2A28;border-top:1px solid #1d4a47}
.tl-in{padding:20px 0 12px;display:grid;grid-template-columns:auto 1fr auto;gap:18px;align-items:center}
.play{width:46px;height:46px;border-radius:50%;border:0;background:var(--paper);color:var(--deep);cursor:pointer;font-size:1rem;font-weight:700}
.play:hover{background:var(--gauze)}
.track{position:relative}
.track svg{display:block;width:100%;height:70px}
.track input{position:absolute;inset:0;width:100%;height:100%;opacity:0;cursor:ew-resize;margin:0}
.readout{font-variant-numeric:tabular-nums;text-align:right;min-width:9.5ch;color:var(--steel)}
.readout b{display:block;font-size:1.5rem;color:var(--paper);font-weight:600}
.simnote{font-size:.85rem;color:#8aa3a0;padding:0 0 18px;margin:0}
.sec{padding:clamp(52px,8vw,92px) 0}
.sec h2{font-size:clamp(1.8rem,3.6vw,2.6rem);letter-spacing:-.02em;line-height:1.05;border:0;margin:0 0 22px;padding:0}
.two{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(24px,5vw,64px)}
.two p+p{margin-top:14px}
.stat{background:var(--scrub);color:var(--paper);border-radius:14px;padding:26px;align-self:start}
.bar{margin-bottom:14px}
.bar label{display:flex;justify-content:space-between;font-size:.95rem;margin-bottom:6px}
.bar div{height:14px;border-radius:7px;background:#ffffff1c;overflow:hidden}
.bar i{display:block;height:100%;width:0;background:var(--gauze);border-radius:7px;transition:width 1.1s cubic-bezier(.2,.8,.2,1)}
.bar.hot i{background:var(--blood)}
.stat small{display:block;margin-top:8px;color:#a9c0bd;font-size:.85rem}
.stat a{color:var(--gauze)}
.filters{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:22px}
.chip{font:inherit;border:1.5px solid var(--scrub);background:transparent;color:var(--scrub);padding:7px 16px;border-radius:99px;cursor:pointer;font-weight:500}
.chip[aria-pressed="true"]{background:var(--scrub);color:var(--paper)}
.list{border-top:1.5px solid var(--ink)}
.proj{border-bottom:1px solid #0a1a1930}
.proj>button{all:unset;box-sizing:border-box;width:100%;cursor:pointer;display:grid;grid-template-columns:1fr auto;gap:12px;padding:18px 4px;align-items:baseline}
.proj>button:focus-visible{outline:3px solid var(--blood);outline-offset:2px}
.proj>button:hover h3{color:var(--blood)}
.proj h3{font-size:1.25rem;font-weight:600;margin:0;transition:color .15s}
.tag{color:#3f5a57;font-size:.92rem}
.plus{font-size:1.6rem;line-height:1;display:inline-block;transition:transform .25s}
.proj.open .plus{transform:rotate(45deg)}
.more{display:grid;grid-template-rows:0fr;transition:grid-template-rows .3s ease}
.proj.open .more{grid-template-rows:1fr}
.more>div{overflow:hidden}
.more p{max-width:68ch;padding:0 4px 6px;margin:0}
.more .ctx{color:#3f5a57;font-size:.92rem}
.more .lk{padding:6px 4px 22px;display:flex;gap:18px;font-weight:600}
.proj.hide{display:none}
.stackband{background:var(--scrub);color:var(--paper)}
.stackband h2{color:var(--paper)}
.cloud{display:flex;flex-wrap:wrap;gap:10px}
.cloud span{padding:8px 15px;border-radius:8px;background:#ffffff14;border:1px solid #ffffff22;transition:background .15s,transform .15s}
.cloud span:hover{background:var(--gauze);color:var(--deep);transform:translateY(-2px)}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:6px}
.btn{display:inline-block;padding:13px 22px;border-radius:10px;background:var(--ink);color:var(--paper);text-decoration:none;font-weight:600}
.btn.alt{background:transparent;color:var(--ink);border:1.5px solid var(--ink)}
.btn:hover{background:var(--blood);border-color:var(--blood);color:#fff}
.hero footer,.home-foot{max-width:none}
@media (max-width:820px){
 .stage{grid-template-columns:1fr}.scope{justify-self:center;max-width:380px}
 .two{grid-template-columns:1fr}.tl-in{grid-template-columns:auto 1fr}.readout{grid-column:1/-1;text-align:left}
}
</style>

<header class="hero">
  <div class="wrap">
    <div class="stage">
      <div>
        <h1>Teaching models to spot trouble in surgical video.</h1>
        <p class="lede">I'm Kowshik, an M.Tech student in Data Science and AI at IIT Madras. My thesis asks which seconds of a laparoscopic gastric bypass video contain a bleed. Drag the timeline to see what a frame-level detector reads.</p>
      </div>
      <div class="scope"><canvas id="scope" width="640" height="640" role="img" aria-label="Simulated laparoscopic view that reddens as predicted bleeding probability rises"></canvas>
        <div class="hud" id="hud"><span>Clear</span></div></div>
    </div>
  </div>
  <div class="timeline"><div class="wrap">
    <div class="tl-in">
      <button class="play" id="play" aria-label="Play">&#9654;</button>
      <div class="track"><svg id="trace" viewBox="0 0 1000 70" preserveAspectRatio="none" aria-hidden="true"></svg>
        <input id="seek" type="range" min="0" max="1000" value="650" aria-label="Video position"></div>
      <div class="readout"><b id="pv">0.00</b><span id="tv">00:00</span></div>
    </div>
    <p class="simnote">Illustration of the idea. The view and the probability trace are generated, not real footage or model output.</p>
  </div></div>
</header>

<main>
<section class="sec" id="thesis"><div class="wrap two">
  <div>
    <h2>Thesis: when does a bleed start?</h2>
    <p>The data is MultiBypass140: 140 laparoscopic gastric bypass videos from two hospitals, labelled once per second. The detector reads frozen DINOv3 features across time with a 0.89M-parameter 1-D network, and is scored by AP@tIoU.</p>
    <p>A detector trained at one hospital loses ground at the other. The spatial adapter scores higher at home but transfers worse: 0.092 on Bern against 0.131 for the control. These are single-seed validation numbers and the test split is unused.</p>
    <p><a href="thesis.html">Read the full thesis page</a>, supervised by Prof. Vinkle Srivastav.</p>
  </div>
  <div class="stat" id="bars">
    <div class="bar"><label><span>Random network</span><span>0.002</span></label><div><i data-w="0.9"></i></div></div>
    <div class="bar"><label><span>No-image schedule prior</span><span>0.075</span></label><div><i data-w="34.7"></i></div></div>
    <div class="bar"><label><span>Control (2.28&times; the prior)</span><span>0.172</span></label><div><i data-w="79.6"></i></div></div>
    <div class="bar hot"><label><span>Control plus spatial adapter</span><span>0.216</span></label><div><i data-w="100"></i></div></div>
    <small>AP@tIoU on validation. The adapter averages 0.187 over its last 10 epochs, so its lead is partly noise.</small>
  </div>
</div></section>

<section class="sec" id="projects" style="background:#fff"><div class="wrap">
  <h2>Things I built</h2>
  <div class="filters" id="filters" role="group" aria-label="Filter projects"></div>
  <div class="list" id="list"></div>
</div></section>

<section class="sec stackband" id="stack"><div class="wrap">
  <h2>What I work with</h2>
  <div class="cloud"><span>Python</span><span>PyTorch</span><span>NumPy</span><span>scikit-learn</span><span>Hugging Face Transformers</span><span>timm</span><span>Weights &amp; Biases</span><span>MLflow</span><span>DVC</span><span>Airflow</span><span>Docker</span><span>FastAPI</span><span>Streamlit</span><span>Prometheus</span><span>Grafana</span><span>Slurm</span><span>LaTeX</span></div>
</div></section>

<section class="sec" id="contact"><div class="wrap">
  <h2>Hiring for AI, ML or data science?</h2>
  <p style="max-width:54ch;margin:0 0 20px">I'm looking for entry-level roles and I'm open to relocating. I work on machine learning for medical video and on the engineering around models.</p>
  <div class="btns"><a class="btn" href="mailto:@@EMAIL@@">Email me</a><a class="btn alt" href="@@LINKEDIN@@">LinkedIn</a><a class="btn alt" href="@@GITHUB@@">GitHub</a></div>
</div></section>
</main>

<script>
var PROJECTS=@@PROJECTS@@;
var groups=["All"].concat(PROJECTS.map(function(p){return p.g}).filter(function(g,i,a){return a.indexOf(g)===i}));
var fEl=document.getElementById("filters"),lEl=document.getElementById("list");
groups.forEach(function(g,i){var b=document.createElement("button");b.className="chip";b.textContent=g;b.setAttribute("aria-pressed",i===0);
 b.onclick=function(){[].forEach.call(fEl.children,function(c){c.setAttribute("aria-pressed",c===b)});[].forEach.call(lEl.children,function(r){r.classList.toggle("hide",g!=="All"&&r.dataset.g!==g)})};fEl.appendChild(b)});
PROJECTS.forEach(function(p,i){var r=document.createElement("div");r.className="proj";r.dataset.g=p.g;
 r.innerHTML='<button aria-expanded="false" aria-controls="m'+i+'"><h3></h3><span><span class="tag"></span> <span class="plus" aria-hidden="true">+</span></span></button><div class="more" id="m'+i+'"><div><p class="ctx"></p><p class="dd"></p><div class="lk"><a class="pg">Project page</a><a class="rp">Code on GitHub</a></div></div></div>';
 r.querySelector("h3").textContent=p.n;r.querySelector(".tag").textContent=p.g;r.querySelector(".ctx").textContent=p.k;r.querySelector(".dd").textContent=p.d;
 r.querySelector(".pg").href=p.p;r.querySelector(".rp").href=p.r;
 var btn=r.querySelector("button");btn.onclick=function(){var o=!r.classList.contains("open");r.classList.toggle("open",o);btn.setAttribute("aria-expanded",o)};
 lEl.appendChild(r)});
var bars=document.getElementById("bars");
function fill(){[].forEach.call(bars.querySelectorAll("i"),function(i){i.style.width=i.dataset.w+"%"})}
if("IntersectionObserver" in window){new IntersectionObserver(function(es,ob){es.forEach(function(e){if(e.isIntersecting){fill();ob.unobserve(e.target)}})},{threshold:.3}).observe(bars)}else{fill()}

var N=1000,sig=new Float32Array(N);
(function(){var s=7;function rnd(){s=(s*16807)%2147483647;return s/2147483647}
 function ev(t,c,w,h){return h*Math.exp(-Math.pow((t-c)/w,2))}
 for(var i=0;i<N;i++){var t=i/N;sig[i]=Math.min(1,.03+ev(t,.27,.035,.45)+ev(t,.66,.06,.95)+rnd()*.03)}
 for(var k=0;k<3;k++)for(var j=1;j<N-1;j++)sig[j]=(sig[j-1]+sig[j]*2+sig[j+1])/4})();
var trace=document.getElementById("trace"),d="M0 70";
for(var i=0;i<N;i+=4)d+="L"+i+" "+(68-sig[i]*62);d+="L1000 70Z";
trace.innerHTML='<path d="'+d+'" fill="#D6324A55" stroke="#D6324A" stroke-width="1.5" vector-effect="non-scaling-stroke"/><line id="cur" x1="0" x2="0" y1="0" y2="70" stroke="#EDF3F1" stroke-width="2" vector-effect="non-scaling-stroke"/>';
var cv=document.getElementById("scope"),cx=cv.getContext("2d"),W=cv.width;
var seek=document.getElementById("seek"),hud=document.getElementById("hud"),pv=document.getElementById("pv"),tv=document.getElementById("tv"),cur=document.getElementById("cur");
var blobs=[];for(var q=0;q<26;q++)blobs.push({x:Math.sin(q*12.9)*.5+.5,y:Math.cos(q*7.3)*.5+.5,r:.08+(q%5)*.03,a:.10+(q%4)*.04});
function draw(pos){
 var t=pos/N,p=sig[pos];
 cx.fillStyle="#000";cx.fillRect(0,0,W,W);
 var g=cx.createRadialGradient(W*.45,W*.42,W*.05,W/2,W/2,W*.55);g.addColorStop(0,"#E9A58F");g.addColorStop(.6,"#C8705E");g.addColorStop(1,"#6E2B27");
 cx.fillStyle=g;cx.fillRect(0,0,W,W);
 blobs.forEach(function(b,i){var o=Math.sin(t*6+i)*.02;cx.fillStyle="rgba(255,215,190,"+b.a+")";cx.beginPath();cx.arc((b.x+o)*W,(b.y+o)*W,b.r*W,0,7);cx.fill()});
 var ix=W*(.78-.22*Math.sin(t*9)),iy=W*(.30+.12*Math.cos(t*7));
 cx.strokeStyle="#cfd8d7";cx.lineWidth=26;cx.lineCap="round";cx.beginPath();cx.moveTo(W*1.05,W*.02);cx.lineTo(ix,iy);cx.stroke();
 cx.strokeStyle="#7f8d8c";cx.lineWidth=10;cx.beginPath();cx.moveTo(ix,iy);cx.lineTo(ix-34,iy+22);cx.stroke();
 if(p>.08){var bx=W*.42,by=W*.62,r=W*(.04+p*.34),bg=cx.createRadialGradient(bx,by,0,bx,by,r);
  bg.addColorStop(0,"rgba(150,10,30,"+Math.min(.95,p*1.1)+")");bg.addColorStop(.7,"rgba(190,20,40,"+p*.6+")");bg.addColorStop(1,"rgba(190,20,40,0)");
  cx.fillStyle=bg;cx.beginPath();cx.arc(bx,by,r,0,7);cx.fill()}
 var v=cx.createRadialGradient(W/2,W/2,W*.34,W/2,W/2,W*.52);v.addColorStop(0,"rgba(0,0,0,0)");v.addColorStop(1,"rgba(0,0,0,.9)");
 cx.fillStyle=v;cx.fillRect(0,0,W,W);
 cur.setAttribute("x1",pos);cur.setAttribute("x2",pos);pv.textContent=p.toFixed(2);
 var sec=Math.round(t*184);tv.textContent=("0"+Math.floor(sec/60)).slice(-2)+":"+("0"+sec%60).slice(-2);
 var hot=p>.4;hud.classList.toggle("alert",hot);hud.firstChild.textContent=hot?"Bleeding likely":"Clear";
}
seek.addEventListener("input",function(){draw(+seek.value)});
var timer=null,play=document.getElementById("play");
function stop(){clearInterval(timer);timer=null;play.innerHTML="&#9654;";play.setAttribute("aria-label","Play")}
play.onclick=function(){if(timer)return stop();if(+seek.value>=N-1)seek.value=0;play.innerHTML="&#10074;&#10074;";play.setAttribute("aria-label","Pause");
 timer=setInterval(function(){var n=+seek.value+3;if(n>=N){seek.value=N-1;draw(N-1);stop()}else{seek.value=n;draw(n)}},30)};
draw(+seek.value);
</script>
"""
home = (HOME_TEMPLATE.replace("@@PROJECTS@@", home_projects.replace("</", "<\\/"))
        .replace("@@EMAIL@@", EMAIL).replace("@@LINKEDIN@@", LINKEDIN).replace("@@GITHUB@@", GITHUB))
page("index.html", "Home", home, raw=True)


# ---------------------------------------------------------------- about
about = f"""
<h1>About</h1>
<p>I am a master's student in Data Science and AI at IIT Madras. I did my undergraduate degree as a dual-degree
B.Eng. in Electrical and Computer Engineering at the ZJU-UIUC Joint Institute, Zhejiang University, and graduated in 2024.</p>
<p>My main interest is learning from video and images in settings where data is scarce and labels are loose. The clearest
example is my thesis. It started with the question of whether a model can flag adverse events in surgical video, and it
turned into a study of what the labels actually say: "positive" means inside an annotated interval, not visible in this frame.
Working out what the labels and the inputs can express has shaped how I run experiments since. I report floors next to every score,
measure the noise before reading a difference, and write down what failed.</p>
<h2>How I work</h2>
<ul>
<li>Compare against a trivial baseline first. In the thesis a no-image schedule prior scores 0.075 AP@tIoU, and every model is read against it.</li>
<li>Check the labels before modelling. A 770,701-row audit shaped the whole scope of the thesis.</li>
<li>Test in the open. The repositories include tests, run records and known failures, not only the good results.</li>
</ul>
<h2>Research background</h2>
<ul>
<li>Major Technical Project at IIT Madras on intraoperative adverse events in surgical video, supervised by Prof. Vinkle Srivastav. See the <a href="thesis.html">thesis page</a>.</li>
<li>Collaborations with Carnegie Mellon University on biomedical imaging and on transparent object detection. See <a href="research.html">research</a>.</li>
<li>An undergraduate thesis on a Digital Twin system for bridge monitoring.</li>
</ul>
<h2>Elsewhere</h2>
<p><a href="{LINKEDIN}">LinkedIn</a> has my work history. <a href="{GITHUB}">GitHub</a> has the code for everything on this site.</p>
"""
page("about.html", "About", about)

# ---------------------------------------------------------------- education
edu = """
<h1>Education</h1>
<h2>Indian Institute of Technology Madras</h2>
<p class="meta">M.Tech, Data Science and AI</p>
<p>Coursework on this site: deep learning (DA6401), MLOps (DA5402), natural language processing (CS6370), computer vision
and 3D reconstruction (EE5178). Major Technical Project: <a href="thesis.html">temporal detection of bleeding in surgical video</a>,
supervised by Prof. Vinkle Srivastav.</p>
<h2>ZJU-UIUC Joint Institute, Zhejiang University</h2>
<p class="meta">Dual-degree B.Eng., Electrical and Computer Engineering &middot; graduated 2024 &middot; CGPA 8.56 / 10</p>
<p>Undergraduate thesis: a Digital Twin system for bridge monitoring.</p>
"""
page("education.html", "Education", edu)

# ---------------------------------------------------------------- research
research = """
<h1>Research</h1>
<h2>IIT Madras: surgical video (current)</h2>
<p>Major Technical Project with Prof. Vinkle Srivastav. The work detects bleeding adverse events in laparoscopic
gastric bypass video, first as temporal event detection and then as a plan for finding the onset and source point of a bleed.
Full write-up with results: <a href="thesis.html">thesis page</a>. Code and report: """ + gh("Bleeding_IAE") + """.</p>
<h2>Carnegie Mellon University: biomedical imaging and transparent object detection</h2>
<p>I collaborated with Carnegie Mellon University on two computer vision problems: biomedical imaging, and detecting
transparent objects, which are hard for standard detectors because they have little texture of their own and take on the
appearance of what lies behind them.</p>
<p class="note">Details of these projects (my role, methods, results) are still to be added by the author.</p>
<h2>Undergraduate thesis: Digital Twin bridge monitoring</h2>
<p>A Digital Twin system for bridge monitoring, completed at the ZJU-UIUC Joint Institute.</p>
"""
page("research.html", "Research", research)

# ---------------------------------------------------------------- projects index
rows = "".join(
    f'<tr><td><a href="{f}">{html.escape(t)}</a></td><td>{html.escape(k)}</td><td><a href="{GITHUB}/{r}">{r}</a></td></tr>'
    for f, t, k, r in PROJECTS
)
projects = f"""
<h1>Projects</h1>
<p>Every project below has its own page with what it does, how it is built, what was measured and what is not yet verified.
Numbers come from each repository's own README and run files.</p>
<table><tr><th>Project</th><th>Context</th><th>Repository</th></tr>{rows}</table>
"""
page("projects.html", "Projects", projects)


def proj(fname, title, ctx, repo, body, extra_links=""):
    b = f"""
<p class="meta"><a href="projects.html">&larr; All projects</a></p>
<h1>{title}</h1>
<p class="meta">{ctx} &middot; Code: <a href="{GITHUB}/{repo}">github.com/ItsKowshik/{repo}</a>{extra_links}</p>
{body}
"""
    page(fname, title, b, nav_on="projects.html")


# ---------------------------------------------------------------- thesis
thesis = """
<div class="note">Research in progress. All numbers are validation numbers from single runs (seed 1234) unless stated.
The official test split has not been used. Differences below about 0.03 AP@tIoU are within epoch-to-epoch noise.</div>

<h2>The question</h2>
<p>Which seconds of a laparoscopic gastric bypass video contain a bleeding adverse event, and when does each event start and end?
The next step of the work asks when and where in the image a bleed begins.</p>

<h2>Data</h2>
<p>MultiBypass140: 140 laparoscopic Roux-en-Y gastric bypass videos from two hospitals (Strasbourg and Bern), one labelled frame per second,
770,696 labelled seconds. Splits are by video, never by frame. Experiments use Strasbourg fold 0 (40 train, 10 validation, 20 test videos);
Bern is used only for zero-shot transfer.</p>
<table>
<tr><th>split</th><th>videos</th><th>seconds</th><th>bleeding events</th></tr>
<tr><td>train</td><td>40</td><td>253,912</td><td>194</td></tr>
<tr><td>validation</td><td>10</td><td>72,553</td><td>63</td></tr>
<tr><td>test (unused)</td><td>20</td><td>138,324</td><td>100</td></tr>
<tr><td>Bern (zero-shot only)</td><td>70</td><td>305,907</td><td>291</td></tr>
</table>
<h3>Label audit</h3>
<p>I audited 770,701 label rows. Five had no image and were dropped, leaving 770,696. Bleeding makes up 87.7% of adverse-event seconds,
thermal injury has no validation events in any Strasbourg fold, and ischaemic injury has no training events in fold 0. So the project is in
practice bleeding detection. The audit also showed that "positive" means "inside an annotated interval", not "visible in this frame".</p>

<h2>Method</h2>
<ul>
<li><b>Encoder:</b> DINOv3 ViT-S/16, frozen, one 384-d feature per second (or 256 patch tokens per second for the adapters).</li>
<li><b>Detector:</b> two 1-D convolutions, a parameter-free Max+Avg pooling pyramid with 8 levels, shared classification and regression heads, Gaussian Soft-NMS.
889,860 trainable parameters; trains in 14 minutes on a CPU.</li>
<li><b>Loss:</b> focal loss plus 1-D DIoU on (start, end). AdamW, learning rate 1e-4, 40 epochs, seed 1234.</li>
<li><b>Metric:</b> average precision at temporal IoU 0.1 to 0.5 (AP@tIoU), always shown next to two floors: a randomly initialised network (0.0019) and an operative-step prior that reads no image (0.0754).</li>
</ul>
<p>Variants were tested as single-variable ablations: a spatial adapter (attention pooling over patch tokens plus a residual MLP), a multi-depth spatial adapter
(two DINOv3 depths) and temporal adapters (windowed self-attention, 2 and 5 layers).</p>

<h2>Results</h2>
<table>
<tr><th>model</th><th>selected epoch</th><th>Bern zero-shot</th></tr>
<tr><td>random initialisation</td><td>0.002</td><td></td></tr>
<tr><td>no-image step prior</td><td>0.075</td><td>0.077</td></tr>
<tr><td>DBT-Bleed reproduced on this split</td><td>0.103</td><td></td></tr>
<tr><td><b>control</b> (DINOv3 + pyramid)</td><td>0.172</td><td>0.131</td></tr>
<tr><td>spatial adapter v1</td><td>0.184</td><td>0.125</td></tr>
<tr><td><b>spatial adapter v2</b> (zero-initialised residual)</td><td>0.216</td><td>0.092</td></tr>
<tr><td>multi-depth adapter v1</td><td>0.142</td><td></td></tr>
<tr><td>multi-depth adapter v2</td><td>0.181</td><td></td></tr>
<tr><td>temporal adapter, 2 layers</td><td>0.168</td><td>0.127</td></tr>
<tr><td>temporal adapter, 5 layers</td><td>0.176</td><td>0.117</td></tr>
</table>
<ul>
<li>The control is 2.28 times the step prior.</li>
<li>Averaging the last 10 epochs instead of picking the best one lowers every score by 0.014 to 0.035. Only the fixed spatial adapter stays clearly ahead of the control (0.187 against 0.158).</li>
<li>In-domain fit and transfer trade off. On Bern the control keeps 76% of its score (0.131), while the best in-domain model keeps 43% (0.092).</li>
<li>Mechanical injury is not learned by any variant; all of its scores sit between 0.002 and 0.008, which is noise.</li>
</ul>
<img src="assets/training_curves_bleeding_ap.png" alt="Validation bleeding AP per epoch for every variant">
<img src="assets/selected_vs_stable_vs_bern.png" alt="Selected epoch, stable mean and Bern score per variant">

<h2>What frozen DINOv3 features encode</h2>
<ul>
<li>Cross-video nearest neighbours: bleeding frames retrieve bleeding frames 1.89 times above the base rate. Mechanical-injury frames are barely enriched (1.21 times).</li>
<li>Attention maps sit on specular glare and instruments, not on the injury site.</li>
</ul>

<h2>DBT-Bleed reproduction</h2>
<p>I trained DBT-Bleed (a CLIP-based bleeding detector) on this split with its own code and scored it with the temporal metric: AP@tIoU 0.1027,
AUC 0.7653, clip AP 0.5814, F1 0.5200. On its fold-1 test split I got F1 0.631 against the paper's 0.649 (0.573 with a threshold chosen on validation data).
Reading its evaluation code showed that its F1 threshold is tuned on the test set. DBT-Bleed has no boundary regression, so its score on this metric is structurally capped.</p>

<h2>Problems found and fixed</h2>
<table>
<tr><th>problem</th><th>cause and fix</th><th>effect</th></tr>
<tr><td>Multi-depth adapter scored 0.142, below the control</td><td>No residual path, so the detector saw an untrained MLP at step 0. Added a residual, zero-initialised.</td><td>0.142 to 0.181</td></tr>
<tr><td>Spatial adapter was not an identity at start</td><td>Refine layer was not zero-initialised. Fixed.</td><td>0.184 to 0.216</td></tr>
<tr><td>Crash on GPU</td><td>Decoding called <code>.numpy()</code> on CUDA tensors. Added <code>.cpu()</code>.</td><td>none</td></tr>
<tr><td>CUDA out of memory at epoch 8</td><td>Evaluation ran with autograd on. Wrapped in <code>torch.no_grad()</code>.</td><td>memory only</td></tr>
<tr><td>Full attention impossible on 10,705-second videos</td><td>Quadratic cost. Used windows of 512 s with a zero-initialised gate.</td><td>enabled the temporal ablation</td></tr>
</table>

<h2>Next phase (a plan, nothing trained yet)</h2>
<p>The next step is onset and source-point localisation. Existing labels do not say where blood starts, so the plan builds a blinded labelling pipeline
(SAM 2 masks and CoTracker3 point tracking, with a few clicks per bleed) and a coupled model for onset time, blood region and source point.
Two feasibility tests on existing data were run with pass rules fixed beforehand, and both were negative:</p>
<ul>
<li>The source is not visible in the change of frozen patch tokens around onset: the largest-change patch lands within 10% of the labelled point in 15.3% of cases, against 28.8% for the image centre.</li>
<li>A blood-colour proxy mask fed to the onset model gave no gain (onset AP 0.156 against 0.162 for the baseline).</li>
</ul>
<p>So the trained point and mask heads on real clicks are the route left to test.</p>

<h2>Limitations</h2>
<ul>
<li>Single seed, single fold, single training hospital.</li>
<li>Selected-epoch numbers are optimistic because the epoch is chosen on the same validation set.</li>
<li>The second hospital was used repeatedly and is no longer a clean held-out set.</li>
<li>The DINOv3 caches centre-crop the frame, hiding about 44% of the Strasbourg frame width.</li>
</ul>
<h2>Read more</h2>
<p>Full technical report, month-by-month log and run records: """ + gh("Bleeding_IAE") + """. The dataset is licensed CC BY-NC-SA and is not redistributed.</p>
"""
proj("thesis.html", "Temporal detection of bleeding in laparoscopic surgery video",
     "M.Tech thesis (MTP), IIT Madras, supervisor Prof. Vinkle Srivastav", "Bleeding_IAE", thesis)

# ---------------------------------------------------------------- RAG
rag = """
<h2>What it is</h2>
<p>A small retrieval-augmented question-answering system that answers only from a document set, cites its sources, refuses when the documents
do not cover the question, and ships with an evaluation harness that measures all three. The point of the repository is the evaluation, not the model.</p>
<h2>How it works</h2>
<ul>
<li><b>Retrieval:</b> BM25, TF-IDF and reciprocal rank fusion of both. An optional dense retriever (E5 through sentence-transformers) uses the same interface.</li>
<li><b>Generation:</b> an extractive baseline that cannot hallucinate, plus Ollama and OpenAI-compatible backends. If a model call fails, the pipeline falls back to the extractive generator and flags it.</li>
<li><b>Guardrails:</b> refusal when retrieval evidence is weak, removal of citations the model invented, and a lexical groundedness score per answer.</li>
<li><b>Interfaces:</b> command line, FastAPI service, Dockerfile.</li>
</ul>
<h2>Data</h2>
<p>14 short original explainers on personal-finance topics and 64 evaluation questions: 42 direct, 14 paraphrased, 8 unanswerable.</p>
<h2>Results</h2>
<table>
<tr><th>question type</th><th>recall@1</th><th>recall@3</th><th>recall@5</th></tr>
<tr><td>direct (n=42), BM25, TF-IDF and hybrid</td><td>0.952</td><td>1.000</td><td>1.000</td></tr>
<tr><td>paraphrased (n=14), BM25</td><td>0.571</td><td>0.714</td><td>0.857</td></tr>
<tr><td>paraphrased (n=14), TF-IDF and hybrid</td><td>0.571</td><td>0.786</td><td>0.857</td></tr>
</table>
<p>Refusal on the held-out test split (32 questions, threshold 0.140 tuned on the dev split): accuracy 0.875, refusal precision 0.500, refusal recall 0.250.</p>
<ul>
<li>Lexical retrieval is near perfect when the question reuses the document's words and drops sharply when it does not. That gap is the case for dense retrieval.</li>
<li>Fusing BM25 and TF-IDF adds nothing here, since both are bag-of-words models and fail on the same questions.</li>
<li>The refusal signal is weak: a similarity threshold catches clearly off-topic questions but lets near-topic ones through.</li>
</ul>
<h2>Not yet verified</h2>
<ul>
<li>The dense retriever is implemented but not evaluated, because the model could not be downloaded when it was built.</li>
<li>The Ollama and OpenAI-compatible generators are tested with mocked responses only, not against a live model.</li>
<li>The Docker image has not been built.</li>
</ul>
<p>The test suite has 55 tests covering retrieval, fusion, metrics, bootstrap intervals, citations, fallback, the answer judge, the agent and the API.</p>
"""
proj("rag.html", "Grounded-RAG: question answering that cites sources and refuses", "Personal project", "Grounded_RAG", rag)

# ---------------------------------------------------------------- rewards lab
rewards = """
<h2>What it is</h2>
<p>Three small projects on the work a data scientist does at a rewards or offers product: test an offer, predict user value, and build the data the models depend on.
All data is synthetic, on purpose. With real logs you never learn the true effect of an offer, so you cannot tell whether an analysis is right. Here the true effect of every user is stored,
and each method is graded against it.</p>
<h2>1. A/B testing and uplift</h2>
<p>An offer is randomised across 60,000 users and the outcome is 14-day net revenue.</p>
<table>
<tr><th>question</th><th>result</th></tr>
<tr><td>Is assignment clean?</td><td>The clean run passes the sample ratio mismatch check. With 3% of treated users silently missing from the log, the check gives p = 0.00014 and the result would be rejected.</td></tr>
<tr><td>Effect of the offer</td><td>Estimate 0.131 (standard error 0.0085). True effect in this population: 0.139.</td></tr>
<tr><td>Variance reduction</td><td>CUPED on pre-period revenue cut the standard error by 14.8% (0.0085 to 0.0073) and left the estimate unchanged.</td></tr>
<tr><td>Sample size</td><td>For a minimum detectable effect of 0.05: 6,883 users per arm, or 4,998 with CUPED.</td></tr>
<tr><td>Peeking</td><td>In an A/A test with 10 looks, stopping at the first p &lt; 0.05 gives a 19.8% false positive rate. One look at the end gives 5.0%.</td></tr>
<tr><td>Targeting</td><td>A T-learner's predicted uplift correlates 0.725 with the true per-user effect. Treating only users with positive predicted uplift earns 0.1495 per user, against 0.1395 for treating everyone and 0.1581 for perfect targeting.</td></tr>
</table>
<h2>2. User value model</h2>
<p>Predict revenue in weeks 3 to 6 from a user's first two weeks. Later signup cohorts monetise slightly less, as often happens in real products.</p>
<table>
<tr><th>split</th><th>model</th><th>R2</th><th>Spearman</th><th>bias</th></tr>
<tr><td>random</td><td>ridge</td><td>0.472</td><td>0.684</td><td>0.014</td></tr>
<tr><td>random</td><td>gradient boosting</td><td>0.459</td><td>0.695</td><td>0.012</td></tr>
<tr><td>past cohorts to later cohorts</td><td>ridge</td><td>0.421</td><td>0.694</td><td>0.246</td></tr>
<tr><td>past cohorts to later cohorts</td><td>gradient boosting</td><td>0.438</td><td>0.707</td><td>0.252</td></tr>
</table>
<ul>
<li>The random split hides the problem. The time split shows the model over-predicts later cohorts by about 0.25 on a mean of roughly 1.35. Ranking quality barely moves, so the model still orders users well, but its dollar values would mislead a budget.</li>
<li>Gradient boosting is not clearly better than ridge on this data, so the simpler model would be the one to ship.</li>
</ul>
<h2>3. SQL pipeline</h2>
<p>A raw event log of 140,478 rows with injected faults goes through four SQL files in SQLite: staging, daily metrics, day-N retention and a per-user feature table.</p>
<ul>
<li>150 duplicate event ids removed. 80 rows with no user, 40 with future timestamps and 25 negative payouts are rejected into their own table with a reason, not dropped silently.</li>
<li>Row counts reconcile: raw minus duplicates equals staged plus rejected. A test enforces it.</li>
<li>Features use only the first 14 days after install, so the model table cannot leak later behaviour.</li>
</ul>
<h2>Not yet verified</h2>
<ul>
<li>The data is synthetic. Effects, noise and drift are my choices, so the numbers show that the methods work, not what a real product would see.</li>
<li>The tables above come from one simulated experiment each. A separate test repeats the experiment 150 times and checks that the 95% interval covers the true effect about 95% of the time.</li>
<li>Next step: rerun the A/B analysis on a public uplift dataset, where the true effect is unknown.</li>
</ul>
<p>The test suite has 5 tests covering sample ratio mismatch, interval coverage, CUPED, peeking and the pipeline's reconciliation.</p>
"""
proj("rewards.html", "Experiment analysis, user-value model and SQL pipeline lab", "Personal project", "rewards-ds-lab", rewards)

# ---------------------------------------------------------------- motor pricing
motor = """
<div class="note">Public data, one country, one product. There is no date column, so no true out-of-time test was possible.
Everything below is reproducible from the repository, and a second run gave identical results files.</div>
<h2>What it is</h2>
<p>A small motor insurance pricing study on the French third-party liability data set freMTPL2: 677,991 policies, 26,444 claims, 358,483 policy-years.
It asks how often a policy claims, how much a claim costs, and whether a model's prices hold on policies it has not seen. Ranking, calibration and behaviour under a shift are measured separately,
because a model that ranks risks well can still be priced wrongly.</p>
<h2>Frequency: Poisson GLM against gradient boosting</h2>
<p>Claim count is modelled as a rate per policy-year with exposure as the weight. 80/20 random split, five seeds, held-out Poisson deviance per policy.</p>
<table>
<tr><th>model</th><th>deviance</th><th>gain over constant rate</th><th>Gini</th></tr>
<tr><td>Constant rate</td><td>0.2534</td><td>0</td><td>0.00</td></tr>
<tr><td>Poisson GLM</td><td>0.2424</td><td>4.4%</td><td>0.292</td></tr>
<tr><td>Gradient boosting</td><td>0.2374</td><td>6.3%</td><td>0.326</td></tr>
</table>
<ul>
<li>Boosting beat the GLM on all five seeds, by 1.8 to 2.2 points. The GLM has no interactions and neither model was tuned much, so I would not call boosting necessary yet.</li>
<li>By predicted-risk decile, the riskiest tenth of policies claims 8.2 times as often as the safest under boosting (5.5 times under the GLM). Both models are close to calibrated overall: predicted over actual claims is 0.995 to 0.997.</li>
</ul>
<h2>A new market: holding out regions</h2>
<p>The 22 regions are split into five folds and each fold's regions are held out together. The Region feature is dropped in both arms so only the split differs.</p>
<table>
<tr><th>split</th><th>model</th><th>gain over constant</th><th>predicted / actual by fold</th></tr>
<tr><td>Random 5-fold</td><td>Boosting</td><td>6.2%</td><td>0.974 to 1.029</td></tr>
<tr><td>Held-out regions</td><td>Boosting</td><td>6.1%</td><td>0.904 to 1.071</td></tr>
<tr><td>Random 5-fold</td><td>GLM</td><td>4.2%</td><td>0.974 to 1.025</td></tr>
<tr><td>Held-out regions</td><td>GLM</td><td>4.2%</td><td>0.908 to 1.104</td></tr>
</table>
<p>Ranking survives the move to unseen regions. The overall level does not: fold-level error widens from about 3% to about 10%, because regions differ in base claim rate and the features do not explain it.
A model entering a new market would need its level recalibrated on early local claims.</p>
<h2>Severity and pure premium</h2>
<ul>
<li>A Gamma GLM on claim amounts, with claims capped at the 99.9th percentile of the training claims (EUR 182,014). The top 1% of claims make up 38% of total cost.</li>
<li>Predicted total cost over actual cost on held-out policies: 1.035 (GLM frequency) and 1.042 (boosting frequency).</li>
<li>Ranking by pure premium gave Gini 0.301 and 0.348, against 0.303 and 0.355 for frequency alone. The severity model added nothing to ranking in this run. One split only.</li>
</ul>
<h2>Policy id order is not time</h2>
<p>Claim rate falls across fifths of the policy id range, from 0.084 to 0.066 claims per year. Trained on the first 80% of ids and tested on the last 20%, both models over-predict by 14%.
Nothing in the documentation says ids follow signup order, so this is a pattern to guard against and not a finding about drift.</p>
<h2>Not done</h2>
<p>Real time-based validation, tuned models or a GLM with interactions, a check of whether the 4.3% of policies with duplicate feature rows change the results, a demand model, price optimisation, and any fairness or regulatory review.
The test suite has 8 tests on synthetic data with known rates, and a GitHub Actions workflow is set up to run them.</p>
"""
proj("motor.html", "Motor insurance pricing: claim frequency, severity and a new-market test", "Personal project, public data", "Motor_pricing", motor)

# ---------------------------------------------------------------- ad variant studio
adstudio = """
<div class="note">The model parts are mocked. No image or video model is called, no real ad has been generated, and no real users have used the tool.
The numbers below describe the pipeline, not any model.</div>
<h2>What it is</h2>
<p>An internal-tool sketch for a mobile game creative team. One ad brief goes in. A batch of ad variants (hook, short video script, shot list, playable-ad config) comes out.
Variants that break a rule are rejected with a reason, and every run is written to a SQLite usage log so the team can see how the tool is used.
I built it to practise one job: put an AI tool in front of non-engineers, keep the output checkable, and measure whether people use it.</p>
<h2>How it works</h2>
<ul>
<li>A <b>text backend</b> proposes variants. A mock backend (deterministic templates with planted flaws) is the default. Ollama and OpenAI-compatible backends exist and are tested with scripted replies only.</li>
<li><b>Rules</b> check every variant: hook length (at most 12 words), banned claims, platform duration limits. The rule lists are working examples, not any platform's policy.</li>
<li>Rejected variants are <b>refilled</b> for up to three rounds, so a request can still come back full.</li>
<li>Interfaces: a CLI, a FastAPI web form, and a usage report. A Docker file is included but the image has not been built.</li>
</ul>
<h2>What is measured</h2>
<p>300 simulated briefs, with 25% of mock variants given a planted flaw.</p>
<table>
<tr><th>measurement</th><th>one round</th><th>up to three rounds</th></tr>
<tr><td>Requests fully filled</td><td>21%</td><td>90%</td></tr>
<tr><td>Variants that pass the rules</td><td>74.6%</td><td>74.3%</td></tr>
</table>
<ul>
<li>The pass rate follows from the planted-flaw setting, so it says nothing about real model output. The useful result is the first row: refilling lifts fully filled requests from 21% to 90%.</li>
<li>Simulated usage runs are stored with a synthetic flag and can be excluded from the report.</li>
</ul>
<h2>Not measured</h2>
<p>Output quality, ad performance, whether any creative would use it, the behaviour of any real text, image or video model, and cost.
Next steps are to run a live model through the same rules and compare rejection rates with the mock numbers, and to record which variants a creative actually picks.</p>
<p>The test suite has 39 tests, and CI runs lint, the tests and the mock evaluation.</p>
"""
proj("ads.html", "Ad Variant Studio: brief to checked ad variants with a usage log", "Personal project", "Ad_Variant_Studiio", adstudio)

# ---------------------------------------------------------------- MLOps
mlops = """
<h2>What it is</h2>
<p>A containerised MLOps pipeline for detecting manufacturing defects in industrial castings, built for the DA5402 final project.
A CNN classifies casting images as OK or defective, and the system around it handles data versioning, experiment tracking, deployment, serving and monitoring.</p>
<h2>Architecture</h2>
<ul>
<li><b>Loose coupling:</b> a Streamlit front end talks to a FastAPI gateway, which talks to a TorchServe inference engine.</li>
<li><b>Training and tracking:</b> a training script logs hyperparameters, metrics and artifacts to MLflow. The model is a small CNN (two convolution blocks and two fully connected layers).</li>
<li><b>Data pipeline:</b> DVC versions the raw data; Airflow DAGs preprocess images (resize to 224x224, with error handling for corrupt files) and augment them.</li>
<li><b>Deployment:</b> a custom orchestrator, <code>deploy.py</code>, fetches the best weights from MLflow, packages a TorchServe archive and restarts the serving container.</li>
<li><b>Observability:</b> Prometheus scrapes service metrics, Grafana shows dashboards, and Alertmanager sends email alerts for a service that is down and for a high error rate.</li>
<li><b>Interface:</b> the Streamlit app has a live inference tab and an exploratory data analysis tab with class balance and brightness distributions, to spot data drift.</li>
<li><b>Tests:</b> unit tests for the model and API, an integration test for the gateway-to-server path, and an end-to-end test.</li>
</ul>
<h2>Result</h2>
<p>On the validation set (780 images) the confusion matrix gives 682 correct predictions, 87.4% accuracy. Defective castings are caught more often than good ones are passed:
457 of 485 defective images were flagged (94.2%), and 225 of 295 OK images were passed (76.3%).</p>
<img src="assets/mlops_confusion_matrix.png" alt="Validation confusion matrix">
<h2>Screenshots</h2>
<img src="assets/mlops_ui_result.png" alt="Streamlit prediction result">
<img src="assets/mlops_grafana_dashboard.png" alt="Grafana dashboard">
<img src="assets/mlops_mlflow_runs.png" alt="MLflow runs">
<img src="assets/mlops_dvc_dag.png" alt="DVC pipeline graph">
<h2>Notes</h2>
<p>The repository's README states that generative AI (Google Gemini) was used for troubleshooting Docker configuration, structuring documentation and refining the deployment script,
and that all suggestions were reviewed and tested.</p>
"""
proj("mlops.html", "Casting defect detection: an end-to-end MLOps pipeline", "DA5402 final project, IIT Madras", "MLOps_AI", mlops)

# ---------------------------------------------------------------- captioning
cap = """
<h2>What it is</h2>
<p>A Streamlit web application that generates captions for uploaded images with the Salesforce BLIP vision-language model, surrounded by a full monitoring stack
so that both the model service and the machine it runs on can be observed.</p>
<h2>Stack</h2>
<ul>
<li><b>App:</b> Streamlit and Hugging Face Transformers (BLIP base). Supports single images and bulk upload.</li>
<li><b>Instrumentation:</b> the Python <code>prometheus_client</code> exposes custom metrics: images processed (counter), active requests (gauge), inference latency (histogram), inference errors (counter), and model memory use (gauge).</li>
<li><b>Infrastructure metrics:</b> Prometheus Node Exporter for CPU, memory and disk.</li>
<li><b>Alerting:</b> Prometheus rules feed Alertmanager, which sends email. Rules cover an instance being down for 1 minute (critical), CPU above 80% for 2 minutes, and available memory below 15% for 2 minutes.</li>
<li><b>Dashboards:</b> Grafana, with the exported dashboard JSON in the repository.</li>
<li><b>Operations:</b> setup, start and stop shell scripts so the stack can be reproduced on a Linux machine.</li>
</ul>
<p>The repository includes the proof files for the assignment: dashboard export, screenshots and a recording of a bulk-upload test.</p>
"""
proj("captioning.html", "Image captioning web app with an SRE monitoring stack", "Course assignment, IIT Madras", "LiveImageCaptioning", cap)

# ---------------------------------------------------------------- NMT
nmt = """
<h2>What it is</h2>
<p>The Transformer from "Attention Is All You Need", written from scratch in PyTorch for German to English translation on Multi30k
(29k training, 1,014 validation and 1,000 test sentence pairs). Attention is built from <code>nn.Linear</code> layers; <code>nn.MultiheadAttention</code> is not used.</p>
<h2>Model</h2>
<ul>
<li>About 10 million parameters: model width 256, 3 encoder and 3 decoder layers, 8 heads, feed-forward width 512, dropout 0.3, post-LayerNorm as in the paper.</li>
<li>Sinusoidal positional encoding, Noam learning-rate schedule with 2,000 warmup steps, label smoothing 0.1, early stopping with patience 10.</li>
<li>spaCy tokenisation; vocabularies built from the training split only (about 7,853 German and 5,893 English tokens).</li>
<li>Checkpoint averaging of the top five checkpoints, and beam search (size 8) for evaluation.</li>
</ul>
<h2>Results</h2>
<p>About 37 BLEU on the test set with greedy decoding, which is what the autograder used. In my own runs the best configuration reached 40.50 BLEU with beam search.</p>
<h2>Five ablations, tracked in Weights &amp; Biases</h2>
<table>
<tr><th>experiment</th><th>finding</th></tr>
<tr><td>Noam schedule against fixed learning rate</td><td>Noam converges faster and scores higher (about 37 against 35 BLEU), because warmup stabilises self-attention from random initialisation.</td></tr>
<tr><td>Removing the 1/sqrt(d_k) scaling</td><td>Q and K gradient norms are higher and noisier from softmax saturation; BLEU drops about 3 points.</td></tr>
<tr><td>Attention heatmaps and head specialisation</td><td>Heads specialise. Three of eight are redundant (37.5%), one anchors on the start token, one is local and diagonal, one is semantic.</td></tr>
<tr><td>Sinusoidal against learned positional encoding</td><td>Sinusoidal scores about 37 against about 34 BLEU, and can in principle extrapolate to longer sequences.</td></tr>
<tr><td>Label smoothing 0.1 against 0.0</td><td>Smoothing lowers confidence (about 0.63 against 0.71), raises perplexity and improves BLEU by about 2 points.</td></tr>
</table>
<img src="assets/nmt_noam_lr_curve.png" alt="Noam learning rate curve">
"""
proj("nmt.html", "Transformer for German to English translation, from scratch", "DA6401 Assignment 3, IIT Madras", "DL_A3", nmt,
     ' &middot; <a href="https://api.wandb.ai/links/k-indian-institute-of-technology-madras/lj2qdjxn">W&amp;B report</a>')

# ---------------------------------------------------------------- pets
pets = """
<h2>What it is</h2>
<p>A multi-task deep learning pipeline on the Oxford-IIIT Pet dataset, built on a VGG11 backbone implemented in PyTorch. It covers four tasks:</p>
<ol>
<li>37-class breed classification.</li>
<li>Single-object bounding-box localisation, trained with an IoU loss.</li>
<li>Trimap segmentation (foreground, background, boundary) with a U-Net style decoder, trained with cross-entropy plus Dice loss.</li>
<li>A unified model that combines the three heads on one shared encoder.</li>
</ol>
<h2>Details</h2>
<ul>
<li>Batch normalisation and a custom inverted-dropout layer (<code>nn.Dropout</code> is not used) are built into the encoder, so their effect can be tested.</li>
<li>Experiments: effect of batch normalisation, effect of dropout probability (0.0, 0.2, 0.5), and freezing strategies for the segmentation encoder (frozen, partial fine-tune, full fine-tune).</li>
<li>All runs are tracked in Weights &amp; Biases; the repository has one script per experiment.</li>
<li>The README also lists common failures, for example localisation IoU stuck at 0.00 when the encoder is frozen.</li>
</ul>
<p>Numerical results are in the W&amp;B report linked above, not in the repository README, so none are quoted here.</p>
"""
proj("pets.html", "Multi-task pet perception with VGG11", "DA6401 Assignment 2, IIT Madras", "DA6401_Assignmment_2", pets,
     ' &middot; <a href="https://api.wandb.ai/links/k-indian-institute-of-technology-madras/8n0x53jy">W&amp;B report</a>')

# ---------------------------------------------------------------- MLP
mlp = """
<h2>What it is</h2>
<p>A fully connected neural network built with NumPy only: layers, activations, optimisers, losses and backpropagation, trained on MNIST and Fashion-MNIST,
with a command-line interface and Weights &amp; Biases sweeps for tuning.</p>
<h2>Components</h2>
<ul>
<li><b>Optimisers:</b> SGD, momentum, Nesterov accelerated gradient, RMSprop.</li>
<li><b>Activations:</b> ReLU, sigmoid, tanh, softmax. <b>Losses:</b> cross-entropy and mean squared error.</li>
<li><b>Initialisation:</b> random and Xavier. <b>Regularisation:</b> L2 weight decay.</li>
</ul>
<h2>Experiments</h2>
<p>One script each for: optimiser comparison, vanishing gradients (deep sigmoid against ReLU network), weight-initialisation symmetry, loss comparison (MSE against cross-entropy),
dead neurons, gradient checking, error analysis, and transfer from MNIST to Fashion-MNIST.</p>
<h2>Best model</h2>
<p>The best configuration from the sweep: momentum optimiser, learning rate about 0.071, one hidden layer of 128 units, ReLU, Xavier initialisation, cross-entropy, batch size 64, 15 epochs on MNIST.
Saved test results: accuracy 0.9816, precision 0.9816, recall 0.9815, F1 0.9815.</p>
"""
proj("mlp.html", "Neural network from scratch in NumPy", "DA6401 Assignment 1, IIT Madras", "DA6401_Assignment1", mlp,
     ' &middot; <a href="https://api.wandb.ai/links/kowshikisme-indian-institute-of-technology-madras/0kp9pl6g">W&amp;B report</a>')

# ---------------------------------------------------------------- 3DGS
gs = """
<h2>What it is</h2>
<p>An entry to the EE5178 3D Gaussian Splatting super-resolution challenge on Kaggle: reconstruct high-resolution novel views of a scene from low-resolution multi-view images.
The score is 0.5 x SSIM + 0.5 x (PSNR / 30). My team was Eternal Pixels.</p>
<h2>Pipeline in the repository</h2>
<ol>
<li>Run COLMAP structure-from-motion on the scenes that come without a sparse reconstruction (aeroplane, cycle, face, still3).</li>
<li>Upscale all training images 4 times with a super-resolution model (the repository's pipeline uses Real-ESRGAN).</li>
<li>Train 3D Gaussian Splatting for 30,000 iterations per scene on the upscaled images.</li>
<li>Render the held-out test views and package the submission.</li>
</ol>
<h2>Result</h2>
<p>My final submission reached rank 10 with a score of 0.77. It used SwinIR for super-resolution, pycolmap structure-from-motion on the upscaled images, a structural-similarity loss weight of 0.4 and 7,000 training iterations.
The repository holds the earlier Real-ESRGAN pipeline and a baseline (7,000 iterations, no super-resolution; bike scene 18.68 dB test PSNR), so it does not match the final configuration.</p>
"""
proj("gs3d.html", "3D Gaussian Splatting super-resolution", "EE5178 Kaggle competition, IIT Madras", "CV_Project", gs)

# ---------------------------------------------------------------- IR
ir = """
<h2>What it is</h2>
<p>A search engine for the Cranfield collection (aerodynamics abstracts, with queries and relevance judgements), built as the CS6370 natural language processing project.</p>
<h2>Pipeline</h2>
<ul>
<li>Text processing modules: sentence segmentation, tokenisation, inflection reduction and stopword removal, each with unit tests.</li>
<li>Ranking in this repository: BM25 (k1 = 1.5, b = 0.75) for the first pass, Rocchio pseudo-relevance feedback to expand the query, then BM25 again for the final ranking.</li>
<li>Evaluation: precision, recall, F-score, nDCG and MAP at k, plus MRR, over all Cranfield queries, with a plot.</li>
</ul>
<img src="assets/ir_eval_plot.png" alt="Evaluation metrics against k on Cranfield">
<h2>Later systems</h2>
<p>The repository holds the base model. In the later project report, a dense system built on E5-small-v2 with a contrastive objective reached MAP@10 of 0.4111, the best of the systems I compared. That system is not in this repository.</p>
"""
proj("ir.html", "Information retrieval on the Cranfield collection", "CS6370 NLP project, IIT Madras", "NLP_Project", ir)

# ---------------------------------------------------------------- skills
skills = """
<h1>Skills</h1>
<table>
<tr><th>area</th><th>what I have used, and where</th></tr>
<tr><td>Languages</td><td>Python (all projects); shell scripting; LaTeX for reports</td></tr>
<tr><td>Deep learning</td><td>PyTorch: Transformers from scratch, VGG11 multi-task, 1-D temporal detectors, adapters on frozen DINOv3 features. NumPy-only networks.</td></tr>
<tr><td>Computer vision</td><td>Surgical video detection, classification, localisation, segmentation, 3D Gaussian Splatting, super-resolution</td></tr>
<tr><td>NLP and retrieval</td><td>BM25, TF-IDF, rank fusion, query expansion, retrieval-augmented generation, neural translation, retrieval evaluation</td></tr>
<tr><td>MLOps</td><td>MLflow, DVC, Airflow, Docker and Docker Compose, TorchServe, FastAPI, Prometheus, Grafana, Alertmanager, Weights &amp; Biases</td></tr>
<tr><td>Evaluation practice</td><td>Floors and baselines, noise and selection-bias checks, cross-site transfer, label audits, ablations</td></tr>
<tr><td>Compute</td><td>Slurm GPU cluster work (V100) for the thesis</td></tr>
</table>
"""
page("skills.html", "Skills", skills)

# ---------------------------------------------------------------- contact
contact = f"""
<h1>Contact</h1>
<ul>
<li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li>
<li>LinkedIn: <a href="{LINKEDIN}">{LINKEDIN}</a></li>
<li>GitHub: <a href="{GITHUB}">{GITHUB}</a></li>
</ul>
<p>I am looking for entry-level AI, machine learning and data science roles and am open to relocation.</p>
"""
page("contact.html", "Contact", contact)

print("built")
