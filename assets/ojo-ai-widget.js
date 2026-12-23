/* Site-wide OjO AI Business Consultant widget. Loads the ElevenLabs embed once. */
(function () {
  "use strict";
  var AGENT = "agent_2201magfmfhmem0vd2ae8s1x72q0";
  var SRC = "https://unpkg.com/@elevenlabs/convai-widget-embed";
  var lang = (document.documentElement.lang || "es").toLowerCase().indexOf("en") === 0 ? "en" : "es";
  var demoActive = false;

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
    w.setAttribute("data-ojo-float", "1");
    document.body.appendChild(w);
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

  function boot() { loadEmbed(mountFloating); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot);
  else boot();
})();
