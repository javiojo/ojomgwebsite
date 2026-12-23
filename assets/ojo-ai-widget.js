/* Site-wide OjO AI Business Consultant widget. Loads the ElevenLabs embed once. */
(function () {
  "use strict";
  var AGENT = "agent_2201magfmfhmem0vd2ae8s1x72q0";
  var SRC = "https://unpkg.com/@elevenlabs/convai-widget-embed";
  var lang = (document.documentElement.lang || "es").toLowerCase().indexOf("en") === 0 ? "en" : "es";
  var demoActive = false;
  var ATTR_TEXT = "Powered by OjO Marketing Group";
  var ATTR_HREF = "https://ojomg.com/";
  var HIDE_CSS = [
    'p:has(a[href*="elevenlabs.io"]){display:none!important;visibility:hidden!important;height:0!important;margin:0!important;padding:0!important;overflow:hidden!important;line-height:0!important;}',
    'a[href*="elevenlabs.io/agents"],a[href*="elevenlabs.io"][href*="talk-to"]{display:none!important;}',
    '.sheet[data-ojo-sheet-pad]{padding-bottom:18px!important;box-sizing:border-box!important;}',
    '[data-ojo-powered]{position:fixed;z-index:1002;margin:0;padding:0;border:0;background:transparent;box-shadow:none;font:600 11px/1.25 Nunito,Inter,system-ui,sans-serif;letter-spacing:0.01em;text-align:center;white-space:nowrap;pointer-events:none;}',
    '[data-ojo-powered] a{pointer-events:auto;color:inherit;text-decoration:none;cursor:pointer;}',
    '[data-ojo-powered] a:hover,[data-ojo-powered] a:focus-visible{color:#FF3CAC;text-decoration:underline;text-underline-offset:2px;}',
    '[data-ojo-powered][data-tone="dark"]{color:rgba(255,255,255,0.78);text-shadow:0 1px 2px rgba(0,0,0,0.7);}',
    '[data-ojo-powered][data-tone="light"]{color:rgba(13,13,13,0.58);text-shadow:none;}'
  ].join("");

  function visibleRect(el) {
    if (!el) return null;
    var r = el.getBoundingClientRect();
    if (r.width < 8 || r.height < 8) return null;
    var cs = window.getComputedStyle(el);
    if (cs.display === "none" || cs.visibility === "hidden" || Number(cs.opacity) === 0) return null;
    return r;
  }

  function hidePoweredBy(root) {
    if (!root) return;
    if (!root.querySelector("style[data-ojo-hide-banner]")) {
      var style = document.createElement("style");
      style.setAttribute("data-ojo-hide-banner", "1");
      style.textContent = HIDE_CSS;
      root.appendChild(style);
    } else {
      var existing = root.querySelector("style[data-ojo-hide-banner]");
      if (existing.textContent !== HIDE_CSS) existing.textContent = HIDE_CSS;
    }
    var links = root.querySelectorAll('a[href*="elevenlabs.io"]');
    for (var i = 0; i < links.length; i++) {
      var link = links[i];
      if (link.closest("[data-ojo-powered]")) continue;
      var block = link.closest("p") || link;
      var text = (block.textContent || "").replace(/\s+/g, " ").trim();
      if (block !== link && !/powered by/i.test(text) && text.length > 80) continue;
      block.style.setProperty("display", "none", "important");
      block.style.setProperty("visibility", "hidden", "important");
      block.setAttribute("aria-hidden", "true");
    }
    var nodes = root.querySelectorAll("p, span, div, a");
    for (var j = 0; j < nodes.length; j++) {
      var node = nodes[j];
      if (node.closest("[data-ojo-powered]")) continue;
      var label = (node.textContent || "").replace(/\s+/g, " ").trim();
      if (/^(AI powered by ElevenAgents|powered by ElevenAgents|ElevenAgents)$/i.test(label)) {
        var hideEl = node.closest("p") || node;
        hideEl.style.setProperty("display", "none", "important");
        hideEl.style.setProperty("visibility", "hidden", "important");
        hideEl.setAttribute("aria-hidden", "true");
      }
    }
  }

  function bottomLimit() {
    var vh = window.innerHeight || document.documentElement.clientHeight;
    var limit = vh - 3;
    var strip = document.querySelector(".footer-strip");
    if (strip) {
      var r = strip.getBoundingClientRect();
      if (r.height > 0 && r.top < vh && r.bottom > 0) limit = Math.min(limit, r.top - 2);
    }
    return limit;
  }

  function findChrome(root) {
    var sheet = root.querySelector(".sheet");
    var sheetRect = visibleRect(sheet);
    var launcher = root.querySelector(".launcher");
    var launcherRect = visibleRect(launcher);
    var vw = window.innerWidth || document.documentElement.clientWidth;
    var vh = window.innerHeight || document.documentElement.clientHeight;
    if (sheetRect && sheetRect.width >= vw - 4 && sheetRect.height >= vh - 4) {
      return { kind: "sheet", el: sheet, rect: sheetRect, fullscreen: true };
    }
    if (sheetRect) return { kind: "sheet", el: sheet, rect: sheetRect, fullscreen: false };
    if (launcherRect) return { kind: "launcher", el: launcher, rect: launcherRect, fullscreen: false };
    var cards = root.querySelectorAll("div");
    var best = null;
    for (var i = 0; i < cards.length; i++) {
      var el = cards[i];
      var r = visibleRect(el);
      if (!r || r.width < 180 || r.height < 70) continue;
      var cs = window.getComputedStyle(el);
      if (cs.pointerEvents === "none") continue;
      if (!best || r.bottom > best.rect.bottom || (r.bottom === best.rect.bottom && r.width > best.rect.width)) {
        best = { kind: "card", el: el, rect: r, fullscreen: false };
      }
    }
    return best;
  }

  function ensureBadge(root) {
    var badges = root.querySelectorAll("[data-ojo-powered]");
    var badge = badges[0] || null;
    for (var i = 1; i < badges.length; i++) {
      if (badges[i].parentNode) badges[i].parentNode.removeChild(badges[i]);
    }
    if (!badge) {
      badge = document.createElement("p");
      badge.setAttribute("data-ojo-powered", "1");
      var link = document.createElement("a");
      link.href = ATTR_HREF;
      link.target = "_blank";
      link.rel = "noopener";
      link.textContent = ATTR_TEXT;
      badge.appendChild(link);
      root.appendChild(badge);
    } else {
      var a = badge.querySelector("a");
      if (!a) {
        badge.textContent = "";
        a = document.createElement("a");
        badge.appendChild(a);
      }
      if (a.getAttribute("href") !== ATTR_HREF) a.setAttribute("href", ATTR_HREF);
      if (a.getAttribute("target") !== "_blank") a.setAttribute("target", "_blank");
      if (a.getAttribute("rel") !== "noopener") a.setAttribute("rel", "noopener");
      if (a.textContent !== ATTR_TEXT) a.textContent = ATTR_TEXT;
    }
    return badge;
  }

  function placeBadge(widget, root) {
    var badge = ensureBadge(root);
    var sheets = root.querySelectorAll(".sheet");
    for (var s = 0; s < sheets.length; s++) sheets[s].removeAttribute("data-ojo-sheet-pad");
    var chrome = findChrome(root);
    if (!chrome) {
      badge.style.display = "none";
      return;
    }
    var vh = window.innerHeight || document.documentElement.clientHeight;
    var x = chrome.rect.left + chrome.rect.width / 2;
    var y;
    var tone = "dark";
    if (chrome.kind === "sheet") {
      tone = "light";
      if (!chrome.fullscreen && chrome.el) chrome.el.setAttribute("data-ojo-sheet-pad", "1");
      var sheetRect = chrome.el ? chrome.el.getBoundingClientRect() : chrome.rect;
      y = Math.min(sheetRect.bottom - 15, vh - 16);
    } else {
      y = chrome.rect.bottom + 5;
      if (y + 14 > bottomLimit()) y = Math.max(4, chrome.rect.top - 16);
    }
    badge.style.display = "block";
    badge.style.left = Math.round(x) + "px";
    badge.style.top = Math.round(y) + "px";
    badge.style.transform = "translateX(-50%)";
    badge.setAttribute("data-tone", tone);
    badge.removeAttribute("aria-hidden");
  }

  function applyBranding(widget) {
    if (!widget || !widget.shadowRoot) return;
    if (widget.getAttribute("data-ojo-branding") === "1") return;
    widget.setAttribute("data-ojo-branding", "1");
    try {
      hidePoweredBy(widget.shadowRoot);
      placeBadge(widget, widget.shadowRoot);
    } finally {
      widget.removeAttribute("data-ojo-branding");
    }
  }

  function watchBanner(widget) {
    if (!widget || widget.getAttribute("data-ojo-banner-watch") === "1") return;
    widget.setAttribute("disable-banner", "true");
    widget.setAttribute("data-ojo-banner-watch", "1");
    function apply() { applyBranding(widget); }
    function schedule() {
      apply();
      if (widget._ojoBrandTimer) clearTimeout(widget._ojoBrandTimer);
      widget._ojoBrandTimer = setTimeout(apply, 240);
    }
    apply();
    var tries = 0;
    var timer = setInterval(function () {
      apply();
      tries += 1;
      if (tries > 50) clearInterval(timer);
    }, 120);
    function observeRoot() {
      if (!widget.shadowRoot || !window.MutationObserver) return;
      if (widget.getAttribute("data-ojo-banner-obs") === "1") return;
      widget.setAttribute("data-ojo-banner-obs", "1");
      new MutationObserver(schedule).observe(widget.shadowRoot, { childList: true, subtree: true });
      apply();
    }
    observeRoot();
    var wait = 0;
    var rootTimer = setInterval(function () {
      observeRoot();
      wait += 1;
      if (widget.shadowRoot || wait > 50) clearInterval(rootTimer);
    }, 120);
  }

  function refreshAllBranding() {
    var widgets = document.querySelectorAll("elevenlabs-convai");
    for (var i = 0; i < widgets.length; i++) applyBranding(widgets[i]);
  }

  function watchAllWidgets() {
    var widgets = document.querySelectorAll("elevenlabs-convai");
    for (var i = 0; i < widgets.length; i++) watchBanner(widgets[i]);
  }

  function loadEmbed(cb) {
    if (window.customElements && customElements.get("elevenlabs-convai")) {
      if (cb) cb();
      return;
    }
    var existing = document.querySelector("script[data-ojo-elevenlabs]");
    if (existing) {
      existing.addEventListener("load", function () { if (cb) cb(); });
      if (cb && existing.getAttribute("data-loaded") === "1") cb();
      return;
    }
    var s = document.createElement("script");
    s.src = SRC;
    s.async = true;
    s.type = "text/javascript";
    s.setAttribute("data-ojo-elevenlabs", "1");
    s.onload = function () {
      s.setAttribute("data-loaded", "1");
      if (cb) cb();
    };
    document.body.appendChild(s);
  }

  function mountFloating() {
    if (demoActive) return;
    if (document.querySelector("elevenlabs-convai[data-ojo-float]")) return;
    var w = document.createElement("elevenlabs-convai");
    w.setAttribute("agent-id", AGENT);
    w.setAttribute("override-language", lang);
    w.setAttribute("disable-banner", "true");
    w.setAttribute("data-ojo-float", "1");
    document.body.appendChild(w);
    watchBanner(w);
  }

  function unmountFloating() {
    var el = document.querySelector("elevenlabs-convai[data-ojo-float]");
    if (el && el.parentNode) el.parentNode.removeChild(el);
  }

  window.ojoAiWidget = {
    agentId: AGENT,
    loadEmbed: loadEmbed,
    hideForDemo: function () {
      demoActive = true;
      unmountFloating();
    },
    restore: function () {
      demoActive = false;
      mountFloating();
    }
  };

  function boot() {
    watchAllWidgets();
    loadEmbed(function () {
      mountFloating();
      watchAllWidgets();
    });
    if (window.MutationObserver && document.body) {
      new MutationObserver(watchAllWidgets).observe(document.body, { childList: true });
    }
    window.addEventListener("resize", refreshAllBranding);
    window.addEventListener("scroll", refreshAllBranding, { passive: true });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
