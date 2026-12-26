"""Builds every page of the site. Edit the text here, then run: python3 tools/build.py"""
from pathlib import Path
ROOT=Path(__file__).resolve().parent.parent
from hashlib import md5
def ver(f):
    """Changes whenever the file does, so browsers never pair a new page with an old stylesheet."""
    return md5((ROOT/f).read_bytes()).hexdigest()[:8]
from urllib.parse import quote
from html import escape as e
def P(x,d,h=0): return f"{x+80*d:.0f},{250-50*d-h:.0f}"
def poly(pts,f): return f'<polygon points="{" ".join(pts)}" fill="{f}"/>'
def block(x1,x2,h,front,top,side,b=0,d1=.12,d2=.88):
    return (poly([P(x1,d1,b),P(x2,d1,b),P(x2,d1,h+b),P(x1,d1,h+b)],front)+poly([P(x1,d1,h+b),P(x2,d1,h+b),P(x2,d2,h+b),P(x1,d2,h+b)],top)
      +poly([P(x2,d1,b),P(x2,d2,b),P(x2,d2,h+b),P(x2,d1,h+b)],side))
def slab(y1,y2,f,s): return f'<rect x="40" y="{y1}" width="460" height="{y2-y1}" fill="{f}"/>'+poly([f"500,{y1}",f"580,{y1-50}",f"580,{y2-50}",f"500,{y2}"],s)
def film(c,f,t,s,l): return f'<g class="state {c}">'+block(188,352,14,f,t,s)+f'<text x="{(188+352)/2+40}" y="{250-25-14+7}" text-anchor="middle" fill="#17150d">{l}</text></g>'
h2=lambda x,y,c:f'<g class="fall {c}"><circle cx="{x}" cy="{y}" r="11" fill="#fff" stroke="#1535a8" stroke-width="3"/><circle cx="{x+16}" cy="{y+4}" r="11" fill="#fff" stroke="#1535a8" stroke-width="3"/></g>'
co=lambda x,y,c:f'<g class="fall {c}"><circle cx="{x-19}" cy="{y}" r="11" fill="#f0280f"/><circle cx="{x+19}" cy="{y}" r="11" fill="#f0280f"/><circle cx="{x}" cy="{y}" r="13" fill="#33474d"/></g>'
ray=lambda x,y,c:f'<g class="fall {c}"><path d="M{x} {y-34}q14 8 0 17t0 17t0 17t0 17" fill="none" stroke="#6a1fe0" stroke-width="6" stroke-linecap="round"/><path d="M{x-9} {y+30}l9 14l9-14z" fill="#6a1fe0"/></g>'
svg=f'''<svg viewBox="20 28 580 440" role="img" aria-label="Cutaway drawing of a gallium nitride transistor: source and drain contacts, a sensing layer between them, and an electron channel under the aluminium gallium nitride barrier">
<ellipse cx="315" cy="452" rx="280" ry="14" fill="#10252b" opacity=".16"/>
{slab(384,446,"#6b6f86","#4c5068")}{slab(290,384,"#2450e8","#1535a8")}{slab(250,290,"#6fc0ff","#3d95ea")}
{poly([P(40,0),P(500,0),P(500,1),P(40,1)],"#bfe2ff")}
<path d="M44 294H500L580 244" fill="none" stroke="#fff" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round" class="flow"/>
<g fill="#17150d"><text x="58" y="277">AlGaN barrier</text></g><g fill="#fff"><text x="490" y="326" text-anchor="end">Electron channel</text><text x="58" y="360">Gallium nitride</text><text x="58" y="422">Substrate</text></g>
{block(58,152,36,"#e08a00","#ffbe2e","#b56a00")}{film("h2","#b9bfcc","#f4f6fa","#8b93a5","Palladium")}{film("co2","#0fae7c","#3fe0a8","#0b8760","Boron nitride")}{film("ray","#e02a83","#ff7dba","#ad1762","BST film")}{block(388,482,36,"#e08a00","#ffbe2e","#b56a00")}
<g fill="#17150d" text-anchor="middle"><text x="145" y="196">Source</text><text x="475" y="196">Drain</text></g>
<g class="state h2">{h2(240,96,"")}{h2(306,78,"b")}{h2(366,104,"c")}<text x="420" y="104" fill="#10252b">H<tspan dy="6" font-size=".7em">2</tspan><tspan dy="-6"> gas</tspan></text></g><g class="state co2">{co(240,96,"")}{co(310,76,"b")}{co(376,104,"c")}<text x="420" y="104" fill="#10252b">CO<tspan dy="6" font-size=".7em">2</tspan><tspan dy="-6"> gas</tspan></text></g><g class="state ray">{ray(244,96,"")}{ray(310,84,"b")}{ray(374,100,"c")}<text x="420" y="104" fill="#10252b">Gamma rays</text></g>
</svg>'''
def only(k,label):
    """The device drawing with one target only, for the home page."""
    import re
    out=svg
    for o in ("h2","co2","ray"):
        if o!=k: out=re.sub(rf'<g class="state {o}">.*?</g>(?=<g class="state|<polygon|\n)','',out,flags=re.S)
    return re.sub('aria-label="[^"]*"',f'aria-label="{label}"',out,count=1)
sensors=[("h2","Transistor with a palladium layer and hydrogen molecules landing on it","Hydrogen","A palladium layer detects down to 0.5 ppm at room temperature."),
("co2","Transistor with a boron nitride layer and carbon dioxide molecules landing on it","Carbon dioxide","A boron nitride layer gives a 56% response at 100 ppm."),
("ray","Transistor with a barium strontium titanate film and gamma rays striking it","Gamma rays","A barium strontium titanate (BST) film traps charge under radiation.")]
G=lambda t:"https://scholar.google.com/scholar?q="+quote('"'+t+'"')
pubs=[
(2026,"journal","Machine Learning-Enabled ZnS/In2O3 Heterojunction Sensors for ppb-Level Room-Temperature Hydrogen Detection","S. Barala, V. Pandey, A. Kumar, A. Kumar, M. Kwoka-Czornik, A. Gupta, M. Kumar","ACS Sensors, 11(11), 11343-11355","https://doi.org/10.1021/acssensors.6c03864"),
(2026,"first journal","Real-Time Hydrogen Monitoring via Pd/g-C3N4 Functionalized HEMT Sensor with IoT Connectivity and Machine Learning Forecasting","V. Pandey, A. Kumar, S. P. Bharath, C. B. Auti, P. Kumar, A. Gupta, S. Tripathy, M. Kumar","Sensors and Actuators B: Chemical, 450, 139217","https://doi.org/10.1016/j.snb.2025.139217"),
(2026,"first journal","Radiation-Induced Charge Trapping Effect in BST/AlGaN/GaN Transistor: Gamma-ray Dosimeter","V. Pandey, V. Gupta, C. B. Auti, N. Jingar, P. Kumar, S. Sahu, A. Gupta, S. Tripathy, S. S. Barala, M. Kumar","ACS Applied Electronic Materials, 8(17), 7568-7579","https://doi.org/10.1021/acsaelm.6c01298"),
(2026,"journal","IoT-Integrated rGO@Ti3C2Tx MXene-based Ammonia Sensors: A DFT Mechanistic Insight for Real-Time Monitoring","S. Kumar, J. R. G. Quispe, V. Pandey, S. Goswami, J. Mishra, M. M. Ganaie, P. A. da S. Autreto, C. S. Tiwary, M. Kumar","Nanoscale, 18(31), 16694-16709","https://doi.org/10.1039/D6NR01875K"),
(2025,"journal","Ultrasensitive Detection of Hg2+ Ions with CVD-Grown MoS2 Functionalized MgZnO/CdZnO HEMT","S. Chaudhary, B. Mahapatra, V. Pandey, C. Patel, M. Dubey, M. Kumar, S. Mukherjee","IEEE Sensors Journal, 25(2), 2048-2055","https://doi.org/10.1109/JSEN.2024.3504842"),
(2024,"first journal","Pd/AlGaN/GaN HEMT-Based Room Temperature Hydrogen Gas Sensor","V. Pandey, A. Kumar, A. S. Razeen, A. Gupta, S. Tripathy, M. Kumar","IEEE Sensors Journal, 24(24), 40409-40416","https://doi.org/10.1109/JSEN.2024.3487877"),
(2024,"first conf","IoT-Enabled hBN/AlGaN/GaN HEMT for Carbon Dioxide Monitoring","V. Pandey, A. Gupta, S. Tripathy, M. Kumar","IEEE Sensors Conference, Kobe, Japan, pp. 1-4","https://doi.org/10.1109/SENSORS60989.2024.10784655"),
(2023,"journal","Room Temperature Operated Flexible La-ZnO/MWCNTs Sensor for ppb Level Carbon Monoxide Detection","G. Verma, V. Pandey, M. Islam, M. Kumar, A. Gupta","Journal of Micromechanics and Microengineering, 33(9), 095003","https://doi.org/10.1088/1361-6439/ace4d5"),
(2022,"journal","Recent Progress on Group III Nitride Nanostructure-Based Gas Sensors","N. Sharma, V. Pandey, A. Gupta, S. T. Tan, S. Tripathy, M. Kumar","Journal of Materials Chemistry C, 10(34), 12157-12190","https://doi.org/10.1039/D2TC02103J"),
(2020,"conf","Non-Dynamic Power Reduction Techniques for Digital VLSI Circuits: Classification and Review","A. Kumari, V. Pandey","International Conference on Computational Performance Evaluation, pp. 579-583","https://doi.org/10.1109/ComPE49325.2020.9200156"),
(2014,"first conf","BER Performance Simulation in a Multi-user MIMO TAS/MRC Nakagami-m Channel using BPSK, QPSK, and QAM","V. Pandey, N. K. Singh","International Conference on Communication and Signal Processing, pp. 1494-1498","https://doi.org/10.1109/ICCSP.2014.6950098")]
sub=lambda t:e(t).replace("C3N4","C<sub>3</sub>N<sub>4</sub>").replace("Ti3C2Tx","Ti<sub>3</sub>C<sub>2</sub>T<sub>x</sub>").replace("In2O3","In<sub>2</sub>O<sub>3</sub>").replace("Hg2+","Hg<sup>2+</sup>").replace("MoS2","MoS<sub>2</sub>")
plist="\n".join(f'<li data-k="{k}"><time>{y}</time><div><a href="{e(u or G(t))}">{sub(t)}</a><p>{e(a).replace("V. Pandey","<b>V. Pandey</b>")}</p><p>{e(j).replace("-","&ndash;") if "pp." in j or ")," in j else e(j)}</p></div></li>' for y,k,t,a,j,u in pubs)
rows=lambda L:'<ul class="rows">'+"".join(f'<li><span>{a}</span><div>{b}{f"<p>{c}</p>" if c else ""}</div></li>' for a,b,c in L)+'</ul>'
stat=lambda L:'<dl class="stats">'+"".join(f'<div><dt>{b}</dt><dd>{a}</dd></div>' for a,b in L)+'</dl>'
social='<a class="scholar" href="https://scholar.google.com/citations?user=B01Kh2AAAAAJ">Google Scholar</a><a class="linkedin" href="https://www.linkedin.com/in/vikaspnd">LinkedIn</a><a class="youtube" href="https://www.youtube.com/@vikasp">YouTube</a>'
ids='<div class="links ids"><a href="https://orcid.org/0000-0001-5087-6287">ORCID</a><a href="https://www.scopus.com/authid/detail.uri?authorId=59675475600">Scopus</a><a href="https://www.researchgate.net/profile/Vikas-Pandey-21">ResearchGate</a></div>'

SCHOLAR={"read":"26 December 2026","citations":132,"h":6,"i10":5,
 "years":[(2021,1),(2022,2),(2023,10),(2024,18),(2025,31),("2026",68)]}
# (month, kind, headline, detail, link)
news=[
("October 2026","Paper","Accepted in ACS Sensors","Machine Learning-Enabled ZnS/In2O3 Heterojunction Sensors for ppb-Level Room-Temperature Hydrogen Detection. I did the machine learning analytics.","https://doi.org/10.1021/acssensors.6c03864"),
("September 2026","Position","Joined BioCyTiH Foundation, BITS Pilani, Goa Campus","I started as Project Scientist II.",""),
("September 2026","PhD","Defended my PhD at IIT Jodhpur","With thanks to my supervisors, Prof. Mahesh Kumar and Prof. Ankur Gupta.",""),
("August 2026","Paper","Accepted in ACS Applied Electronic Materials","Radiation-Induced Charge Trapping Effect in BST/AlGaN/GaN Transistor: Gamma-ray Dosimeter.","https://doi.org/10.1021/acsaelm.6c01298"),
("July 2026","Paper","Accepted in Nanoscale","IoT-Integrated rGO@Ti3C2Tx MXene-based Ammonia Sensors. I did the IoT integration.","https://doi.org/10.1039/D6NR01875K"),
("June 2026","Patent","Indian patent application filed","System and Method for Gas Detection using Functionalized AlGaN/GaN HEMT with IoT Integration.",""),
("June 2026","Talk","2D MatTech Global 2026, IIT Indore","IoT-Integrated 2D-Material Functionalized AlGaN/GaN HEMT for Multifunctional Sensing.",""),
("February 2026","Award","Student Research Forum Award Runner Up, IEEE APSCON","New Delhi, for work on machine learning and connected GaN sensors for gas and radiation.",""),
("November 2025","Paper","Published in Sensors and Actuators B: Chemical","Real-Time Hydrogen Monitoring via Pd/g-C3N4 Functionalized HEMT Sensor with IoT Connectivity and Machine Learning Forecasting.","https://doi.org/10.1016/j.snb.2025.139217"),
("March 2025","Patent","Indian patent application filed","A Radiation Dosimeter Based on AlGaN/GaN High Electron Mobility Transistor (HEMT) Structure.",""),
("December 2024","Talk","MRS Fall Meeting, Boston","Poster on boron nitride functionalized transistors for carbon dioxide sensing.","https://mrs.org/meetings-events/annual-meetings/archive/meeting/presentations/view/2024-fall-meeting/2024-fall-meeting-4180088"),
("November 2024","Paper","Published in IEEE Sensors Journal","Ultrasensitive Detection of Hg2+ Ions with CVD-Grown MoS2 Functionalized MgZnO/CdZnO HEMT. I did the device fabrication and electrical characterization.","https://doi.org/10.1109/JSEN.2024.3504842"),
("October 2024","Talk","IEEE Sensors Conference, Kobe","IoT-Enabled hBN/AlGaN/GaN HEMT for Carbon Dioxide Monitoring.","https://doi.org/10.1109/SENSORS60989.2024.10784655"),
("October 2024","Paper","Published in IEEE Sensors Journal","Pd/AlGaN/GaN HEMT-Based Room Temperature Hydrogen Gas Sensor.","https://doi.org/10.1109/JSEN.2024.3487877"),
("July 2023","Paper","Published in Journal of Micromechanics and Microengineering","Room Temperature Operated Flexible La-ZnO/MWCNTs Sensor for ppb Level Carbon Monoxide Detection. I did the gas sensing measurements.","https://doi.org/10.1088/1361-6439/ace4d5"),
("December 2022","Award","ACS Engineering Best Poster Award","For a boron nitride carbon dioxide sensor at IUMRS-ICA, Jodhpur.",""),
("August 2022","Paper","Published in Journal of Materials Chemistry C","Recent Progress on Group III Nitride Nanostructure-Based Gas Sensors, a review. I contributed to the original draft and graphics.","https://doi.org/10.1039/D2TC02103J"),
("April 2022","Award","Selected for the Prime Minister Research Fellowship","Lateral entry, effective from January 2022. Doctoral fellowship from the Ministry of Education, Government of India.",""),
("March 2021","PhD","Joined IIT Jodhpur for my PhD","Supervised by Prof. Mahesh Kumar and Prof. Ankur Gupta.",""),
]
def pic(name,alt,cap=""):
    from PIL import Image
    w,h=Image.open(ROOT/"photos"/f"{name}.jpg").size
    return f'<figure><img src="photos/{name}.jpg" width="{w}" height="{h}" loading="lazy" alt="{alt}">{f"<figcaption>{cap}</figcaption>" if cap else ""}</figure>'
# photos shown on the updates page, by headline: (file name, description)
shots={
"Defended my PhD at IIT Jodhpur":[("phd-thesis-1","Vikas Pandey and a PhD supervisor holding the bound thesis"),("phd-thesis-2","Vikas Pandey and a second PhD supervisor holding the bound thesis")],
"2D MatTech Global 2026, IIT Indore":[("mattech-indore","Vikas Pandey beside a research poster at IIT Indore")],
"Student Research Forum Award Runner Up, IEEE APSCON":[("apscon-award","Vikas Pandey receiving a certificate on stage")],
"IEEE Sensors Conference, Kobe":[("kobe-talk","Vikas Pandey speaking at a podium beside a slide")],
"ACS Engineering Best Poster Award":[("iumrs-poster","Vikas Pandey beside a poster on a boron nitride carbon dioxide sensor"),("iumrs-award","Vikas Pandey receiving the poster award on stage")],
}
def newslist(L,photos=False):
    return '<ol class="news">'+"".join(f'<li><time>{d}</time><span class="kind">{k}</span><div><h3>{f"""<a href="{u}">{h}</a>""" if u else h}</h3><p>{sub(t)}</p>{"""<div class="shots">"""+"".join(pic(*x) for x in shots.get(h,[]))+"</div>" if photos and h in shots else ""}</div></li>' for d,k,h,t,u in L)+'</ol>'
top=max(v for _,v in SCHOLAR["years"])
chart='<ul class="years">'+"".join(f'<li><b>{v}</b><i style="height:{v/top*180:.0f}px"></i><span>{y}</span></li>' for y,v in SCHOLAR["years"])+'</ul>'
scholar=f'''<section class="band" id="citations"><div class="wrap"><h2>Research Metrics</h2><div class="work cite"><div>{stat([(SCHOLAR["citations"],"citations"),(SCHOLAR["h"],"h-index"),(SCHOLAR["i10"],"i10-index")])}
<p class="intro">Figures from my <a href="https://scholar.google.com/citations?user=B01Kh2AAAAAJ">Google Scholar profile</a>, read on {SCHOLAR["read"]}.</p>{ids}</div>
<figure class="bars"><h3>Citations per year</h3>{chart}<p class="src">2026 counts citations up to {SCHOLAR["read"]}.</p></figure></div></div></section>'''
NAV=[("research","Research"),("publications","Publications"),("updates","Updates"),("teaching","Teaching"),("experience","Experience")]
def page(name,title,desc,main):
    nav="".join(f'<a href="{n}.html"{" aria-current=page" if n==name else ""}>{t}</a>' for n,t in NAV)
    out=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" type="image/png" href="favicon.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..112,400..700&display=swap">
<link rel="stylesheet" href="style.css?v={ver("style.css")}"></head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="top bar"><div class="wrap"><b><a href="index.html">Vikas Pandey</a></b><nav aria-label="Pages">{nav}<a href="#contact">Contact</a></nav></div></header>
<main id="main">
{main}
</main>
<footer class="end bar" id="contact"><div class="wrap"><h2>Get in touch</h2><p>I am glad to hear about collaborations in sensing, nanofabrication and machine learning for devices.</p>
<div class="mails"><div><a class="mail" href="mailto:pandey.21@iitj.ac.in">pandey.21@iitj.ac.in</a></div><div><a class="mail" href="mailto:vikaspandey.res@gmail.com">vikaspandey.res@gmail.com</a></div></div><div class="links">{social}</div></div></footer>
<script src="script.js?v={ver("script.js")}"></script></body></html>
'''
    (ROOT/f"{name}.html").write_text(out)
def plain(h,intro,body): return f'<section class="band"><div class="wrap"><h1 class="ph">{h}</h1>{f"""<p class="intro">{intro}</p>""" if intro else ""}{body}</div></section>'

talks=[("June 2026","IoT-Integrated 2D-Material Functionalized AlGaN/GaN HEMT for Multifunctional Sensing","2D MatTech Global 2026, IIT Indore. Thesis presentation."),
("February 2026","ML-enhanced IoT-integrated AlGaN/GaN HEMT-based multifunctional sensors for gas and radiation detection","IEEE APSCON, New Delhi. Student Research Forum Award Runner Up."),
("December 2024","Hexagonal Boron Nitride Functionalized AlGaN/GaN High Electron Mobility Transistor for Enhanced Carbon Dioxide Sensing","MRS Fall Meeting, Boston, USA. Poster."),
("October 2024","IoT-Enabled hBN/AlGaN/GaN High Electron Mobility Transistor for Carbon Dioxide Monitoring","IEEE Sensors, Kobe, Japan. Oral."),
("December 2022","Hexagonal Boron Nitride AlGaN/GaN HEMT-based Carbon Dioxide Sensor","IUMRS-ICA, Jodhpur. ACS Engineering Best Poster Award."),
("December 2021","Graphitic Carbon Nitride functionalized AlGaN/GaN HEMT based Hydrogen Sensor","Indian Materials Conclave, MRSI, IIT Madras. Oral."),
("December 2021","Enhanced sensing performance of MoS<sub>2</sub> functionalized AlGaN/GaN HEMT for NO<sub>2</sub> gas sensing","IWPSD, IIT Delhi. Oral.")]
page("index","Vikas Pandey, PhD","Vikas Pandey builds gallium nitride (AlGaN/GaN HEMT) sensors for gases and radiation, with IoT readout and machine learning.",f'''<div class="hero"><div class="wrap"><div>
<h1>Vikas Pandey</h1>
<p class="lede">I build gallium nitride transistors that detect gases and radiation, and the connected electronics that turn their signals into live readings.</p>
<p class="now">Project Scientist II at BioCyTiH Foundation, BITS Pilani, Goa Campus. PhD from IIT Jodhpur as a Prime Minister Research Fellow.</p>
<div class="links"><a href="research.html">See my research</a><a href="#contact">Get in touch</a></div>
</div><img class="me" src="photo.jpg" width="762" height="762" alt="Portrait of Vikas Pandey"></div></div>
<section class="band"><div class="wrap"><h2>One transistor, three targets</h2><div class="trio3">{"".join(f'<figure class="device" data-s="{k}"><div>{only(k,a)}</div><figcaption><b>{t}</b>{c}</figcaption></figure>' for k,a,t,c in sensors)}</div><p class="more"><a href="research.html">How these sensors work</a></p></div></section>
<section class="band"><div class="wrap"><h2>Recent updates</h2><div class="gap">{newslist(news[:4])}</div><p class="more"><a href="updates.html">All updates</a></p></div></section>
<section class="band"><div class="wrap"><h2>What I work on</h2><div class="trio three"><div><h3><a href="research.html">Gas and radiation sensors</a></h3><p>Transistors that detect hydrogen, carbon dioxide and gamma rays, each tuned by the layer on its surface.</p></div><div><h3><a href="publications.html">Papers and patents</a></h3><p>Eight journal articles, three conference papers and two Indian patent applications.</p></div><div><h3><a href="teaching.html">Teaching</a></h3><p>NPTEL sessions on microsensors, fabrication and Python, and a full semester course in Bihar.</p></div></div><p class="aside">Outside the lab I enjoy poetry and working through ideas with students.</p></div></section>''')

page("research","Research | Vikas Pandey","AlGaN/GaN HEMT sensors for hydrogen, carbon dioxide and gamma radiation, with published results and citation metrics.",f'''<div class="hero"><div class="wrap"><div>
<h1 class="ph">One transistor, many targets</h1>
<p class="lede">Current in an AlGaN/GaN transistor flows in a thin sheet of electrons just below the surface, so anything that lands on top changes it.</p>
<p class="now">I choose the surface layer to decide what the device responds to, fabricate it in the cleanroom, and connect it to a readout that works outside the lab.</p>
</div><figure class="device" data-s="h2">{svg}
<div class="pick" role="group" aria-label="What the transistor senses"><button id="pick-h2" data-s="h2" aria-pressed="true">Hydrogen</button><button id="pick-co2" data-s="co2" aria-pressed="false">Carbon dioxide</button><button id="pick-ray" data-s="ray" aria-pressed="false">Gamma rays</button></div>
<p class="say" id="say" aria-live="polite">A palladium layer catches hydrogen. The published device responds in 29 seconds to 10 ppm and detects down to 0.5 ppm at room temperature.</p></figure></div></div>
<section class="band"><div class="wrap"><h2>From chip to instrument</h2><p class="intro">I designed and fabricated the transistors for my PhD, then connected them to readout electronics.</p><div class="photos four">{pic("hemt-chip","Small rectangular chip with gold contacts on a white cloth","Fabricated transistor chip")}{pic("cleanroom","MJB mask aligner with its microscope and control panel, lit by yellow light","MJB mask aligner for photolithography")}{pic("iot-board","Breadboard with a microcontroller, sensors and a small lit display","IoT readout with live gas, temperature and humidity")}{pic("dosimeter","Handheld box labelled gamma-ray dosimeter with a lit display","Gamma-ray dosimeter prototype")}</div></div></section>
<section class="band"><div class="wrap"><div class="work"><div class="lead"><h3>Hydrogen sensing at room temperature</h3><p>Hydrogen leaks need to be caught early and without a heated sensor. Sputtered palladium nanoparticles between source and drain give a fast, selective response that holds from 20 to 75&nbsp;°C, with wireless monitoring through an ESP32 board.</p>
{stat([("0.5 ppm","lowest level detected"),("29 s","response to 10 ppm"),("52 s","recovery")])}
<p class="src"><a href="https://doi.org/10.1109/JSEN.2024.3487877">IEEE Sensors Journal, 2024</a>. <a href="https://doi.org/10.1016/j.snb.2025.139217">A 2026 paper in Sensors and Actuators B</a> adds a graphitic carbon nitride layer and machine learning forecasting.</p></div>
<figure class="bars"><h3>It answers to hydrogen and mostly ignores the rest</h3><ul>{"".join(f'<li><span>{g}</span><i style="--v:{v/33*100:.1f}%">{v:g}%</i></li>' for g,v in [("H<sub>2</sub>",33),("SO<sub>2</sub>",6.5),("CO<sub>2</sub>",4),("NH<sub>3</sub>",3),("H<sub>2</sub>S",2),("NO<sub>2</sub>",1.5)])}</ul><p class="src">Approximate sensor response to each gas, from the same paper.</p></figure></div>
<div class="trio"><div><h3>Carbon dioxide with boron nitride</h3><p>Exfoliated hexagonal boron nitride on the transistor surface improves selectivity to CO<sub>2</sub>, with an ESP32 module for live environmental monitoring.</p>{stat([("56%","response at 100 ppm"),("1&ndash;100 ppm","detection range")])}<p class="src"><a href="https://mrs.org/meetings-events/annual-meetings/archive/meeting/presentations/view/2024-fall-meeting/2024-fall-meeting-4180088">MRS Fall Meeting, 2024</a>, and <a href="https://doi.org/10.1109/SENSORS60989.2024.10784655">IEEE Sensors, Kobe, 2024</a>.</p></div>
<div><h3>Gamma-ray dosimetry</h3><p>With a barium strontium titanate film on the transistor, gamma radiation leaves trapped charge behind. That turns a gallium nitride device into a dosimeter.</p><p class="src"><a href="https://doi.org/10.1021/acsaelm.6c01298">ACS Applied Electronic Materials, 2026</a>. Indian patent application filed in 2025.</p></div>
<div><h3>Machine learning for ppb-level hydrogen</h3><p>I did the machine learning analytics for ZnS/In<sub>2</sub>O<sub>3</sub> heterojunction sensors that detect hydrogen at parts-per-billion levels at room temperature.</p><p class="src"><a href="https://doi.org/10.1021/acssensors.6c03864">ACS Sensors, 2026</a></p></div>
<div><h3>Connected ammonia sensing</h3><p>I did the IoT integration for ammonia sensors made from reduced graphene oxide and MXene, so they can be monitored in real time.</p><p class="src"><a href="https://doi.org/10.1039/D6NR01875K">Nanoscale, 2026</a></p></div></div></div></section>
{scholar}
<section class="band warm"><div class="wrap"><h2>Where I am taking this</h2><div class="cols"><p class="big">Room-temperature, low-power sensors that leave the lab and work in the field, for environmental, industrial and biomedical use.</p>
{rows([("Devices","Gas, light and radiation sensing on transistors functionalized with 2D and dielectric nanomaterials",""),("Data","Machine learning on sensor signals for predictive monitoring and anomaly detection",""),("Systems","Connected sensors built for real-world deployment","")])}</div></div></section>

''')

page("publications","Publications | Vikas Pandey","Journal articles, conference papers and patent applications by Vikas Pandey.",plain("Publications","Eight journal articles and three conference papers. Citation figures are on the <a href=\"research.html#citations\">research page</a>.",f'''<div class="filter" role="group" aria-label="Filter publications"><button id="f-all" data-f="all" aria-pressed="true">All</button><button id="f-first" data-f="first" aria-pressed="false">First author</button><button id="f-journal" data-f="journal" aria-pressed="false">Journals</button><button id="f-conf" data-f="conf" aria-pressed="false">Conferences</button></div>
<ol class="pubs">
{plist}
</ol>
<h3 class="sub">Patent applications</h3><div style="margin-top:16px">{rows([("Filed 2026","System and Method for Gas Detection using Functionalized AlGaN/GaN HEMT with IoT Integration","V. Pandey, S. Mukherjee, A. Gupta, M. Kumar. Indian Patent Application No. 202611078377"),("Filed 2025","A Radiation Dosimeter Based on AlGaN/GaN High Electron Mobility Transistor (HEMT) Structure","V. Pandey, N. Jingar, S. S. Barala, S. Sahu, M. Kumar. Indian Patent Application No. 202511021069")])}</div><h3 class="sub">Conference presentations</h3><div class="gap">{rows(talks)}</div>'''))
page("updates","Updates | Vikas Pandey","Recent papers, talks, patents and awards.",plain("Updates","",f'''<div class="gap">{newslist(news,True)}</div>'''))
page("teaching","Teaching | Vikas Pandey","Courses and live sessions taught by Vikas Pandey for NPTEL and Muzaffarpur Institute of Technology.",plain("Teaching","",f'''<div class="cols"><div><p class="big">Three years of live problem-solving sessions for NPTEL learners across India, about 52 hours a year.</p><p class="intro">I also taught a full semester of Fundamentals of Micro and Nano Fabrication to B.Tech students at Muzaffarpur Institute of Technology, Bihar, in 2022. Each course links to its session recordings.</p></div>
{rows([("2025",'<a href="https://www.youtube.com/playlist?list=PL2vi2f4OLvWH847IO8e-aScnvQ2eHEzYe">A Brief Introduction to Micro-Sensors</a>',""),("2024",'<a href="https://www.youtube.com/playlist?list=PL2vi2f4OLvWFbI0Qb-WRygXRm1X_oqxDs">Fundamentals of Micro and Nanofabrication</a>',""),("2024",'<a href="https://www.youtube.com/playlist?list=PL2vi2f4OLvWH4fjnnFeyGCDj5PFdN4ZQu">Neural Science for Engineers</a>',""),("2023",'<a href="https://www.youtube.com/playlist?list=PL2vi2f4OLvWGUHzR3tnQ_1VmSRPL107iK">Fabrication Techniques for MEMS-Based Sensors: Clinical Perspective</a>',""),("2023",'<a href="https://www.youtube.com/playlist?list=PL2vi2f4OLvWGSuwQkH8zkd0ufp3Ljf9jG">The Joy of Computing using Python</a>',""),("2022",'<a href="https://www.youtube.com/playlist?list=PL2vi2f4OLvWE5mWVBEdkCfhO8Xohsl8-I">The Joy of Computing using Python</a>',"")])}</div>
<h3 class="sub">Workshops and outreach</h3><div class="gap">{rows([("2017 to 2021","Workshop organizer and instructor","3D printing and modeling at NERIST, plus curricula in Python, machine learning, robotics, IoT and embedded electronics.")])}</div><div class="photos three">{pic("modelling-class","Students at laptops while Vikas Pandey points to a projected 3D modelling screen","Teaching a 3D modelling class")}{pic("wro-robot","Red building-block robot with cables and a controller","Robot for World Robot Olympiad 2017")}{pic("desert-cooler","Microcontroller wired to a display showing temperature and humidity","Automated control for a desert cooler")}</div>'''))
page("experience","Experience | Vikas Pandey","Positions, education, awards and technical skills of Vikas Pandey.",plain("Experience and education","",f'''<div class="cols"><div>
{rows([("2026 to now","Project Scientist II, BioCyTiH Foundation","BITS Pilani, Goa Campus. Operates and maintains the BBF Class 1000 cleanroom and runs atomic layer deposition."),("2021 to 2026","PhD, Indian Institute of Technology Jodhpur","IoT-Integrated 2D-Material Functionalized AlGaN/GaN HEMT for Multifunctional Sensing. Supervised by Prof. Mahesh Kumar and Prof. Ankur Gupta."),("2020 to 2021","R&amp;D Engineer, RoboGenius Learning Solutions","Machine learning with sensors, dashboards and Python web development."),("2019 to 2020","Founder and CTO, iRobonics LLP","Robotics labs and training for 11 institutions."),("2018 to 2020","M.Tech, Electronics and Communication, NERIST","Analytical modeling of a nanogap silicon-on-nothing FET biosensor."),("2017 to 2018","Robotics Trainer, RoboGenius Learning Solutions","Coached two teams to World Robot Olympiad regional and national rounds."),("2012 to 2014","B.Tech, Electronics and Communication, NERIST","BER simulation of a multi-user MIMO channel."),("2010 to 2012","Diploma, Electrical and Electronics Engineering, NERIST","Dual-axis solar tracking system."),("2008 to 2010","Certificate, Electronic Technician, NERIST","")])}
</div><div><h3>Recognition</h3><div style="margin-top:12px">{rows([("2026","Student Research Forum Award Runner Up","IEEE APSCON, New Delhi"),("2022","Prime Minister Research Fellowship","Ministry of Education, Government of India"),("2022","ACS Engineering Best Poster Award","IUMRS-ICA, Jodhpur"),("Service","IEEE member and peer reviewer","IEEE Sensors Journal and IEEE Sensors Reviews")])}</div>
<h3 class="sub">Methods and tools</h3><dl class="skills"><dt>Fabrication</dt><dd>Atomic layer deposition (ALD), plasma-enhanced ALD, sputtering, thermal evaporation, optical and direct-write photolithography, nanoimprint lithography, etching, plasma ashing, lift-off, high-temperature annealing</dd><dt>Characterization</dt><dd>I-V, ellipsometry, gas sensing metrics, radiation dosimetry, SEM, XRD</dd><dt>Design</dt><dd>Silvaco TCAD, L-Edit, CleWin, Fusion 360, 3D printing</dd><dt>Data and systems</dt><dd>Python, MATLAB, C/C++, time-series forecasting, Arduino and ESP boards, cloud dashboards</dd></dl></div></div>'''))
