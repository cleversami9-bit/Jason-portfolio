/* Language toggle + project grid. No dependencies. */
(function () {
  "use strict";

  var LANG_KEY = "js.lang";
  var lang = "ar";
  try { lang = localStorage.getItem(LANG_KEY) || "ar"; } catch (e) { lang = "ar"; }
  var asked = null;
  try { asked = new URLSearchParams(window.location.search).get("lang"); } catch (e) {}
  if (asked === "en" || asked === "ar") lang = asked;

  var projects = window.PROJECTS || [];
  var themes = window.PROJECT_THEMES || [];
  var mount = document.getElementById("projects");
  var btn = document.getElementById("langBtn");

  var TITLES = {
    ar: "جيسون سامي — أنظمة عربية أولاً",
    en: "Jason Sami — Arabic-first AI systems"
  };
  var LINK_CODE = { ar: "الكود", en: "Code" };
  var LINK_DEMO = { ar: "عرض حي", en: "Live demo" };
  var ARIA_DEMO = { ar: "عرض حي يفتح في تبويب جديد", en: "Live demo, opens in a new tab" };

  function pick(obj) {
    if (!obj) return "";
    return obj[lang] || obj.ar || "";
  }

  function card(p) {
    var el = document.createElement("article");
    el.className = "card";

    var slug = document.createElement("h4");
    slug.className = "slug";
    slug.dir = "ltr";
    slug.textContent = p.repo;
    el.appendChild(slug);

    var line = document.createElement("p");
    line.className = "card-line";
    line.textContent = pick(p.line);
    el.appendChild(line);

    if (p.metric) {
      var m = document.createElement("span");
      m.className = "metric";
      var mtxt = pick(p.metric);
      m.dir = /[\u0600-\u06FF]/.test(mtxt) ? "rtl" : "ltr";
      m.textContent = mtxt;
      el.appendChild(m);
    }

    var links = document.createElement("div");
    links.className = "card-links";

    var repo = document.createElement("a");
    repo.className = "link";
    repo.href = "https://github.com/cleversami9-bit/" + p.repo;
    repo.textContent = pick(LINK_CODE);
    repo.setAttribute("rel", "noopener");
    links.appendChild(repo);

    if (p.demo) {
      var demo = document.createElement("a");
      demo.className = "link link-demo";
      demo.href = p.demo;
      demo.textContent = pick(LINK_DEMO) + " ↗";
      demo.setAttribute("aria-label", p.repo + " — " + pick(ARIA_DEMO));
      demo.setAttribute("rel", "noopener");
      links.appendChild(demo);
    }

    el.appendChild(links);
    return el;
  }

  function render() {
    if (!mount) return;
    mount.textContent = "";
    themes.forEach(function (theme) {
      var items = projects.filter(function (p) { return p.theme === theme.id; });
      if (!items.length) return;

      var section = document.createElement("section");
      section.className = "group";

      var head = document.createElement("div");
      head.className = "group-head";

      var title = document.createElement("h3");
      title.className = "group-title";
      title.textContent = pick(theme.title);
      head.appendChild(title);

      var count = document.createElement("span");
      count.className = "count";
      count.textContent = items.length;
      head.appendChild(count);

      section.appendChild(head);

      if (theme.note) {
        var note = document.createElement("p");
        note.className = "group-note";
        note.textContent = pick(theme.note);
        section.appendChild(note);
      }

      var grid = document.createElement("div");
      grid.className = "grid";
      items.forEach(function (p) { grid.appendChild(card(p)); });
      section.appendChild(grid);
      mount.appendChild(section);
    });

    var pCount = document.querySelectorAll('[data-count="projects"]');
    for (var i = 0; i < pCount.length; i++) pCount[i].textContent = projects.length;

    var dCount = document.querySelectorAll('[data-count="demos"]');
    var demos = projects.filter(function (p) { return !!p.demo; }).length;
    for (var j = 0; j < dCount.length; j++) dCount[j].textContent = demos;
  }

  function apply(next) {
    lang = next;
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
    document.title = TITLES[lang];

    var nodes = document.querySelectorAll("[data-ar][data-en]");
    for (var i = 0; i < nodes.length; i++) {
      var v = nodes[i].getAttribute("data-" + lang);
      if (v !== null) nodes[i].textContent = v;
    }

    if (btn) {
      btn.textContent = lang === "ar" ? "EN" : "AR";
      btn.setAttribute("aria-label", lang === "ar" ? "Switch to English" : "التبديل إلى العربية");
    }

    render();
  }

  if (btn) {
    btn.addEventListener("click", function () {
      var next = lang === "ar" ? "en" : "ar";
      try { localStorage.setItem(LANG_KEY, next); } catch (e) {}
      apply(next);
    });
  }

  apply(lang);
})();
