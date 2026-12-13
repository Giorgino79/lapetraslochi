// Il menu «Prodotti» si chiude dopo la scelta, toccando fuori o con Esc.
const menu = document.getElementById("menu-prodotti");
document.addEventListener("click", (e) => {
  if (!menu.querySelector("summary").contains(e.target)) menu.open = false;
});
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") menu.open = false;
});
