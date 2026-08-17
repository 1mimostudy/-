"""Subprocess entry point used by the local web console."""

import json
import sys
import traceback

from src.all_process import AccessWechatArticle


def require(payload, key):
    value = payload.get(key)
    if value is None or (isinstance(value, str) and not value.strip()):
        raise ValueError(f"Missing required field: {key}")
    return value.strip() if isinstance(value, str) else value


def run(payload):
    mode = require(payload, "mode")
    awa = AccessWechatArticle()

    if mode == "public_link":
        awa.get_public_main_link(require(payload, "article_url"))
    elif mode == "article_list":
        token = require(payload, "token")
        if payload.get("all_pages"):
            awa.get_article_list(token, 0)
        else:
            page_start = int(payload.get("page_start") or 1)
            page_end = int(payload.get("page_end") or page_start)
            awa.get_article_list(token, page_start, page_end)
    elif mode == "saved_content":
        awa.save_article_content(require(payload, "nickname"))
    elif mode == "saved_details":
        awa.save_article_details(require(payload, "token"))
    elif mode == "single_article":
        result = awa.save_single_article(require(payload, "article_url"))
        if result is None:
            raise RuntimeError("Single article download failed")
    elif mode == "date_range":
        result = awa.get_articles_by_date(
            require(payload, "token"),
            require(payload, "start_date"),
            require(payload, "end_date"),
            bool(payload.get("download_content")),
            bool(payload.get("download_details")),
        )
        if result is None:
            raise RuntimeError("Date-range task did not return articles")
    else:
        raise ValueError(f"Unsupported mode: {mode}")


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", line_buffering=True)
        sys.stderr.reconfigure(encoding="utf-8", line_buffering=True)

    try:
        payload = json.loads(sys.stdin.read())
        print(f"[WEB] Task started: {payload.get('mode', 'unknown')}", flush=True)
        run(payload)
        print("[WEB] Task completed", flush=True)
        return 0
    except Exception as error:
        print(f"[WEB] Task failed: {error}", flush=True)
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

