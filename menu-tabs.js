/* Menu page: Digital / Original tabs + original-page viewer dialog */
(function () {
  "use strict";
  var btnDigital = document.getElementById("tab-digital-btn");
  var btnOriginal = document.getElementById("tab-original-btn");
  var panelDigital = document.getElementById("panel-digital");
  var panelOriginal = document.getElementById("panel-original");
  if (!btnDigital || !btnOriginal || !panelDigital || !panelOriginal) return;

  function T(k) { return window.AkamiT ? window.AkamiT(k) : k; }

  function show(name, focusTab) {
    var digital = name !== "original";
    btnDigital.setAttribute("aria-selected", String(digital));
    btnOriginal.setAttribute("aria-selected", String(!digital));
    btnDigital.tabIndex = digital ? 0 : -1;
    btnOriginal.tabIndex = digital ? -1 : 0;
    panelDigital.hidden = !digital;
    panelOriginal.hidden = digital;
    if (focusTab) (digital ? btnDigital : btnOriginal).focus();
    try { history.replaceState(null, "", digital ? "#digital" : "#original"); } catch (e) {}
    window.scrollTo({ top: 0, behavior: "auto" });
  }
  btnDigital.addEventListener("click", function () { show("digital"); });
  btnOriginal.addEventListener("click", function () { show("original"); });
  var back = document.getElementById("backToDigital");
  if (back) back.addEventListener("click", function () { show("digital", true); });

  /* ARIA tabs keyboard pattern */
  [btnDigital, btnOriginal].forEach(function (btn) {
    btn.addEventListener("keydown", function (e) {
      if (e.key === "ArrowRight" || e.key === "ArrowLeft") {
        e.preventDefault();
        show(btn === btnDigital ? "original" : "digital", true);
      }
    });
  });

  /* category anchors always land on the digital panel */
  document.querySelectorAll('.menu-cats a[href^="#"]').forEach(function (a) {
    a.addEventListener("click", function (e) {
      var id = a.getAttribute("href").slice(1);
      var target = document.getElementById(id);
      if (!target) return;
      e.preventDefault();
      if (panelDigital.hidden) show("digital");
      target.scrollIntoView({ behavior: "auto" });
      try { history.replaceState(null, "", "#" + id); } catch (err) {}
    });
  });

  if (window.location.hash === "#original") show("original");
  window.addEventListener("hashchange", function () {
    if (window.location.hash === "#original") show("original");
    else if (window.location.hash === "#digital") show("digital");
  });

  /* ---------- Original page viewer ---------- */
  var dialog = document.getElementById("origDialog");
  var dlgImg = document.getElementById("dlgImg");
  var dlgTitle = document.getElementById("dlgTitle");
  var dlgScroll = document.getElementById("dlgScroll");
  var openers = Array.prototype.slice.call(document.querySelectorAll(".orig-open"));
  var pages = openers.map(function (b) {
    var img = b.querySelector("img");
    return { src: img.src, alt: img.alt, btn: b };
  });
  var current = 0, lastFocus = null;

  function pageName(i) {
    return T("pg" + (i + 1));
  }
  function render(i) {
    current = (i + pages.length) % pages.length;
    dlgImg.src = pages[current].src;
    dlgImg.alt = pages[current].alt;
    dlgTitle.textContent = pageName(current);
    dialog.classList.remove("zoomed");
    dlgScroll.scrollTop = 0; dlgScroll.scrollLeft = 0;
  }
  function openDialog(i) {
    lastFocus = document.activeElement;
    render(i);
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "");
    document.getElementById("dlgClose").focus();
  }
  function closeDialog() {
    if (typeof dialog.close === "function") dialog.close();
    else dialog.removeAttribute("open");
    if (lastFocus) lastFocus.focus();
  }
  openers.forEach(function (btn, i) {
    btn.addEventListener("click", function () { openDialog(i); });
  });
  document.getElementById("dlgClose").addEventListener("click", closeDialog);
  document.getElementById("dlgPrev").addEventListener("click", function () { render(current - 1); });
  document.getElementById("dlgNext").addEventListener("click", function () { render(current + 1); });
  document.getElementById("dlgZoom").addEventListener("click", function () {
    dialog.classList.toggle("zoomed");
  });
  dlgImg.addEventListener("click", function () { dialog.classList.toggle("zoomed"); });
  dialog.addEventListener("click", function (e) {
    if (e.target === dialog) closeDialog();
  });
  document.addEventListener("akami:langchange", function () {
    if (dialog.open) dlgTitle.textContent = pageName(current);
    openers.forEach(function (b, i) {
      b.setAttribute("aria-label", T("orig_enlarge") + " " + pageName(i));
    });
  });
})();
