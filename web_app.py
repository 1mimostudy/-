"""Local web console for Access WeChat Article."""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import threading
import time
import uuid
import webbrowser
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse


PROJECT_ROOT = Path(__file__).resolve().parent
WEB_ROOT = PROJECT_ROOT / "web"
WORKER_PATH = PROJECT_ROOT / "web_worker.py"
TASKS = {}
TASK_LOCK = threading.Lock()
ALLOWED_MODES = {
    "public_link",
    "article_list",
    "saved_content",
    "saved_details",
    "single_article",
    "date_range",
}


def task_snapshot(task):
    return {
        "id": task["id"],
        "mode": task["mode"],
        "status": task["status"],
        "created_at": task["created_at"],
        "started_at": task.get("started_at"),
        "finished_at": task.get("finished_at"),
        "exit_code": task.get("exit_code"),
        "logs": list(task["logs"]),
    }


def append_log(task_id, line):
    with TASK_LOCK:
        task = TASKS.get(task_id)
        if task is None:
            return
        task["logs"].append(line.rstrip())
        task["logs"] = task["logs"][-500:]


def execute_task(task_id, payload):
    with TASK_LOCK:
        task = TASKS[task_id]
        task["status"] = "running"
        task["started_at"] = time.time()

    command = [sys.executable, "-u", str(WORKER_PATH)]
    creation_flags = subprocess.CREATE_NO_WINDOW if os.name == "nt" else 0

    try:
        process = subprocess.Popen(
            command,
            cwd=str(PROJECT_ROOT),
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            bufsize=1,
            creationflags=creation_flags,
        )
        serialized = json.dumps(payload, ensure_ascii=False)
        process.stdin.write(serialized)
        process.stdin.close()

        for line in process.stdout:
            append_log(task_id, line)

        exit_code = process.wait()
        with TASK_LOCK:
            task = TASKS[task_id]
            task["exit_code"] = exit_code
            task["status"] = "completed" if exit_code == 0 else "failed"
            task["finished_at"] = time.time()
    except Exception as error:
        append_log(task_id, f"[SERVER] Unable to run worker: {error}")
        with TASK_LOCK:
            task = TASKS[task_id]
            task["exit_code"] = -1
            task["status"] = "failed"
            task["finished_at"] = time.time()


class ConsoleHandler(SimpleHTTPRequestHandler):
    server_version = "WeChatFieldConsole/1.0"

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_ROOT), **kwargs)

    def log_message(self, fmt, *args):
        print(f"[HTTP] {self.address_string()} {fmt % args}")

    def send_json(self, data, status=HTTPStatus.OK):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = urlparse(self.path).path
        if path == "/api/health":
            with TASK_LOCK:
                running = any(task["status"] == "running" for task in TASKS.values())
            self.send_json({
                "ok": True,
                "running": running,
                "python": sys.version.split()[0],
                "project": str(PROJECT_ROOT),
            })
            return

        if path.startswith("/api/tasks/"):
            task_id = path.rsplit("/", 1)[-1]
            with TASK_LOCK:
                task = TASKS.get(task_id)
                snapshot = task_snapshot(task) if task else None
            if snapshot is None:
                self.send_json({"error": "Task not found"}, HTTPStatus.NOT_FOUND)
            else:
                self.send_json(snapshot)
            return

        if path == "/":
            self.path = "/index.html"
        super().do_GET()

    def do_POST(self):
        path = urlparse(self.path).path
        if path != "/api/tasks":
            self.send_json({"error": "Not found"}, HTTPStatus.NOT_FOUND)
            return

        try:
            content_length = int(self.headers.get("Content-Length", "0"))
            if content_length <= 0 or content_length > 256_000:
                raise ValueError("Invalid request size")
            payload = json.loads(self.rfile.read(content_length).decode("utf-8"))
            mode = payload.get("mode")
            if mode not in ALLOWED_MODES:
                raise ValueError("Unsupported task mode")
        except (ValueError, json.JSONDecodeError) as error:
            self.send_json({"error": str(error)}, HTTPStatus.BAD_REQUEST)
            return

        with TASK_LOCK:
            running = any(task["status"] in {"queued", "running"} for task in TASKS.values())
            if running:
                self.send_json(
                    {"error": "\u5df2\u6709\u91c7\u96c6\u4efb\u52a1\u6b63\u5728\u8fd0\u884c\uff0c\u8bf7\u7b49\u5f85\u5f53\u524d\u4efb\u52a1\u5b8c\u6210"},
                    HTTPStatus.CONFLICT,
                )
                return

            task_id = uuid.uuid4().hex[:12]
            TASKS[task_id] = {
                "id": task_id,
                "mode": mode,
                "status": "queued",
                "created_at": time.time(),
                "logs": ["[SERVER] Task queued"],
            }

        thread = threading.Thread(
            target=execute_task,
            args=(task_id, payload),
            daemon=True,
            name=f"collector-{task_id}",
        )
        thread.start()
        self.send_json({"task_id": task_id, "status": "queued"}, HTTPStatus.ACCEPTED)


def main():
    parser = argparse.ArgumentParser(description="Access WeChat Article local web console")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8787, type=int)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    if not WEB_ROOT.exists():
        raise SystemExit(f"Web assets not found: {WEB_ROOT}")

    server = ThreadingHTTPServer((args.host, args.port), ConsoleHandler)
    url = f"http://{args.host}:{args.port}"
    print(f"Local console: {url}")
    print("Press Ctrl+C to stop")

    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping local console...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()

