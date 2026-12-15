// Krav: K42 i KRAV.md. Test: tests/test_kopiera.js.
// Knappen Kopiera bredvid varje text på sidan Fråga en AI lägger texten i urklipp och
// säger Kopierat en stund. Utan skriptet, eller utan urklipp, syns ingen knapp.
(function () {
  if (!navigator.clipboard) return;
  Array.prototype.slice.call(document.querySelectorAll("[data-kopiera]")).forEach(function (knapp) {
    var text = knapp.parentNode.querySelector("p").textContent;
    knapp.hidden = false;
    knapp.addEventListener("click", function () {
      navigator.clipboard.writeText(text).then(function () {
        knapp.textContent = "Kopierat";
        setTimeout(function () { knapp.textContent = "Kopiera"; }, 2000);
      });
    });
  });
})();
