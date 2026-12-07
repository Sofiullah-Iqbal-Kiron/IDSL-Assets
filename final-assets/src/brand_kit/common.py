"""Shared utilities for building the Isaac Digital Solution Lab (IDSL) Brand Kit."""
from __future__ import annotations

import base64
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FINAL_ASSETS = ROOT / "final-assets"
BRAND_KIT = FINAL_ASSETS / "outputs"
PRIVATE_OUTPUTS = FINAL_ASSETS / "private-outputs"
CONFIG_PATH = Path(__file__).resolve().parent / "brand-config.json"
PRIVATE_CONFIG_PATH = Path(__file__).resolve().parent / "brand-config.private.json"
LOGO_OUTPUTS = BRAND_KIT
LOGO_DIGITAL = LOGO_OUTPUTS / "digital"
LOGO_WEB = LOGO_OUTPUTS / "web"
FONT_MANROPE = FINAL_ASSETS / "fonts" / "manrope" / "Manrope-Variable.ttf"


def find_chrome() -> str:
    """Locate a Chrome/Chromium binary via CHROME_BIN, PATH, or Playwright cache."""
    env_bin = os.environ.get("CHROME_BIN")
    if env_bin and os.path.exists(env_bin):
        return env_bin
    for name in ("google-chrome", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    pw_cache = Path.home() / ".cache" / "ms-playwright"
    if pw_cache.exists():
        for exe in sorted(pw_cache.glob("chromium-*/chrome-linux*/chrome"), reverse=True):
            if exe.exists():
                return str(exe)
    raise FileNotFoundError(
        "Headless Chrome/Chromium not found. Install Chrome/Chromium or set CHROME_BIN."
    )


def _deep_merge(base: dict, override: dict) -> dict:
    merged = dict(base)
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(merged.get(k), dict):
            merged[k] = _deep_merge(merged[k], v)
        else:
            merged[k] = v
    return merged


def load_config(include_private: bool = False) -> dict:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        cfg = json.load(f)
    if include_private:
        if not PRIVATE_CONFIG_PATH.exists():
            raise FileNotFoundError(
                f"Private config not found at {PRIVATE_CONFIG_PATH}. "
                "Copy brand-config.private.example.json to brand-config.private.json first."
            )
        with open(PRIVATE_CONFIG_PATH, encoding="utf-8") as pf:
            cfg = _deep_merge(cfg, json.load(pf))
    return cfg


def load_svg_raw(name: str, folder: Path = LOGO_DIGITAL) -> str:
    """Read an SVG file and strip the XML declaration for clean inline embedding."""
    text = (folder / name).read_text(encoding="utf-8")
    text = re.sub(r"<\?xml[^>]*\?>\s*", "", text)
    return text.strip()


def svg_data_uri(name: str, folder: Path = LOGO_DIGITAL) -> str:
    raw = (folder / name).read_bytes()
    b64 = base64.b64encode(raw).decode("ascii")
    return f"data:image/svg+xml;base64,{b64}"


def svg_inner_and_viewbox(name: str, folder: Path = LOGO_DIGITAL) -> tuple[str, str]:
    raw = load_svg_raw(name, folder)
    m_vb = re.search(r'viewBox="([^"]+)"', raw)
    vb = m_vb.group(1) if m_vb else "0 0 256 256"
    m_in = re.search(r"<svg[^>]*>(.*)</svg>", raw, flags=re.S)
    inner = m_in.group(1).strip() if m_in else raw
    return vb, inner


def font_face_css(relative_to: Path | None = None, embed_base64: bool = False) -> str:
    """Return @font-face CSS for Manrope variable font."""
    if embed_base64:
        b64 = base64.b64encode(FONT_MANROPE.read_bytes()).decode("ascii")
        src = f"url('data:font/ttf;base64,{b64}') format('truetype')"
    elif relative_to is not None:
        rel = os.path.relpath(FONT_MANROPE, relative_to).replace("\\", "/")
        src = f"url('{rel}') format('truetype')"
    else:
        src = f"url('file://{FONT_MANROPE}') format('truetype')"
    return f"""
@font-face {{
  font-family: 'Manrope';
  src: {src};
  font-weight: 200 800;
  font-style: normal;
  font-display: swap;
}}
"""


def render_html_to_pdf(html_path: Path, pdf_path: Path) -> None:
    chrome = find_chrome()
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        chrome,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path.resolve()}",
        f"file://{html_path.resolve()}",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 or not pdf_path.exists() or pdf_path.stat().st_size == 0:
        raise RuntimeError(f"PDF render failed for {html_path}: {res.stderr}")


def render_html_to_png(html_str: str, png_path: Path, width: int, height: int, scale: int = 1) -> None:
    chrome = find_chrome()
    png_path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(
        "w", suffix=".html", dir=png_path.parent, delete=False, encoding="utf-8"
    ) as tmp:
        tmp.write(html_str)
        tmp_path = Path(tmp.name)
    try:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--hide-scrollbars",
            f"--force-device-scale-factor={scale}",
            f"--window-size={width},{height}",
            f"--screenshot={png_path.resolve()}",
            f"file://{tmp_path.resolve()}",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if res.returncode != 0 or not png_path.exists() or png_path.stat().st_size == 0:
            raise RuntimeError(f"PNG render failed for {png_path}: {res.stderr}")
    finally:
        tmp_path.unlink(missing_ok=True)


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def relative_luminance(hex_color: str) -> float:
    def ch(c: int) -> float:
        s = c / 255.0
        return s / 12.92 if s <= 0.03928 else ((s + 0.055) / 1.055) ** 2.4

    r, g, b = hex_to_rgb(hex_color)
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(hex_a: str, hex_b: str) -> float:
    la = relative_luminance(hex_a)
    lb = relative_luminance(hex_b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def wcag_badge(ratio: float) -> str:
    if ratio >= 7.0:
        return "AAA"
    if ratio >= 4.5:
        return "AA"
    if ratio >= 3.0:
        return "AA Large"
    return "Graphic Only"
