// Lê os parâmetros da URL que o renderizar.py passa:
//   ?s=N        mostra só o slide N (carrossel); sem s, mostra o slide 1
//   ?f=formato  story | feed | quadrado  -> vira classe no <body> (para o anúncio se adaptar)
//   ?guias=1    mostra as áreas que o Instagram cobre
(function () {
  const p = new URLSearchParams(location.search);
  const f = p.get("f");
  if (f) document.body.classList.add("formato-" + f);
  if (p.get("guias") === "1") document.body.classList.add("guias");
  const slides = document.querySelectorAll(".slide");
  if (slides.length) {
    const s = Math.max(1, Math.min(slides.length, parseInt(p.get("s") || "1", 10)));
    slides.forEach((el, i) => el.classList.toggle("ativo", i === s - 1));
    // Numeração automática "2/6" em elementos com a classe .contador
    document.querySelectorAll(".slide.ativo .contador").forEach(el => el.textContent = s + "/" + slides.length);
  }
  document.documentElement.dataset.slides = slides.length || 1;
})();
