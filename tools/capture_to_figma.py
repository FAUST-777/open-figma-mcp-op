#!/usr/bin/env python3
"""OP 正式站 → Figma 擷取工具

模式：
  login    開啟持久化 profile 瀏覽器讓使用者手動登入（FB），session 存檔後續免登入
  nav      用已登入 session 掃出後台所有導覽連結（輸出 JSON）
  capture  依 pages JSON（[{url, captureId, label}]）逐頁注入 Figma capture 腳本並上傳

成功判定：監聽 mcp.figma.com submit endpoint 回 200（captureForDesign 的 promise 成功也不會 resolve，勿等）
"""
import json
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

BASE = "https://admin.example.com"
DASHBOARD = f"{BASE}/next-gen/admin/store-dashboard"
PROFILE_DIR = Path(__file__).resolve().parent.parent / ".op-capture-profile"
CAPTURE_JS_URL = "https://mcp.figma.com/mcp/html-to-design/capture.js"
AD_BLOCK = ["googletagservices", "googlesyndication", "doubleclick", "adgeek", "googletagmanager",
            "google-analytics", "facebook.net", "pubads", "securepubads", "adsystem", "hotjar", "clarity.ms"]


def launch(p, headed=True):
    return p.chromium.launch_persistent_context(
        str(PROFILE_DIR),
        headless=not headed,
        viewport={"width": 1440, "height": 900},
        args=["--disable-blink-features=AutomationControlled"],
    )


BLOCK_IMAGES = {"on": False}


def router(route):
    url = route.request.url
    if BLOCK_IMAGES["on"] and route.request.resource_type == "image":
        try: route.abort()
        except Exception: pass
        return
    if any(d in url for d in AD_BLOCK):
        try: route.abort()
        except Exception: pass
        return
    if route.request.resource_type != "document":
        route.continue_()
        return
    try:
        resp = route.fetch()
        h = {k: v for k, v in resp.headers.items() if not k.lower().startswith("content-security-policy")}
        route.fulfill(response=resp, headers=h)
    except Exception:
        try: route.continue_()
        except Exception: pass


def wait_app_ready(page, extra_ms=2500):
    try:
        page.wait_for_load_state("networkidle", timeout=15000)
    except Exception:
        pass
    page.wait_for_timeout(extra_ms)


def mode_login():
    with sync_playwright() as p:
        ctx = launch(p, headed=True)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(DASHBOARD, wait_until="domcontentloaded")
        print("[login] 請在視窗中完成 FB 登入（勾選保持登入），看到後台後關閉視窗。", flush=True)
        deadline = time.time() + 600
        while time.time() < deadline:
            if not ctx.pages:
                break
            time.sleep(2)
        try: ctx.close()
        except Exception: pass
        print("[login] 完成", flush=True)


def mode_nav():
    with sync_playwright() as p:
        ctx = launch(p, headed=True)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.goto(DASHBOARD, wait_until="domcontentloaded")
        wait_app_ready(page)
        links = page.evaluate("""() => {
            const out = []; const seen = new Set();
            for (const a of document.querySelectorAll('a[href]')) {
                if (!a.href.includes('/next-gen/admin') || seen.has(a.href)) continue;
                seen.add(a.href);
                out.push({ href: a.href, text: (a.innerText || '').trim().slice(0, 40) });
            }
            return out;
        }""")
        print(json.dumps({"current_url": page.url, "links": links}, ensure_ascii=False, indent=2))
        ctx.close()


def ensure_logged_in(page, url):
    if "facebook.com" in page.url:
        print("[capture]   … FB OAuth 自動續期中", flush=True)
        deadline = time.time() + 25
        while time.time() < deadline and "facebook.com" in page.url:
            page.wait_for_timeout(1000)
        page.goto(url, wait_until="domcontentloaded")
        wait_app_ready(page, extra_ms=2000)
    # session 過期（TTL 僅 4 小時）會被導到 admin-login：FB 常駐登入，自動點 FB 登入按鈕即可續期
    if "admin-login" in page.url:
        print("[capture]   … session 過期（4h TTL），自動點 FB 登入", flush=True)
        try:
            page.locator("button:has-text('FB'), a:has-text('FB'), button:has-text('Facebook'), a:has-text('Facebook')").first.click(timeout=8000)
            deadline = time.time() + 45
            while time.time() < deadline and ("facebook.com" in page.url or "admin-login" in page.url):
                page.wait_for_timeout(1000)
            # FB 登入後會出現「請選擇要登入的商城」：選第一個 buydogcat 再按登入（Willie 2026-07-29）
            try:
                if page.locator("text=請選擇要登入的商城").count() > 0:
                    print("[capture]   … 選擇商城 buydogcat", flush=True)
                    page.locator("text=buydogcat").first.click(timeout=5000)
                    page.locator("button:has-text('登入'), a:has-text('登入')").first.click(timeout=5000)
                    page.wait_for_timeout(4000)
            except Exception:
                pass
            page.goto(url, wait_until="domcontentloaded")
            wait_app_ready(page, extra_ms=2500)
        except Exception:
            print("[capture]   ✗ 自動 FB 登入失敗，請跑 login 模式手動登入", flush=True)
            return False
    # 舊版 admin 未登入不導登入頁、直接回 404：以內容標記偵測，暖身續期後重試一次
    try:
        if page.locator("text=您所指定的頁面不存在").count() > 0:
            print("[capture]   … 偵測到 404（舊版 admin session 失效），dashboard 暖身後重試", flush=True)
            page.goto(DASHBOARD, wait_until="domcontentloaded")
            wait_app_ready(page, extra_ms=3000)
            if "admin-login" in page.url or "facebook.com" in page.url:
                if not ensure_logged_in(page, DASHBOARD):
                    return False
            page.goto(url, wait_until="domcontentloaded")
            wait_app_ready(page, extra_ms=3000)
            if page.locator("text=您所指定的頁面不存在").count() > 0:
                print("[capture]   ✗ 重試仍 404，請跑 login 模式手動登入", flush=True)
                return False
    except Exception:
        pass
    # 通過條件：沒有卡在 FB 或站方登入頁（支援 next-gen / 舊版 admin / 外部域名）
    blocked = "facebook.com" in page.url or "facebook-login" in page.url or "admin-login" in page.url
    return not blocked


def mode_capture(pages_file):
    jobs = json.loads(Path(pages_file).read_text())
    results = []
    with sync_playwright() as p:
        ctx = launch(p, headed=True)
        page = ctx.pages[0] if ctx.pages else ctx.new_page()
        page.route("**/*", router)
        submitted = {}
        def on_response(resp):
            u = resp.url
            if "/mcp/capture/" in u and u.rstrip("/").endswith("/submit"):
                cid = u.split("/mcp/capture/")[1].split("/")[0]
                submitted[cid] = resp.status
        page.on("response", on_response)
        capture_js = ctx.request.get(CAPTURE_JS_URL).text()
        # session 暖身：舊版 admin 未登入會直接 404（不導登入頁），先進 next-gen dashboard
        # 觸發 FB OAuth 自動續期，再開始擷取
        print("[capture] session 暖身 → dashboard", flush=True)
        page.goto(DASHBOARD, wait_until="domcontentloaded")
        wait_app_ready(page, extra_ms=3000)
        ensure_logged_in(page, DASHBOARD)
        for job in jobs:
            url, cap_id = job["url"], job["captureId"]
            label = job.get("label", url)
            BLOCK_IMAGES["on"] = bool(job.get("blockImages"))
            print(f"[capture] {label} → {cap_id[:8]}…" + ("（封鎖圖片）" if BLOCK_IMAGES["on"] else ""), flush=True)
            try:
                page.goto(url, wait_until="domcontentloaded")
                wait_app_ready(page, extra_ms=job.get("delayMs", 3500))
                if not ensure_logged_in(page, url):
                    results.append({"label": label, "captureId": cap_id, "status": "not_logged_in", "url": page.url})
                    print("[capture]   ✗ 未登入", flush=True)
                    continue
                page.screenshot(path=str(Path(__file__).resolve().parent.parent / "assets" / f"capture_debug_{cap_id[:8]}.png"))
                page.evaluate("() => document.querySelectorAll('meta[http-equiv=\"Content-Security-Policy\"]').forEach(m => m.remove())")
                page.evaluate("s => { const el = document.createElement('script'); el.textContent = s; document.head.appendChild(el); }", capture_js)
                page.wait_for_timeout(600)
                page.evaluate(
                    """(a) => { window.figma.captureForDesign({
                        captureId: a.c,
                        endpoint: 'https://mcp.figma.com/mcp/capture/' + a.c + '/submit',
                        selector: a.sel
                    }); return true; }""",
                    {"c": cap_id, "sel": job.get("selector", "body")},
                )
                deadline = time.time() + 150
                while time.time() < deadline and cap_id not in submitted:
                    page.wait_for_timeout(1000)
                st = submitted.get(cap_id)
                if st == 200:
                    results.append({"label": label, "captureId": cap_id, "status": "submitted"})
                    print("[capture]   ✓ 已送出 (200)", flush=True)
                elif st:
                    results.append({"label": label, "captureId": cap_id, "status": f"submit_http_{st}"})
                    print(f"[capture]   ✗ submit HTTP {st}", flush=True)
                else:
                    results.append({"label": label, "captureId": cap_id, "status": "submit_timeout"})
                    print("[capture]   ✗ 150s 內未見 submit", flush=True)
            except Exception as e:
                results.append({"label": label, "captureId": cap_id, "status": "error", "error": str(e)[:200]})
                print(f"[capture]   ✗ 失敗: {str(e)[:120]}", flush=True)
        ctx.close()
    out = Path(pages_file).with_suffix(".results.json")
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2))
    ok = sum(1 for r in results if r["status"] == "submitted")
    print(f"[capture] 完成 {ok}/{len(results)} 頁成功，結果 → {out}", flush=True)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    if mode == "login":
        mode_login()
    elif mode == "nav":
        mode_nav()
    elif mode == "capture" and len(sys.argv) > 2:
        mode_capture(sys.argv[2])
    else:
        print(__doc__)
        sys.exit(1)
