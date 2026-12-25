#!/usr/bin/env python3
"""BFS 掃出 next-gen admin 全站連結（深度 2），輸出 sitemap JSON"""
import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "https://admin.example.com"
SEED = f"{BASE}/next-gen/admin/store-dashboard"
PROFILE_DIR = Path(__file__).resolve().parent.parent / ".op-capture-profile"

COLLECT_JS = """() => {
    const out = [];
    for (const a of document.querySelectorAll('a[href]')) {
        if (a.href.includes('/next-gen/admin'))
            out.push({ href: a.href.split('#')[0].split('?')[0], text: (a.innerText || '').trim().slice(0, 40) });
    }
    document.querySelectorAll('[aria-expanded="false"]').forEach(el => { try { el.click(); } catch (e) {} });
    return out;
}"""


def collect(page):
    links = page.evaluate(COLLECT_JS)
    page.wait_for_timeout(800)
    links += page.evaluate(COLLECT_JS)
    return links


with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(
        str(PROFILE_DIR), headless=False, viewport={"width": 1440, "height": 900},
        args=["--disable-blink-features=AutomationControlled"],
    )
    page = ctx.pages[0] if ctx.pages else ctx.new_page()
    found = {}   # href -> text
    def add(links):
        new = []
        for l in links:
            h = l["href"].rstrip("/")
            if "/next-gen/admin-login" in h:
                continue
            if h not in found:
                found[h] = l["text"]
                new.append(h)
            elif l["text"] and not found[h]:
                found[h] = l["text"]
        return new

    page.goto(SEED, wait_until="domcontentloaded")
    try:
        page.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        pass
    page.wait_for_timeout(2000)
    queue = add(collect(page))
    visited = {SEED.rstrip("/")}

    for href in list(queue):
        if href in visited:
            continue
        visited.add(href)
        try:
            page.goto(href, wait_until="domcontentloaded")
            try:
                page.wait_for_load_state("networkidle", timeout=12000)
            except Exception:
                pass
            page.wait_for_timeout(1500)
            add(collect(page))
            print(f"[crawl] {href} ✓", flush=True)
        except Exception as e:
            print(f"[crawl] {href} ✗ {str(e)[:80]}", flush=True)
    ctx.close()

out = [{"url": k, "text": v} for k, v in sorted(found.items())]
Path("sitemap.json").write_text(json.dumps(out, ensure_ascii=False, indent=2))
print(f"[crawl] total {len(out)} unique pages → sitemap.json", flush=True)
