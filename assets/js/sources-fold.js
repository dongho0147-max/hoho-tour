/* sources-fold.js (2026-12-06): the trailing "Sources"/"출처" markdown section
   becomes a collapsed <details> accordion, arrow on the right. Only P/UL/OL/H3
   siblings are folded, so template blocks after .Content (FAQ, related) stay put. */
(function () {
  var body = document.querySelector(".post-body");
  if (!body) return;
  var heads = body.querySelectorAll("h2");
  for (var i = 0; i < heads.length; i++) {
    var t = heads[i].textContent.trim();
    if (t !== "Sources" && t !== "출처") continue;
    var h = heads[i];
    var det = document.createElement("details");
    det.className = "sources-fold";
    var sum = document.createElement("summary");
    sum.textContent = t;
    det.appendChild(sum);
    var n = h.nextSibling;
    var ok = { P: 1, UL: 1, OL: 1, H3: 1, H4: 1, BLOCKQUOTE: 1 };
    while (n) {
      var nx = n.nextSibling;
      if (n.nodeType === 1 && !ok[n.tagName]) break;
      det.appendChild(n);
      n = nx;
    }
    h.replaceWith(det);
    break;
  }
})();
