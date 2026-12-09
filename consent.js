/* Akami Sushi — GDPR cookie consent.
   Non-essential tracking (Google Ads AW-1009915336) loads ONLY after consent. */
(function () {
  "use strict";
  var KEY = "akami-consent";
  var banner = document.getElementById("consentBanner");
  if (!banner) {
    /* policy pages: build the same banner so settings always work */
    var wrap = document.createElement("div");
    wrap.className = "consent";
    wrap.id = "consentBanner";
    wrap.setAttribute("role", "dialog");
    wrap.setAttribute("aria-modal", "false");
    wrap.setAttribute("aria-labelledby", "consentTitle");
    wrap.setAttribute("aria-hidden", "true");
    wrap.hidden = true;
    wrap.innerHTML =
      '<div class="consent-box">' +
      '<h2 id="consentTitle" data-i18n="consent_title">Valorizamos a sua privacidade</h2>' +
      '<p data-i18n="consent_text"></p>' +
      '<div class="consent-prefs" id="consentPrefs" hidden>' +
      '<label><input type="checkbox" checked disabled> <span data-i18n="consent_essential"></span></label>' +
      '<label><input type="checkbox" id="consentAnalytics"> <span data-i18n="consent_analytics"></span></label>' +
      '<label><input type="checkbox" id="consentAds"> <span data-i18n="consent_ads"></span></label></div>' +
      '<div class="consent-actions">' +
      '<button type="button" class="btn btn-red" id="consentAccept" data-i18n="consent_accept"></button>' +
      '<button type="button" class="btn btn-ghost" id="consentReject" data-i18n="consent_reject"></button>' +
      '<button type="button" class="btn btn-link" id="consentCustomize" data-i18n="consent_customize"></button>' +
      '<button type="button" class="btn btn-red" id="consentSave" hidden data-i18n="consent_save"></button></div>' +
      '<p class="consent-links"><a href="cookies.html" data-i18n="cookie_policy2"></a> · <a href="privacidade.html" data-i18n="privacy_policy2"></a></p>' +
      "</div>";
    document.body.appendChild(wrap);
    banner = wrap;
  }

  var loaded = false;
  function loadGoogleTag(prefs) {
    if (loaded || !(prefs.analytics || prefs.ads)) return;
    loaded = true;
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=AW-1009915336";
    document.head.appendChild(s);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    window.gtag("js", new Date());
    window.gtag("config", "AW-1009915336", {
      send_page_view: !!prefs.analytics,
      anonymize_ip: true
    });
  }

  function read() {
    try {
      var v = localStorage.getItem(KEY);
      return v ? JSON.parse(v) : null;
    } catch (e) { return null; }
  }
  function save(prefs) {
    try { localStorage.setItem(KEY, JSON.stringify(prefs)); } catch (e) {}
    apply(prefs);
    hide();
  }
  function apply(prefs) {
    loadGoogleTag(prefs);
  }
  function show() {
    banner.hidden = false;
    banner.setAttribute("aria-hidden", "false");
    banner.classList.add("show");
  }
  function hide() {
    banner.classList.remove("show");
    banner.setAttribute("aria-hidden", "true");
    setTimeout(function () { banner.hidden = true; }, 450);
  }

  var prefsBox = document.getElementById("consentPrefs");
  var saveBtn = document.getElementById("consentSave");
  var customizeBtn = document.getElementById("consentCustomize");

  function setCustomize(open) {
    prefsBox.hidden = !open;
    saveBtn.hidden = !open;
    customizeBtn.hidden = open;
    document.getElementById("consentAccept").hidden = open;
    document.getElementById("consentReject").hidden = open;
  }

  document.getElementById("consentAccept").addEventListener("click", function () {
    save({ essential: true, analytics: true, ads: true, ts: Date.now() });
  });
  document.getElementById("consentReject").addEventListener("click", function () {
    save({ essential: true, analytics: false, ads: false, ts: Date.now() });
  });
  customizeBtn.addEventListener("click", function () { setCustomize(true); });
  saveBtn.addEventListener("click", function () {
    save({
      essential: true,
      analytics: document.getElementById("consentAnalytics").checked,
      ads: document.getElementById("consentAds").checked,
      ts: Date.now()
    });
  });

  var existing = read();
  if (existing) {
    banner.hidden = true;
    apply(existing);
  } else {
    show();
  }

  /* Footer "Cookie Settings" reopens the banner with current choices */
  window.AkamiOpenConsent = function () {
    var cur = read();
    if (cur) {
      document.getElementById("consentAnalytics").checked = !!cur.analytics;
      document.getElementById("consentAds").checked = !!cur.ads;
    }
    setCustomize(true);
    show();
  };
  var settingsBtn = document.getElementById("cookieSettingsBtn");
  if (settingsBtn) settingsBtn.addEventListener("click", window.AkamiOpenConsent);
})();
