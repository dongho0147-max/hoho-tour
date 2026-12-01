#!/usr/bin/env python3
"""Pre-deploy checks for HOHO Tour (2026-12-01, Top 3).

Builds the site into a temp dir and checks: Hugo build passes, an H1 (sr-only
ok) on both home pages, Klook aid attached once / Agoda cid absent / no
forbidden cid values, affiliate disclosure placed before the first
affiliate link, empty hubs (any region without a guide) unpublished and absent from
sitemaps, sitemap locs resolve, internal links resolve, no manual
AdSense units while params.ads.enabled is false, mobile CSS fixes present,
and data/photo-dims.yaml has no duplicate keys.

Usage: python3 scripts/validate-site.py [--source-dir .] [--keep-build]
Exit 0 when every check passes, 1 otherwise. The 390px overlay check
(DEALS tab position, map labels) still needs the manual screenshot step
in docs/deployment-checklist.md - this script only asserts the CSS rules
that implement it.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from urllib.parse import unquote, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FORBIDDEN_CIDS = ("cid=599763", "cid=804616")


def region_slugs(src):
    """Every region folder under content/regions/."""
    base = os.path.join(src, "content", "regions")
    return sorted(d for d in os.listdir(base)
                  if os.path.isdir(os.path.join(base, d)))


def regions_with_guides(src):
    """Region slugs that at least one guide in content/blog/ targets."""
    used = set()
    blog = os.path.join(src, "content", "blog")
    for name in sorted(os.listdir(blog)):
        if not name.endswith(".md") or name.endswith(".kr.md"):
            continue
        m = re.search(r"^regions:\s*\[(.*?)\]", read(os.path.join(blog, name)), re.M)
        if m:
            used.update(re.findall(r'"([^"]+)"', m.group(1)))
    return used


def empty_hubs(src):
    """Hubs with no guide yet - these must stay drafts (docs/editorial-guidelines.md)."""
    used = regions_with_guides(src)
    return [slug for slug in region_slugs(src) if slug not in used]

RESULTS = []


def check(name, ok, detail=""):
    RESULTS.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f" - {detail}" if detail else ""))


def find_hugo():
    for cand in (os.environ.get("HUGO_BIN"),
                 shutil.which("hugo"),
                 os.path.expanduser("~/workspace/hoho-tour/pr-cleanup-20261201/hugo")):
        if cand and os.path.isfile(cand) and os.access(cand, os.X_OK):
            return cand
    return None


class LinkCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        for k, v in attrs:
            if k in ("href", "src") and v:
                self.hrefs.append(v)


def html_files(build_dir):
    out = []
    for base, _dirs, files in os.walk(build_dir):
        for f in files:
            if f.endswith(".html"):
                out.append(os.path.join(base, f))
    return out


def read(path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        return fh.read()


def resolve(build_dir, url):
    """Map a same-site absolute URL path to a built file, or None."""
    p = unquote(urlparse(url).path)
    if not p.startswith("/"):
        return None
    cands = [p.lstrip("/"), p.lstrip("/") + "index.html",
             p.lstrip("/").rstrip("/") + "/index.html"]
    # EN sitemap lives under /en/ but EN pages live at the root.
    if p.startswith("/en/"):
        q = p[3:]
        cands += [q.lstrip("/"), q.lstrip("/") + "index.html"]
    for c in cands:
        full = os.path.join(build_dir, c)
        if os.path.isfile(full):
            return full
    return None


def _tmp_parent():
    """Build dir parent: /tmp when it has room, else scratch next to the repo
    (VM /tmp is a small tmpfs and the photo set does not fit there)."""
    for cand in (os.environ.get("TMPDIR"), "/tmp"):
        if cand and os.path.isdir(cand) and shutil.disk_usage(cand).free > 2 * 1024 ** 3:
            return cand
    sib = os.path.join(os.path.dirname(ROOT), ".hoho-validate-tmp")
    os.makedirs(sib, exist_ok=True)
    return sib


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source-dir", default=ROOT)
    ap.add_argument("--keep-build", action="store_true",
                    help="keep the temp build dir and print its path")
    args = ap.parse_args()
    src = os.path.abspath(args.source_dir)

    # 1. photo-dims duplicate keys (fails the Hugo build outright).
    dims = os.path.join(src, "data", "photo-dims.yaml")
    seen, dups = {}, []
    key_re = re.compile(r"^([A-Za-z0-9_.\-]+):")
    for line in read(dims).splitlines():
        m = key_re.match(line)
        if m:
            if m.group(1) in seen:
                dups.append(m.group(1))
            seen[m.group(1)] = True
    check("photo-dims: no duplicate keys", not dups,
          f"{len(seen)} keys" + (f", duplicates: {sorted(set(dups))}" if dups else ""))

    # 2. Draft hubs: a hub stays a draft only while it has no guide.
    no_guide = empty_hubs(src)
    draft_ok = True
    for slug in region_slugs(src):
        want_draft = slug in no_guide
        for suffix in ("_index.md", "_index.kr.md"):
            p = os.path.join(src, "content", "regions", slug, suffix)
            if not os.path.isfile(p):
                continue
            is_draft = "draft: true" in read(p)
            if is_draft != want_draft:
                draft_ok = False
    check("hubs without guides are draft (others published)", draft_ok,
          f"no-guide hubs: {', '.join(no_guide) if no_guide else 'none'}")
    empty_hub_urls = [f"/{pref}korea/{slug}/" for slug in no_guide
                      for pref in ("", "kr/")]

    # 3. Build.
    hugo = find_hugo()
    if not hugo:
        print("FAIL  hugo binary not found (HUGO_BIN or PATH)")
        return 1
    build_dir = tempfile.mkdtemp(prefix="hoho-validate-", dir=_tmp_parent())
    try:
        proc = subprocess.run(
            [hugo, "--gc", "--minify", "-s", src, "-d", build_dir,
             "--baseURL", "https://hoho-tour.com/"],
            capture_output=True, text=True, timeout=300)
        check("hugo build passes", proc.returncode == 0,
              (proc.stderr.strip().splitlines() or ["ok"])[-1][:160])
        if proc.returncode != 0:
            print(proc.stdout[-2000:])
            print(proc.stderr[-2000:])
            return 1

        pages = html_files(build_dir)
        check("built HTML pages found", len(pages) > 50, f"{len(pages)} pages")

        # 4. H1 on both home pages. It may be sr-only: since 2026-12-01 the home
        # page opens on the destinations map and has no visible hero band, so
        # any <h1> carrying text passes; the label says whether it is sr-only.
        # (The minifier strips attribute quotes.)
        for rel, lang in (("index.html", "EN"), ("kr/index.html", "KR")):
            p = os.path.join(build_dir, rel)
            html = read(p) if os.path.isfile(p) else ""
            m = re.search(r"<h1\b[^>]*>(.*?)</h1>", html, re.S)
            text = re.sub(r"<[^>]+>", "", m.group(1)).strip() if m else ""
            sr_only = bool(m and re.search(r'class=["\']?[^"\'>]*sr-only',
                                           m.group(0)))
            label = "sr-only" if sr_only else "visible"
            check(f"home {lang}: H1 text ({label} ok)", bool(text),
                  text[:60])

        # 5. Affiliate tracking across all built pages (minifier may drop
        # attribute quotes, so the href pattern allows unquoted values).
        href_re = re.compile(r'href=["\']?([^"\'\s>]+)')
        bad_aid, bad_cid, forbidden = [], [], []
        aff_pages = 0
        for p in pages:
            html = read(p)
            if "klook.com" in html or "agoda.com" in html:
                aff_pages += 1
            for href in href_re.findall(html):
                if "klook.com" in href:
                    if href.count("aid=145455") != 1 or "aid=" in href.replace("aid=145455", "", 1):
                        bad_aid.append(href[:100])
                if "agoda.com" in href and "cid=" in href:
                    bad_cid.append(href[:100])
            for needle in FORBIDDEN_CIDS:
                if needle in html:
                    forbidden.append(f"{os.path.relpath(p, build_dir)}: {needle}")
        check("Klook aid=145455 attached exactly once", not bad_aid,
              f"{len(bad_aid)} bad" + (f" e.g. {bad_aid[0]}" if bad_aid else ""))
        check("Agoda links carry no cid (empty until issued)", not bad_cid,
              f"{len(bad_cid)} bad" + (f" e.g. {bad_cid[0]}" if bad_cid else ""))
        check("no forbidden cid values (599763/804616)", not forbidden,
              "; ".join(forbidden[:3]))

        # 6. Disclosure before the first affiliate LINK, on guide pages.
        # (Bare domain mentions do not count: the stops JSON embeds source
        # URLs, which are data, not links. Scoped to /blog/: every page
        # carries the partner-widget link in the footer area, so the rule
        # only has meaning inside article content.)
        disc_bad = []
        for p in pages:
            rel = os.path.relpath(p, build_dir)
            if "/blog/" not in rel:
                continue
            html = read(p)
            aff_hrefs = [(m.start(), m.group(1)) for m in href_re.finditer(html)
                         if "klook.com" in m.group(1) or "agoda.com" in m.group(1)]
            if not aff_hrefs:
                continue
            first_aff = aff_hrefs[0][0]
            disc_en = html.find("affiliate links (Klook)")
            disc_kr = html.find("제휴 링크입니다(Klook)")
            disc = disc_en if disc_en >= 0 else disc_kr
            if disc < 0 or disc > first_aff:
                disc_bad.append(os.path.relpath(p, build_dir))
        check("disclosure precedes first affiliate link", not disc_bad,
              f"{aff_pages} pages with affiliate links" +
              (f", missing/late on: {', '.join(disc_bad[:3])}" if disc_bad else ""))

        # 7. Guide-less hubs unpublished + absent from sitemaps.
        hub_files = [os.path.join(build_dir, h.strip("/"), "index.html")
                     for h in empty_hub_urls]
        check("empty hub pages not built", not any(os.path.isfile(f) for f in hub_files))
        sitemap_text = ""
        for sm in ("en/sitemap.xml", "kr/sitemap.xml"):
            sp = os.path.join(build_dir, sm)
            if os.path.isfile(sp):
                sitemap_text += read(sp)
        check("empty hubs absent from sitemaps",
              not any(h.strip("/") in sitemap_text for h in empty_hub_urls))
        check("EN + KR sitemaps exist",
              os.path.isfile(os.path.join(build_dir, "en/sitemap.xml")) and
              os.path.isfile(os.path.join(build_dir, "kr/sitemap.xml")))

        # 8. Sitemap locs resolve to built files; report newest lastmod.
        locs = re.findall(r"<loc>([^<]+)</loc>", sitemap_text)
        missing = [loc for loc in locs if resolve(build_dir, loc) is None]
        lastmods = re.findall(r"<lastmod>([^<]+)</lastmod>", sitemap_text)
        check("sitemap locs resolve", not missing,
              f"{len(locs)} locs" + (f", missing: {missing[:3]}" if missing else "") +
              (f"; newest lastmod {max(lastmods)}" if lastmods else ""))

        # 9. Internal links resolve.
        broken = []
        for p in pages:
            coll = LinkCollector()
            coll.feed(read(p))
            for href in coll.hrefs:
                if not href.startswith("/") or href.startswith("//"):
                    continue
                if href.startswith("/api/"):
                    continue
                if resolve(build_dir, href) is None:
                    broken.append(f"{os.path.relpath(p, build_dir)} -> {href}")
        check("internal links resolve", not broken,
              f"{len(broken)} broken" + (f" e.g. {broken[0]}" if broken else ""))

        # 10. Ads flag: no manual units while disabled.
        yaml = read(os.path.join(src, "hugo.yaml"))
        enabled = re.search(r"ads:\s*\n\s*enabled:\s*(true|false)", yaml)
        ads_off = bool(enabled) and enabled.group(1) == "false"
        units = sum(read(p).count('<ins class="adsbygoogle"') for p in pages)
        check("no manual AdSense units while ads.enabled=false",
              (ads_off and units == 0) or (not ads_off and units >= 0),
              f"enabled={enabled.group(1) if enabled else '?'}; units={units}")

        # 11. Mobile CSS fixes present.
        css = read(os.path.join(src, "assets", "css", "style.css"))
        check("CSS: mobile map labels 16px",
              bool(re.search(r"@media\(max-width:1079px\)\{\s*\.map-pins\{font-size:16px\}", css)))
        check("CSS: DEALS tab docked bottom-right on mobile",
              bool(re.search(r"@media\(max-width:1079px\)\{\s*\.pw\{right:12px;bottom:12px\}", css)))
        check("CSS: EN mobile nav stays one-row scroller",
              "flex-wrap:nowrap;justify-content:flex-start;overflow-x:auto" in css)
    finally:
        if args.keep_build:
            print("build kept at:", build_dir)
        else:
            shutil.rmtree(build_dir, ignore_errors=True)

    failed = [n for n, ok, _ in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
