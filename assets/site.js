/*
 * Shared site utilities.
 *
 * The lesson pages all repeated the same <head> metadata
 * (<meta charset> and the responsive <meta name="viewport">).
 * This script is the single source of truth for that boilerplate:
 * each page just includes it once and the metadata is injected here.
 */
(function () {
  "use strict";

  var HEAD_META = [
    { attrs: { charset: "UTF-8" } },
    {
      attrs: {
        name: "viewport",
        content: "width=device-width, initial-scale=1.0"
      }
    }
  ];

  function metaSelector(attrs) {
    return Object.keys(attrs)
      .map(function (name) {
        return "meta[" + name + '="' + attrs[name] + '"]';
      })
      .join("");
  }

  function ensureMeta(spec) {
    if (document.head.querySelector(metaSelector(spec.attrs))) return;
    var meta = document.createElement("meta");
    Object.keys(spec.attrs).forEach(function (name) {
      meta.setAttribute(name, spec.attrs[name]);
    });
    // charset must come first in <head> to take effect as early as possible.
    if (spec.attrs.charset) {
      document.head.insertBefore(meta, document.head.firstChild);
    } else {
      document.head.appendChild(meta);
    }
  }

  function applyHead() {
    HEAD_META.forEach(ensureMeta);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", applyHead);
  } else {
    applyHead();
  }

  window.Site = { applyHead: applyHead };
})();
