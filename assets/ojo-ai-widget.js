/* Site-wide OjO AI Business Consultant widget. Loads the ElevenLabs embed once. */
(function () {
  "use strict";
  var AGENT = "agent_2201magfmfhmem0vd2ae8s1x72q0";
  var SRC = "https://unpkg.com/@elevenlabs/convai-widget-embed";
  var lang = (document.documentElement.lang || "es").toLowerCase().indexOf("en") === 0 ? "en" : "es";
  var demoActive = false;
  var HIDE_CSS = [
    'p:has(a[href*="elevenlabs.io"]){display:none!important;visibility:hidden!important;height:0!important;margin:0!important;padding:0!important;overflow:hidden!important;line-height:0!important;}',
    'a[href*="elevenlabs.io/agents"],a[href*="elevenlabs.io"][href*="talk-to"]{display:none!important;}'
  ].join("");

  function hidePoweredBy(root) {
    if (!root) return;
    if (!root.querySelector("style[data-ojo-hide-banner]")) {
      var style = document.createElement("style");
      style.setAttribute("data-ojo-hide-banner", "1");
      style.textContent = HIDE_CSS;
      root.appendChild(style);
    }
    var links = root.querySelectorAll('a[href*="elevenlabs.io"]');
    for (var i = 0; i < links.length; i++) {
      var link = links[i];
      var block = link.closest("p") || link;
      var text = (block.textContent || "").replace(/\s+/g, " ").trim();
      if (block !== link && !/powered by/i.test(text) && text.length > 80) continue;
      block.style.setProperty("display", "none", "important");
      block.style.setProperty("visibility", "hidden", "important");
      block.setAttribute("aria-hidden", "true");
    }
  }

  function watchBanner(widget) {
    if (!widget || widget.getAttribute("data-ojo-banner-watch") === "1") return;
    widget.setAttribute("disable-banner", "true");
    widget.setAttribute("data-ojo-banner-watch", "1");
    function apply() { hidePoweredBy(widget.shadowRoot); }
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
      new MutationObserver(apply).observe(widget.shadowRoot, { childList: true, subtree: true });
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
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
