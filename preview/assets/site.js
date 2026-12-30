/* Native navigation remains visible, scrollable and keyboard reachable. This adds an
   explicit, non-production Kiswahili draft preview; candidates remain unpublished
   until parity and human editorial approval. */
(() => {
  "use strict";

  const LANGUAGE_KEY = "feloh-language-preview";
  const routeByFile = {
    "index.html": "home", "ecosystem.html": "ecosystem", "work.html": "work",
    "research.html": "research", "about.html": "about", "contact.html": "contact",
    "black-afrika.html": "black-afrika", "warena.html": "warena",
    "genje.html": "genje", "ikai.html": "ikai", "nakebusen.html": "nakebusen",
    "practices.html": "practices", "visit.html": "visit"
  };

  function parseCSV(input) {
    const rows = [];
    let row = [], field = "", quoted = false;
    for (let i = 0; i < input.length; i += 1) {
      const char = input[i];
      if (quoted) {
        if (char === '"' && input[i + 1] === '"') { field += '"'; i += 1; }
        else if (char === '"') quoted = false;
        else field += char;
      } else if (char === '"') quoted = true;
      else if (char === ",") { row.push(field); field = ""; }
      else if (char === "\n") { row.push(field); rows.push(row); row = []; field = ""; }
      else if (char !== "\r") field += char;
    }
    if (field || row.length) { row.push(field); rows.push(row); }
    const headers = rows.shift() || [];
    return rows.filter(item => item.length === headers.length).map(item =>
      Object.fromEntries(headers.map((header, index) => [header, item[index]]))
    );
  }

  function currentFile() {
    const file = location.pathname.split("/").pop() || "index.html";
    return routeByFile[file] ? file : "index.html";
  }

  function addLanguageControl(isSwahili) {
    const status = document.querySelector(".language-status");
    if (!status) return;
    const current = status.querySelector(".language-current");
    const pending = status.querySelector(".language-pending");
    if (current) {
      current.textContent = isSwahili ? "SW" : "EN";
      current.setAttribute("aria-current", "true");
    }
    if (pending) pending.textContent = "SW · DRAFT";
    status.setAttribute("aria-label", isSwahili
      ? "Kiswahili draft preview active; editorial approval pending."
      : "English active. Kiswahili draft preview available.");
    let button = status.querySelector(".language-toggle");
    if (!button) {
      button = document.createElement("button");
      button.type = "button";
      button.className = "language-toggle";
      status.appendChild(button);
    }
    button.textContent = isSwahili ? "English" : "Kiswahili";
    button.setAttribute("aria-label", isSwahili
      ? "Switch to English"
      : "Switch to Kiswahili (draft preview)");
    button.setAttribute("aria-pressed", String(isSwahili));
    if (button.dataset.bound !== "true") {
      button.addEventListener("click", () => {
        const active = document.documentElement.lang === "sw-KE";
        try { localStorage.setItem(LANGUAGE_KEY, active ? "en" : "sw"); }
        catch (_) { /* Storage may be unavailable in private browsing. */ }
        location.reload();
      });
      button.dataset.bound = "true";
    }
  }

  function showDraftNotice() {
    const main = document.querySelector("main");
    if (!main || document.querySelector(".language-preview-note")) return;
    const note = document.createElement("p");
    note.className = "language-preview-note";
    note.setAttribute("role", "status");
    note.textContent = "Kiswahili draft preview — editorial review is pending. Some source text may remain in English. This is not the approved production translation.";
    main.prepend(note);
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
        const match = row.selector_hint.match(/body text node (\d+)/);
        const indexed = match && textNodes[Number(match[1]) - 1];
        const target = indexed && indexed.nodeValue.trim() === row.source_text.trim()
          ? indexed
          : textNodes.find(candidate => candidate.nodeValue.trim() === row.source_text.trim());
        if (target) {
          const original = target.nodeValue;
          const leading = original.match(/^\s*/)[0];
          const trailing = original.match(/\s*$/)[0];
          target.nodeValue = leading + translated + trailing;
        }
      } else if (row.source_type === "accessible_name") {
        const match = row.selector_hint.match(/body aria-label (\d+)/);
        const labelled = Array.from(document.querySelectorAll("[aria-label]")).filter(element => !element.matches(".language-toggle"));
        const indexed = match && labelled[Number(match[1]) - 1];
        const target = indexed && indexed.getAttribute("aria-label") === row.source_text
          ? indexed
          : labelled.find(candidate => candidate.getAttribute("aria-label") === row.source_text);
        if (target) {
          target.setAttribute("aria-label", translated);
        }
      } else if (row.source_type === "title_attribute") {
        const match = row.selector_hint.match(/body title (\d+)/);
        const target = match && document.querySelectorAll("[title]")[Number(match[1]) - 1];
        if (target && target.getAttribute("title") === row.source_text) {
          target.setAttribute("title", translated);
        }
      }
    });
  }

  async function init() {
    const file = currentFile();
    const route = routeByFile[file];
    let isSwahili = false;
    try { isSwahili = localStorage.getItem(LANGUAGE_KEY) === "sw"; }
    catch (_) { /* Default safely to English. */ }
    addLanguageControl(false);
    if (!isSwahili) return;

    let isSwahiliApplied = false;
    try {
      const [inventoryResponse, dictionaryResponse] = await Promise.all([
        fetch("../translations/source-inventory.csv", { cache: "no-cache" }),
        fetch(`../translations/sw/${file === "index.html" ? "index" : route}.json`, { cache: "no-cache" })
      ]);
      if (!inventoryResponse.ok || !dictionaryResponse.ok) {
        throw new Error("The draft translation resources could not be loaded.");
      }
      const [csv, dictionary] = await Promise.all([
        inventoryResponse.text(), dictionaryResponse.json()
      ]);
      if (dictionary._meta?.status !== "DRAFT") {
        throw new Error("Unexpected translation approval state.");
      }
      /* Apply source-order mappings before injecting the language control. */
      applyMetadata(dictionary);
      applyInventory(parseCSV(csv), route, dictionary);
      document.documentElement.lang = "sw-KE";
      showDraftNotice();
      isSwahiliApplied = true;
      const status = document.querySelector(".language-status");
      if (status) status.setAttribute("aria-label", "Kiswahili draft preview is active; editorial approval is pending.");
    } catch (error) {
      document.documentElement.lang = "en-KE";
      const status = document.querySelector(".language-status");
      if (status) {
        const warning = document.createElement("span");
        warning.className = "language-load-error";
        warning.textContent = "Draft unavailable";
        status.appendChild(warning);
      }
    }
    addLanguageControl(isSwahiliApplied);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
