from __future__ import annotations

import argparse
import ctypes
import json
import socket
import sys
import threading
import time
import traceback
from pathlib import Path

import uvicorn
import uvicorn.lifespan.on  # noqa: F401 - required for PyInstaller frozen bundle
import uvicorn.loops.asyncio  # noqa: F401 - required for PyInstaller frozen bundle
import uvicorn.protocols.http.h11_impl  # noqa: F401 - required for PyInstaller frozen bundle
import webview

from app.db import get_section_counts, init_db
from app.main import STATIC_DIR, app


def _find_free_port(host: str = "127.0.0.1") -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind((host, 0))
        return int(sock.getsockname()[1])


def _show_error_dialog(title: str, message: str) -> None:
    if sys.platform == "win32":
        ctypes.windll.user32.MessageBoxW(0, message, title, 0x10)
    else:
        print(f"{title}: {message}", file=sys.stderr)


def _run_self_check(output_path: str | None = None) -> int:
    from webview.guilib import initialize as init_gui

    required_files = ["index.html", "css/styles.css", "js/app.js"]
    missing = [rel for rel in required_files if not (STATIC_DIR / rel).is_file()]

    config = uvicorn.Config(
        app,
        host="127.0.0.1",
        port=0,
        loop="asyncio",
        http="h11",
        lifespan="on",
        ws="none",
        log_config=None,
        access_log=False,
    )

    db_path = init_db()
    section_counts = get_section_counts(db_path)

    gui_lib = init_gui()
    gui_renderer = getattr(gui_lib, "renderer", None)

    result = {
        "ok": len(missing) == 0 and bool(gui_renderer) and section_counts.get("dotes", 0) > 0,
        "frozen": bool(getattr(sys, "frozen", False)),
        "static_dir": str(STATIC_DIR),
        "db_path": str(db_path),
        "section_counts": section_counts,
        "missing_static": missing,
        "routes": [getattr(route, "path", "") for route in app.routes],
        "uvicorn_app_loaded": config.app is app,
        "gui_renderer": gui_renderer,
    }

    payload = json.dumps(result, ensure_ascii=False, indent=2)
    if output_path:
        Path(output_path).write_text(payload, encoding="utf-8")
    elif sys.stdout is not None:
        print(payload)

    return 0 if result["ok"] else 1


def _start_embedded_server(host: str, port: int) -> tuple[uvicorn.Server, threading.Thread, list[BaseException]]:
    config = uvicorn.Config(
        app,
        host=host,
        port=port,
        loop="asyncio",
        http="h11",
        lifespan="on",
        ws="none",
        log_config=None,
        access_log=False,
    )
    server = uvicorn.Server(config)
    server.install_signal_handlers = lambda: None  # type: ignore[method-assign]
    errors: list[BaseException] = []

    def _serve() -> None:
        try:
            server.run()
        except BaseException as exc:  # pragma: no cover - defensive runtime guard
            errors.append(exc)

    thread = threading.Thread(target=_serve, name="ProyectoDndServer", daemon=True)
    thread.start()

    deadline = time.monotonic() + 10.0
    while not server.started:
        if errors:
            raise RuntimeError(f"Error al iniciar el servidor interno: {errors[0]}") from errors[0]
        if time.monotonic() > deadline:
            raise TimeoutError("Tiempo de espera agotado al iniciar el servidor interno.")
        time.sleep(0.03)

    return server, thread, errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Lanzador de escritorio para ProyectoDnd")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verifica recursos internos y dependencias sin abrir ventana.",
    )
    parser.add_argument(
        "--check-out",
        default=None,
        help="Archivo opcional donde escribir el resultado JSON de --check.",
    )
    args = parser.parse_args(argv)

    if args.check:
        return _run_self_check(args.check_out)

    host = "127.0.0.1"
    port = _find_free_port(host)
    server: uvicorn.Server | None = None
    thread: threading.Thread | None = None

    try:
        server, thread, _ = _start_embedded_server(host, port)
        url = f"http://{host}:{port}/"

        webview.create_window(
            title="ProyectoDnd",
            url=url,
            width=1240,
            height=820,
            min_size=(860, 580),
            background_color="#FAFAFB",
        )
        webview.start()
        return 0
    except Exception:
        _show_error_dialog(
            "ProyectoDnd — Error al iniciar",
            f"No se pudo iniciar la aplicación:\n\n{traceback.format_exc()}",
        )
        return 1
    finally:
        if server is not None:
            server.should_exit = True
        if thread is not None and thread.is_alive():
            thread.join(timeout=3.0)


if __name__ == "__main__":
    raise SystemExit(main())
