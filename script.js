/* Akami Sushi — interactions */
(function () {
  "use strict";
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Nav scroll state ---------- */
  var nav = document.getElementById("nav");
  function onScroll() {
    nav.classList.toggle("scrolled", window.scrollY > 40);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile menu ---------- */
  var burger = document.getElementById("burger");
  var mobileMenu = document.getElementById("mobileMenu");
  function closeMenu() {
    burger.classList.remove("open");
    mobileMenu.classList.remove("open");
    mobileMenu.setAttribute("aria-hidden", "true");
    burger.setAttribute("aria-expanded", "false");
    burger.setAttribute("aria-label", "Open menu");
    document.body.style.overflow = "";
  }
  burger.addEventListener("click", function () {
    var open = mobileMenu.classList.toggle("open");
    burger.classList.toggle("open", open);
    mobileMenu.setAttribute("aria-hidden", String(!open));
    burger.setAttribute("aria-expanded", String(open));
    burger.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    document.body.style.overflow = open ? "hidden" : "";
    if (open) {
      Array.prototype.forEach.call(mobileMenu.querySelectorAll("a"), function (a, i) {
        a.style.transitionDelay = (0.06 * i + 0.1) + "s";
      });
    }
  });
  mobileMenu.querySelectorAll("a").forEach(function (a) {
    a.addEventListener("click", closeMenu);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeMenu();
  });

  /* ---------- Scroll reveal ---------- */
  var revealEls = document.querySelectorAll(".rv, .rv-img");
  if ("IntersectionObserver" in window && !reduced) {
    document.documentElement.classList.add("rv-on");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("in");
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -6% 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
    /* safety net: never leave content hidden */
    setTimeout(function () {
      revealEls.forEach(function (el) { el.classList.add("in"); });
    }, 4000);
  } else {
    revealEls.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Hero parallax ---------- */
  var heroImg = document.getElementById("heroImg");
  if (heroImg && !reduced) {
    var ticking = false;
    window.addEventListener("scroll", function () {
      if (!ticking) {
        window.requestAnimationFrame(function () {
          var y = window.scrollY;
          if (y < window.innerHeight * 1.2) {
            heroImg.style.transform = "translateY(" + y * 0.22 + "px)";
          }
          ticking = false;
        });
        ticking = true;
      }
    }, { passive: true });
  }

  /* ---------- Lightbox ---------- */
  var items = Array.prototype.slice.call(document.querySelectorAll(".gal-item"));
  var lb = document.getElementById("lightbox");
  var lbImg = document.getElementById("lbImg");
  var lbCap = document.getElementById("lbCap");
  var current = 0, lastFocus = null;

  function openLb(i) {
    current = (i + items.length) % items.length;
    var img = items[current].querySelector("img");
    lbImg.src = img.src;
    lbImg.alt = img.alt;
    lbCap.textContent = items[current].getAttribute("data-cap") || img.alt;
    if (!lb.classList.contains("open")) {
      lastFocus = document.activeElement;
      lb.classList.add("open");
      document.body.style.overflow = "hidden";
      document.getElementById("lbClose").focus();
    }
  }
  function closeLb() {
    lb.classList.remove("open");
    document.body.style.overflow = "";
    if (lastFocus) lastFocus.focus();
  }
  items.forEach(function (item, i) {
    item.addEventListener("click", function () { openLb(i); });
    item.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); openLb(i); }
    });
  });
  document.getElementById("lbClose").addEventListener("click", closeLb);
  document.getElementById("lbPrev").addEventListener("click", function () { openLb(current - 1); });
  document.getElementById("lbNext").addEventListener("click", function () { openLb(current + 1); });
  lb.addEventListener("click", function (e) { if (e.target === lb) closeLb(); });
  document.addEventListener("keydown", function (e) {
    if (!lb.classList.contains("open")) return;
    if (e.key === "Escape") closeLb();
    if (e.key === "ArrowLeft") openLb(current - 1);
    if (e.key === "ArrowRight") openLb(current + 1);
  });
  /* touch swipe */
  var touchX = null;
  lb.addEventListener("touchstart", function (e) { touchX = e.changedTouches[0].clientX; }, { passive: true });
  lb.addEventListener("touchend", function (e) {
    if (touchX === null) return;
    var dx = e.changedTouches[0].clientX - touchX;
    if (Math.abs(dx) > 48) openLb(dx < 0 ? current + 1 : current - 1);
    touchX = null;
  }, { passive: true });

  /* ---------- Opening status (Europe/Lisbon) ----------
     Lunch 12:00–15:30 · Dinner 19:00–22:30 · every day */
  function lisbonNow() {
    var parts = new Intl.DateTimeFormat("en-GB", {
      timeZone: "Europe/Lisbon",
      hour: "numeric", minute: "numeric", second: "numeric",
      hourCycle: "h23", weekday: "short"
    }).formatToParts(new Date());
    var o = {};
    parts.forEach(function (p) { o[p.type] = p.value; });
    var mins = parseInt(o.hour, 10) * 60 + parseInt(o.minute, 10);
    var dayMap = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 };
    return { mins: mins, day: dayMap[o.weekday] };
  }
  function fmt(m) {
    var h = String(Math.floor(m / 60)).padStart(2, "0");
    var mm = String(m % 60).padStart(2, "0");
    return h + ":" + mm;
  }
  function updateStatus() {
    var n = lisbonNow();
    var text, open = false;
    if (n.mins >= 720 && n.mins < 930) {           /* 12:00–15:30 */
      open = true;
      text = "Open now · Lunch until " + fmt(930);
    } else if (n.mins >= 1140 && n.mins < 1350) {  /* 19:00–22:30 */
      open = true;
      text = "Open now · Dinner until " + fmt(1350);
    } else if (n.mins < 720) {
      text = "Opens today at Lunch · 12:00";
    } else if (n.mins < 1140) {
      text = "Reopens for Dinner · 19:00";
    } else {
      text = "Closed · Back tomorrow at Lunch · 12:00";
    }
    document.querySelectorAll("[data-status]").forEach(function (el) {
      el.textContent = text;
    });
    ["openStatus", "hoursStatus"].forEach(function (id) {
      var el = document.getElementById(id);
      if (!el) return;
      el.classList.toggle("closed", !open);
      var dot = el.querySelector(".dot");
      if (dot) dot.classList.toggle("closed", !open);
    });
    /* highlight today in both schedules */
    document.querySelectorAll("#daysList li, #footHours li").forEach(function (li) {
      var isToday = parseInt(li.getAttribute("data-day"), 10) === n.day;
      li.classList.toggle("today", isToday);
      var name = li.querySelector(".d-name");
      if (name) name.classList.toggle("today", isToday);
    });
    return n;
  }
  updateStatus();
  setInterval(updateStatus, 30000);

  /* ---------- Hide floating CTA over reservation/footer ---------- */
  var floatReserve = document.getElementById("floatReserve");
  if (floatReserve && "IntersectionObserver" in window) {
    var hide = false;
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.target.id === "reserve" || en.target.tagName === "FOOTER") {
          if (en.isIntersecting) hide = true;
          else if (en.boundingClientRect.top > 0) hide = false;
        }
      });
      floatReserve.style.visibility = hide ? "hidden" : "visible";
      floatReserve.style.opacity = hide ? "0" : "1";
    }, { threshold: 0.15 });
    io2.observe(document.getElementById("reserve"));
    io2.observe(document.querySelector("footer"));
  }

  /* ---------- Year ---------- */
  var yearEl = document.getElementById("year");
  if (yearEl) yearEl.textContent = String(new Date().getFullYear());
})();
