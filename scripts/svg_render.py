"""Render preflighted static SVG with an installed engine, without installs.

Callers must lint the source. Rendering is technical evidence, never inspection.
One browser session is reused when available. Inkscape uses a private temporary
file per render and does not change source bytes or the user's editor session.
"""
import base64
import importlib.util
import math
import shutil
import struct
import subprocess
import tempfile
from contextlib import ExitStack
from pathlib import Path

BACKENDS = ("auto", "browser", "cairo", "inkscape")


def pixel_size(width, height):
    if any(type(v) is not int or not 1 <= v <= 8192 for v in (width, height)):
        raise ValueError("Render dimensions must be integers from 1 to 8192")
    if width * height > 32_000_000:
        raise ValueError("Render exceeds 32 million pixels; lower the zoom")
    return width, height


def png_size(data):
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("Renderer did not return a PNG")
    return struct.unpack(">II", data[16:24])


class Renderer:
    def __init__(self, backend="auto"):
        if backend not in BACKENDS:
            raise ValueError("Unknown renderer: " + str(backend))
        self.requested = backend
        self.backend = None
        self.version = ""
        self.failures = []
        self.stack = ExitStack()

    def __enter__(self):
        choices = ("browser", "cairo", "inkscape") if self.requested == "auto" else (self.requested,)
        for choice in choices:
            attempt = ExitStack()
            try:
                if choice == "browser":
                    from playwright.sync_api import sync_playwright
                    pw = attempt.enter_context(sync_playwright())
                    browser = pw.chromium.launch(headless=True)
                    attempt.callback(browser.close)
                    page = browser.new_page(device_scale_factor=1)
                    page.route("**/*", lambda route: route.abort())
                    self.page = page
                    self.version = browser.version
                elif choice == "cairo":
                    import cairosvg
                    self.cairo = cairosvg
                    self.version = str(getattr(cairosvg, "__version__", "unknown"))
                else:
                    self.executable = shutil.which("inkscape")
                    if not self.executable:
                        raise ValueError("Inkscape is not on PATH")
                    result = subprocess.run([self.executable, "--version"], capture_output=True, timeout=15, check=True)
                    self.version = result.stdout.decode("utf-8", errors="replace").strip().splitlines()[0]
                self.backend = choice
                # Check execution, not merely whether a package or command exists.
                probe = b'<svg xmlns="http://www.w3.org/2000/svg" width="8" height="8" viewBox="0 0 8 8"><rect x="1" y="1" width="6" height="6" fill="#167a71"/></svg>'
                self.render(probe, 8, 8)
                self.stack.enter_context(attempt.pop_all())
                return self
            except Exception as exc:
                attempt.close()
                self.backend = None
                self.failures.append(choice + ": " + (str(exc).splitlines() or [type(exc).__name__])[0])
        self.stack.close()
        raise ValueError("No working installed renderer. " + "; ".join(self.failures))

    def __exit__(self, *args):
        return self.stack.__exit__(*args)

    def render(self, data, width, height, background=None):
        width, height = pixel_size(width, height)
        if background not in (None, "white", "black", "gray"):
            raise ValueError("Use transparent, white, black or gray background")
        if self.backend == "browser":
            self.page.set_viewport_size({"width": width, "height": height})
            url = "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")
            bg = background or "transparent"
            self.page.set_content(f'<html><body style="margin:0;background:{bg};overflow:hidden"><img id="art" src="{url}" style="display:block;width:{width}px;height:{height}px;object-fit:contain"></body></html>')
            self.page.locator("#art").evaluate("(el)=>el.decode()")
            raw = self.page.screenshot(omit_background=background is None)
        elif self.backend == "cairo":
            raw = self.cairo.svg2png(bytestring=data, output_width=width, output_height=height, background_color=background, unsafe=False)
        elif self.backend == "inkscape":
            with tempfile.TemporaryDirectory(prefix="svg-render-") as temp:
                source, target = Path(temp) / "input.svg", Path(temp) / "output.png"
                source.write_bytes(data)
                cmd = [self.executable, str(source), "--export-area-page", "--export-type=png", "--export-filename=" + str(target), "--export-width=" + str(width), "--export-height=" + str(height), "--export-background-opacity=" + ("1" if background else "0")]
                if background:
                    cmd.append("--export-background=" + background)
                result = subprocess.run(cmd, capture_output=True, timeout=45, check=False)
                if result.returncode or not target.is_file():
                    detail = result.stderr.decode("utf-8", errors="replace")[-1200:]
                    raise ValueError("Inkscape export failed: " + detail)
                raw = target.read_bytes()
        else:
            raise ValueError("Open a Renderer context before rendering")
        if png_size(raw) != (width, height):
            raise ValueError("Unexpected render size. Check SVG page dimensions and viewBox aspect ratio")
        return raw


def doctor():
    """Return observed render availability. Does not install or approve anything."""
    result = []
    for backend in BACKENDS[1:]:
        try:
            with Renderer(backend) as engine:
                result.append({"backend": backend, "available": True, "version": engine.version})
        except (ValueError, OSError, ImportError) as exc:
            result.append({"backend": backend, "available": False, "reason": str(exc)})
    return result
