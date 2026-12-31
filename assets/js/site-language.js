/* Shared site-wide language control. Kiswahili remains a draft preview until
   source parity, fluent Kenyan editorial review and owner approval are complete. */
(() => {
  "use strict";
  const LANGUAGE_KEY = "feloh-language-preview";
  const routeByFile = {
    "index.html": "home",
    "about.html": "about",
    "nakebusen.html": "nakebusen",
    "practices.html": "practices-legacy",
    "research.html": "research",
    "visit.html": "visit",
    "work.html": "work"
  };
  const dictionaryByRoute = { "practices-legacy": "practices" };
  const sharedText = new Map([
    ["Skip to content", "Ruka hadi kwenye maudhui"],
    ["Home", "Mwanzo"],
    ["Services", "Huduma"],
    ["Visit", "Mahali"],
    ["Work", "Kazi"],
    ["Call NAKEBUSEN", "Piga simu NAKEBUSEN"],
    ["Powered by WARENA", "Inaendeshwa na WARENA"],
    ["Research Atlas", "Atlasi ya Utafiti"],
    ["Explore selected work", "Chunguza kazi zilizochaguliwa"],
    ["Get directions", "Pata maelekezo"]
  ]);

  function parseCSV(input) {
    const rows = [];
    let row = [], field = "", quoted = false;
    for (let i = 0; i < input.length; i += 1) {
      const c = input[i];
      if (quoted) {
        if (c === '"' && input[i + 1] === '"') { field += '"'; i += 1; }
        else if (c === '"') quoted = false;
        else field += c;
      } else if (c === '"') quoted = true;
      else if (c === ",") { row.push(field); field = ""; }
      else if (c === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
      else if (c !== "\r") field += c;
    }
    if (field || row.length) { row.push(field); rows.push(row); }
    const headers = rows.shift() || [];
    return rows.filter(r => r.length === headers.length).map(r =>
      Object.fromEntries(headers.map((h, i) => [h, r[i]]))
    );
  }

  function currentFile() {
    const file = location.pathname.split("/").pop() || "index.html";
    return file === "404.html" ? file : (routeByFile[file] ? file : "index.html");
  }

  function setToggle(button, active) {
    button.textContent = active ? "EN" : "SW";
    button.setAttribute("aria-pressed", String(active));
    button.setAttribute("aria-label", active
      ? "Switch page to English"
      : "Switch page to Kiswahili (draft preview)");
    button.title = active ? "Switch to English" : "Kiswahili draft preview";
  }

  function bindControls(active) {
    document.querySelectorAll(".language-toggle").forEach(button => {
      setToggle(button, active);
      if (button.dataset.languageBound === "true") return;
      button.addEventListener("click", () => {
        const next = document.documentElement.lang === "sw-KE" ? "en" : "sw";
        try { localStorage.setItem(LANGUAGE_KEY, next); } catch (_) {}
        location.reload();
      });
      button.dataset.languageBound = "true";
    });
  }

  function showDraftNotice(message) {
    const main = document.querySelector("main");
    if (!main || document.querySelector(".language-preview-note")) return;
    const note = document.createElement("p");
    note.className = "language-preview-note";
    note.setAttribute("role", "status");
    note.textContent = message || "Kiswahili draft preview — fluent Kenyan editorial review and owner approval are pending. Unmapped source text may remain in English. This is not an approved production translation.";
    main.prepend(note);
  }

  function applySharedText() {
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      const parent = node.parentElement;
      if (!parent || parent.closest("script, style, noscript, template, .language-toggle")) continue;
      const translated = sharedText.get(node.nodeValue.trim());
      if (translated) {
        const leading = node.nodeValue.match(/^\s*/)[0];
        const trailing = node.nodeValue.match(/\s*$/)[0];
        node.nodeValue = leading + translated + trailing;
      }
    }
  }

  function applyDataAttributes() {
    document.querySelectorAll("[data-sw]").forEach(element => {
      if (element.children.length === 0) element.textContent = element.dataset.sw;
    });
    document.querySelectorAll("[data-sw-aria-label]").forEach(element => {
      element.setAttribute("aria-label", element.dataset.swAriaLabel);
    });
    document.querySelectorAll("[data-sw-title]").forEach(element => {
      element.setAttribute("title", element.dataset.swTitle);
    });
  }

  function applyMetadata(dictionary) {
    if (dictionary["meta.title"]) document.title = dictionary["meta.title"];
    const fields = {
      description: "meta.description",
      "og:title": "meta.ogTitle",
      "og:description": "meta.ogDescription",
      "twitter:title": "meta.twitterTitle",
      "twitter:description": "meta.twitterDescription"
    };
    Object.entries(fields).forEach(([name, key]) => {
      const selector = name.startsWith("og:") || name.startsWith("twitter:")
        ? `meta[property="${name}"], meta[name="${name}"]`
        : `meta[name="${name}"]`;
      const element = document.querySelector(selector);
      if (element && dictionary[key]) element.setAttribute("content", dictionary[key]);
    });
  }

  function applyInventory(rows, route, dictionary) {
    const routeRows = rows.filter(row => row.route === route);
    const textNodes = [];
    const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let node;
    while ((node = walker.nextNode())) {
      const parent = node.parentElement;
      if (!parent || parent.closest("script, style, noscript, template, .language-toggle")) continue;
      if (node.nodeValue.trim()) textNodes.push(node);
    }
    routeRows.forEach(row => {
      if (row.status !== "MAPPED_DRAFT" || !row.target_key) return;
      const translated = dictionary[row.target_key];
      if (typeof translated !== "string" || !translated) return;
      if (row.source_type === "visible_text") {
        const hint = row.selector_hint.match(/body text node (\d+)/);
        const indexed = hint && textNodes[Number(hint[1]) - 1];
        const target = indexed && indexed.nodeValue.trim() === row.source_text.trim()
          ? indexed
          : textNodes.find(candidate => candidate.nodeValue.trim() === row.source_text.trim());
        if (target) {
          const leading = target.nodeValue.match(/^\s*/)[0];
          const trailing = target.nodeValue.match(/\s*$/)[0];
          target.nodeValue = leading + translated + trailing;
        }
      } else if (row.source_type === "accessible_name") {
        const labelled = Array.from(document.querySelectorAll("[aria-label]"))
          .filter(element => !element.matches(".language-toggle"));
        const target = labelled.find(element => element.getAttribute("aria-label") === row.source_text);
        if (target) target.setAttribute("aria-label", translated);
      } else if (row.source_type === "title_attribute") {
        const target = Array.from(document.querySelectorAll("[title]"))
          .find(element => element.getAttribute("title") === row.source_text);
        if (target) target.setAttribute("title", translated);
      }
    });
  }

  async function init() {
    let active = false;
    try { active = localStorage.getItem(LANGUAGE_KEY) === "sw"; } catch (_) {}
    bindControls(false);
    if (!active) return;
    const file = currentFile();
    const route = routeByFile[file];
    try {
      applySharedText();
      if (route) {
        const dictionaryFile = dictionaryByRoute[route] || route;
        const [inventoryResponse, dictionaryResponse] = await Promise.all([
          fetch("translations/source-inventory.csv", { cache: "no-cache" }),
          fetch(`translations/sw/${dictionaryFile}.json`, { cache: "no-cache" })
        ]);
        if (!inventoryResponse.ok || !dictionaryResponse.ok) {
          throw new Error("Draft translation resources unavailable.");
        }
        const [csv, dictionary] = await Promise.all([
          inventoryResponse.text(), dictionaryResponse.json()
        ]);
        if (dictionary._meta?.status !== "DRAFT") {
          throw new Error("Unexpected translation approval state.");
        }
        applyMetadata(dictionary);
        applyInventory(parseCSV(csv), route, dictionary);
      }
      applyDataAttributes();
      document.documentElement.lang = "sw-KE";
      showDraftNotice();
      bindControls(true);
    } catch (_) {
      document.documentElement.lang = "en-KE";
      showDraftNotice("Kiswahili draft preview could not load on this page. English remains active; no translation approval is implied.");
      bindControls(false);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
