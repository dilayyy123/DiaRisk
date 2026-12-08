const groups = {
  health: [["HighBP","Yüksek tansiyonunuz var mı?"],["HighChol","Yüksek kolesterolünüz var mı?"],["HeartDiseaseorAttack","Kalp hastalığı veya kalp krizi geçirdiniz mi?"],["Stroke","İnme (felç) geçirdiniz mi?"],["DiffWalk","Yürürken veya merdiven çıkarken ciddi zorlanıyor musunuz?"]],
  habits: [["Smoker","Hayatınızda toplam 100 taneden fazla sigara içtiniz mi?"],["PhysActivity","Son 30 günde iş dışında egzersiz yaptınız mı?"],["Fruits","Günde en az 1 kez meyve yer misiniz?"],["Veggies","Günde en az 1 kez sebze yer misiniz?"],["HvyAlcoholConsump","Çok alkol tüketir misiniz? (haftada erkek 14, kadın 7 kadehten fazla)"]]
};
for (const [id, list] of Object.entries(groups))
  document.getElementById(id).innerHTML = list.map(([n,t]) =>
    `<div class="q"><span>${t}</span><span class="seg"><label><input type="radio" name="${n}" value="0" required><span>Hayır</span></label><label><input type="radio" name="${n}" value="1"><span>Evet</span></label></span></div>`).join("");

const $ = id => document.getElementById(id);
$("form").addEventListener("submit", async e => {
  e.preventDefault();
  $("error").textContent = "";
  $("result").style.display = "none";
  try {
    const res = await fetch("/predict", {method:"POST", headers:{"Content-Type":"application/json"}, body:JSON.stringify(Object.fromEntries(new FormData(e.target)))});
    const d = await res.json();
    if (!res.ok) { $("error").textContent = d.error; return; }
    const color = d.risk < d.average ? "#15803d" : d.risk < d.average*2 ? "#b45309" : "#b91c1c";
    const level = d.risk < d.average ? "Veri setindeki ortalamanın altında." : d.risk < d.average*2 ? "Ortalamanın üzerinde. Bir kan şekeri testi iyi olur." : "Ortalamanın epey üzerinde. Doktora görünüp test yaptırmanız önerilir.";
    $("pct").textContent = "%" + d.risk; $("pct").style.color = color;
    $("fill").style.width = d.risk + "%"; $("fill").style.background = color;
    $("text").textContent = `${level} (Ortalama: %${d.average}, vücut kitle indeksiniz: ${d.bmi})`;
    $("factors").innerHTML = d.factors.length ? d.factors.map(f =>
      `<div class="row"><div><span>${f.label}</span><b>${f.points} puan</b></div><div class="bar"><i style="width:${f.points / d.factors[0].points * 100}%"></i></div></div>`).join("")
      : "<p>Cevaplarınızda belirgin bir artırıcı etken görünmüyor.</p>";
    $("advice").innerHTML = d.advice.map(a => `<li>${a}</li>`).join("");
    save([{date: new Date().toLocaleString("tr-TR"), risk: d.risk}, ...load()].slice(0, 5));
    showHistory();
    $("result").style.display = "block";
    $("result").scrollIntoView({behavior:"smooth"});
  } catch { $("error").textContent = "Sunucuya ulaşılamadı."; }
});

// Gecmis sonuclar sadece bu tarayicida saklanir
function load() { try { return JSON.parse(localStorage.getItem("history")) || []; } catch { return []; } }
function save(list) { try { localStorage.setItem("history", JSON.stringify(list)); } catch {} }
function showHistory() {
  const list = load();
  $("past").hidden = !list.length;
  $("history").innerHTML = list.map(x => `<div class="q"><span>${x.date}</span><b>%${x.risk}</b></div>`).join("");
}
$("clear").addEventListener("click", () => { save([]); showHistory(); });
showHistory();
