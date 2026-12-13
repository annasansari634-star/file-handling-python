from __future__ import annotations

from datetime import datetime
from pathlib import Path
import html
import streamlit as st


# ---------------------------------------------------------------------------
# Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="StackFS — Python File Management",
    page_icon=":material/layers:",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DEFAULT_WORKSPACE = Path(__file__).resolve().parent / "workspace"


# ---------------------------------------------------------------------------
# Safe Raw HTML / SVG Helper (Prevents CommonMark Blank-Line / Indent Splits)
# ---------------------------------------------------------------------------
def render_raw_html(markup: str) -> None:
    cleaned = "\n".join(line.strip() for line in markup.splitlines() if line.strip())
    st.markdown(cleaned, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# Sculptural 3D Glass SVG Assets (Single-Line Safe)
# ---------------------------------------------------------------------------
BRAND_LOGO_SVG = (
    '<svg width="26" height="26" viewBox="0 0 28 28" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<rect x="4" y="15" width="20" height="7" rx="2.5" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.28)" stroke-width="1.2"/>'
    '<rect x="4" y="10" width="20" height="7" rx="2.5" fill="rgba(255,255,255,0.16)" stroke="rgba(255,255,255,0.38)" stroke-width="1.2"/>'
    '<rect x="4" y="5" width="20" height="7" rx="2.5" fill="rgba(255,255,255,0.92)"/>'
    '</svg>'
)

HERO_SCULPTURE_SVG = (
    '<svg viewBox="0 0 420 320" fill="none" xmlns="http://www.w3.org/2000/svg" class="hero-svg">'
    '<defs>'
    '<radialGradient id="ambientGlow" cx="50%" cy="50%" r="50%">'
    '<stop offset="0%" stop-color="#b9a7ff" stop-opacity="0.22"/>'
    '<stop offset="55%" stop-color="#8fd4ff" stop-opacity="0.09"/>'
    '<stop offset="100%" stop-color="#090a0f" stop-opacity="0"/>'
    '</radialGradient>'
    '<linearGradient id="glassBack" x1="60" y1="50" x2="340" y2="270" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#ffffff" stop-opacity="0.14"/>'
    '<stop offset="50%" stop-color="#b8b5ff" stop-opacity="0.06"/>'
    '<stop offset="100%" stop-color="#ffffff" stop-opacity="0.02"/>'
    '</linearGradient>'
    '<linearGradient id="glassFront" x1="80" y1="90" x2="350" y2="290" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#ffffff" stop-opacity="0.20"/>'
    '<stop offset="45%" stop-color="#c6d8ff" stop-opacity="0.07"/>'
    '<stop offset="100%" stop-color="#14161f" stop-opacity="0.68"/>'
    '</linearGradient>'
    '<linearGradient id="ribbonGrad" x1="70" y1="190" x2="360" y2="85" gradientUnits="userSpaceOnUse">'
    '<stop offset="0%" stop-color="#d7c8ff" stop-opacity="0.72"/>'
    '<stop offset="48%" stop-color="#aee4ff" stop-opacity="0.64"/>'
    '<stop offset="100%" stop-color="#bcefd9" stop-opacity="0.62"/>'
    '</linearGradient>'
    '<linearGradient id="rimStroke" x1="0" y1="0" x2="1" y2="1">'
    '<stop offset="0%" stop-color="#ffffff" stop-opacity="0.52"/>'
    '<stop offset="55%" stop-color="#ffffff" stop-opacity="0.14"/>'
    '<stop offset="100%" stop-color="#ffffff" stop-opacity="0.05"/>'
    '</linearGradient>'
    '<filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">'
    '<feDropShadow dx="0" dy="22" stdDeviation="20" flood-color="#000000" flood-opacity="0.65"/>'
    '</filter>'
    '</defs>'
    '<ellipse cx="220" cy="165" rx="185" ry="140" fill="url(#ambientGlow)"/>'
    '<g transform="translate(0, -4)" filter="url(#softShadow)">'
    '<path d="M92 66C92 54.9543 100.954 46 112 46H172C179.4 46 186.2 49.9 190 56.2L197.5 68.5C200.2 72.9 205 75.5 210.2 75.5H312C323.046 75.5 332 84.4543 332 95.5V228C332 239.046 323.046 248 312 248H112C100.954 248 92 239.046 92 228V66Z" fill="url(#glassBack)" stroke="url(#rimStroke)" stroke-width="1.3"/>'
    '</g>'
    '<g transform="rotate(-5 215 150)">'
    '<rect x="122" y="76" width="186" height="142" rx="18" fill="rgba(255,255,255,0.06)" stroke="rgba(255,255,255,0.22)" stroke-width="1.1"/>'
    '<rect x="142" y="100" width="84" height="7" rx="3.5" fill="rgba(255,255,255,0.34)"/>'
    '<rect x="142" y="117" width="138" height="5" rx="2.5" fill="rgba(255,255,255,0.16)"/>'
    '<rect x="142" y="130" width="112" height="5" rx="2.5" fill="rgba(255,255,255,0.12)"/>'
    '</g>'
    '<path d="M52 212C102 226 140 162 198 156C256 150 288 188 358 112C368 101 378 116 367 128C294 210 250 174 196 182C142 190 108 250 48 232C38 229 42 209 52 212Z" fill="url(#ribbonGrad)" fill-opacity="0.34" stroke="rgba(255,255,255,0.45)" stroke-width="1.1"/>'
    '<g filter="url(#softShadow)">'
    '<rect x="84" y="114" width="256" height="152" rx="24" fill="url(#glassFront)" stroke="url(#rimStroke)" stroke-width="1.4"/>'
    '<line x1="108" y1="115.2" x2="316" y2="115.2" stroke="rgba(255,255,255,0.48)" stroke-width="1.2" stroke-linecap="round"/>'
    '<rect x="110" y="144" width="44" height="44" rx="13" fill="rgba(255,255,255,0.08)" stroke="rgba(255,255,255,0.22)" stroke-width="1"/>'
    '<path d="M127 166H137M132 161V171" stroke="rgba(255,255,255,0.85)" stroke-width="1.8" stroke-linecap="round"/>'
    '<rect x="168" y="152" width="96" height="8" rx="4" fill="rgba(255,255,255,0.38)"/>'
    '<rect x="168" y="168" width="136" height="6" rx="3" fill="rgba(255,255,255,0.16)"/>'
    '<rect x="110" y="218" width="66" height="22" rx="11" fill="rgba(255,255,255,0.10)" stroke="rgba(255,255,255,0.20)" stroke-width="1"/>'
    '<circle cx="123" cy="229" r="3.5" fill="#9ce8c8"/>'
    '<rect x="132" y="226.5" width="32" height="5" rx="2.5" fill="rgba(255,255,255,0.55)"/>'
    '</g>'
    '</svg>'
)

BENTO_ICONS = {
    "Create": (
        '<svg width="26" height="26" viewBox="0 0 28 28" fill="none">'
        '<rect x="5" y="4" width="14" height="18" rx="3.5" fill="rgba(255,255,255,0.26)" stroke="rgba(255,255,255,0.65)" stroke-width="1.3"/>'
        '<rect x="9" y="7" width="14" height="17" rx="3.5" fill="rgba(220,204,255,0.42)" stroke="rgba(255,255,255,0.85)" stroke-width="1.3"/>'
        '<path d="M16 12.5V18.5M13 15.5H19" stroke="#ffffff" stroke-width="1.8" stroke-linecap="round"/>'
        '</svg>'
    ),
    "Read": (
        '<svg width="26" height="26" viewBox="0 0 28 28" fill="none">'
        '<rect x="5" y="5" width="18" height="18" rx="4" fill="rgba(182,226,255,0.32)" stroke="rgba(255,255,255,0.82)" stroke-width="1.3"/>'
        '<path d="M9.5 11H18.5M9.5 14.5H18.5M9.5 18H14.5" stroke="#ffffff" stroke-width="1.7" stroke-linecap="round"/>'
        '</svg>'
    ),
    "Update": (
        '<svg width="26" height="26" viewBox="0 0 28 28" fill="none">'
        '<path d="M6 19.5L14 23.5L22 19.5" stroke="rgba(255,255,255,0.45)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M6 14.5L14 18.5L22 14.5" stroke="rgba(255,255,255,0.72)" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M14 5L22 9L14 13L6 9L14 5Z" fill="rgba(184,242,214,0.42)" stroke="#ffffff" stroke-width="1.4" stroke-linejoin="round"/>'
        '</svg>'
    ),
    "Delete": (
        '<svg width="26" height="26" viewBox="0 0 28 28" fill="none">'
        '<rect x="7" y="8" width="14" height="15" rx="3.5" fill="rgba(255,208,180,0.34)" stroke="rgba(255,255,255,0.82)" stroke-width="1.3"/>'
        '<path d="M5.5 8H22.5M11 5.5H17" stroke="#ffffff" stroke-width="1.6" stroke-linecap="round"/>'
        '<path d="M11.5 12.5V18.5M16.5 12.5V18.5" stroke="#ffffff" stroke-width="1.5" stroke-linecap="round"/>'
        '</svg>'
    ),
}


# ---------------------------------------------------------------------------
# File-System Logic (Preserves main.py CRUD Behavior)
# ---------------------------------------------------------------------------
def ensure_workspace(workspace: Path) -> Path:
    workspace.mkdir(parents=True, exist_ok=True)
    return workspace


def resolve_file_path(workspace: Path, raw_name: str) -> tuple[bool, Path | None, str]:
    cleaned = raw_name.strip()
    if not cleaned:
        return False, None, "Please enter a file name."

    candidate = Path(cleaned)
    target = candidate.resolve() if candidate.is_absolute() else (workspace / candidate).resolve()
    workspace_resolved = workspace.resolve()

    if workspace_resolved not in target.parents and target != workspace_resolved:
        return False, None, "File path must remain inside the active workspace directory."
    if target == workspace_resolved or target.is_dir():
        return False, None, "Target path must point to a file, not a directory."

    return True, target, ""


def create_file(workspace: Path, name: str, data: str) -> tuple[bool, str]:
    try:
        ok, path, err = resolve_file_path(workspace, name)
        if not ok or path is None:
            return False, err

        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fs:
                fs.write(data)
            return True, f"File '{path.name}' created successfully."
        return False, f"Error: File '{path.name}' already exists."
    except Exception as err:
        return False, f"An error occurred: {err}"


def read_file(workspace: Path, name: str) -> tuple[bool, str, str]:
    try:
        ok, path, err = resolve_file_path(workspace, name)
        if not ok or path is None:
            return False, err, ""

        if path.exists() and path.is_file():
            with open(path, "r", encoding="utf-8", errors="replace") as fs:
                content = fs.read()
            return True, f"Loaded '{path.name}' ({len(content)} chars).", content
        return False, f"Error: No such file '{name}' exists.", ""
    except Exception as err:
        return False, f"An error occurred: {err}", ""


def rename_file(workspace: Path, name: str, new_name: str) -> tuple[bool, str]:
    try:
        ok, path, err = resolve_file_path(workspace, name)
        if not ok or path is None:
            return False, err
        if not path.exists():
            return False, f"Error: No such file '{name}' exists."

        ok_new, new_path, err_new = resolve_file_path(workspace, new_name)
        if not ok_new or new_path is None:
            return False, err_new

        if not new_path.exists():
            new_path.parent.mkdir(parents=True, exist_ok=True)
            path.rename(new_path)
            return True, f"Renamed '{path.name}' to '{new_path.name}' successfully."
        return False, f"Error: Target file '{new_path.name}' already exists."
    except Exception as err:
        return False, f"An error occurred: {err}"


def append_file(workspace: Path, name: str, data: str) -> tuple[bool, str]:
    try:
        ok, path, err = resolve_file_path(workspace, name)
        if not ok or path is None:
            return False, err
        if not path.exists():
            return False, f"Error: No such file '{name}' exists."

        with open(path, "a", encoding="utf-8") as fs:
            fs.write("\n" + data)
        return True, f"Successfully appended content to '{path.name}'."
    except Exception as err:
        return False, f"An error occurred: {err}"


def overwrite_file(workspace: Path, name: str, data: str) -> tuple[bool, str]:
    try:
        ok, path, err = resolve_file_path(workspace, name)
        if not ok or path is None:
            return False, err
        if not path.exists():
            return False, f"Error: No such file '{name}' exists."

        with open(path, "w", encoding="utf-8") as fs:
            fs.write(data)
        return True, f"Successfully overwritten '{path.name}'."
    except Exception as err:
        return False, f"An error occurred: {err}"


def delete_file(workspace: Path, name: str) -> tuple[bool, str]:
    try:
        ok, path, err = resolve_file_path(workspace, name)
        if not ok or path is None:
            return False, err

        if path.exists() and path.is_file():
            path.unlink()
            return True, f"File '{path.name}' deleted successfully."
        return False, f"Error: No such file '{name}' exists."
    except Exception as err:
        return False, f"An error occurred: {err}"


def list_workspace_files(workspace: Path) -> list[dict]:
    if not workspace.exists():
        return []

    items: list[dict] = []
    for entry in workspace.iterdir():
        if entry.is_file():
            stat = entry.stat()
            items.append(
                {
                    "name": entry.name,
                    "size": stat.st_size,
                    "mtime": datetime.fromtimestamp(stat.st_mtime),
                }
            )
    items.sort(key=lambda r: r["mtime"], reverse=True)
    return items


# ---------------------------------------------------------------------------
# Session State
# ---------------------------------------------------------------------------
def init_state() -> None:
    ensure_workspace(DEFAULT_WORKSPACE)
    defaults = {
        "workspace_dir": str(DEFAULT_WORKSPACE),
        "active_mode": "Create",
        "update_op": "Rename",
        "ws_file_name_widget": "",
        "ws_new_name_widget": "",
        "pending_file_name": None,
        "pending_new_name": None,
        "ws_quick_pick": "Select existing file...",
        "show_browser": False,
        "banner": None,
        "loaded_preview": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

    if st.session_state.pending_file_name is not None:
        st.session_state.ws_file_name_widget = st.session_state.pending_file_name
        st.session_state.pending_file_name = None
    if st.session_state.pending_new_name is not None:
        st.session_state.ws_new_name_widget = st.session_state.pending_new_name
        st.session_state.pending_new_name = None


def set_mode(mode: str, update_op: str | None = None, file_name: str | None = None) -> None:
    st.session_state.active_mode = mode
    if update_op is not None:
        st.session_state.update_op = update_op
    if file_name is not None:
        st.session_state.ws_file_name_widget = file_name
        if mode == "Read":
            ok, msg, content = read_file(Path(st.session_state.workspace_dir), file_name)
            st.session_state.loaded_preview = content if ok else ""
            st.session_state.banner = (ok, msg)


def on_quick_pick() -> None:
    picked = st.session_state.get("ws_quick_pick", "Select existing file...")
    if picked != "Select existing file...":
        st.session_state.ws_file_name_widget = picked
        if st.session_state.active_mode == "Read":
            ok, msg, content = read_file(Path(st.session_state.workspace_dir), picked)
            st.session_state.loaded_preview = content if ok else ""
            st.session_state.banner = (ok, msg)
        st.session_state.ws_quick_pick = "Select existing file..."


# ---------------------------------------------------------------------------
# Obsidian Dark Glassmorphism CSS (Injected cleanly via st.html)
# ---------------------------------------------------------------------------
def inject_styles(active_mode: str) -> None:
    active_bento_sel = f".st-key-bento_{active_mode.lower()}"
    css = f"""
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

    :root {{
        --obsidian: #07080c;
        --glass-bg: rgba(19, 21, 28, 0.74);
        --glass-bg-elevated: rgba(23, 26, 35, 0.80);
        --glass-border: rgba(255, 255, 255, 0.09);
        --text-primary: #f4f5f7;
        --text-secondary: #989ca8;
        --text-muted: #6c707d;
    }}

    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary);
    }}

    #MainMenu, header[data-testid="stHeader"], footer {{
        visibility: hidden;
        height: 0;
    }}

    .stApp {{
        background-color: var(--obsidian);
        background-image:
            radial-gradient(ellipse 65% 45% at 72% 14%, rgba(164, 148, 255, 0.13) 0%, transparent 70%),
            radial-gradient(ellipse 50% 40% at 18% 72%, rgba(126, 200, 248, 0.07) 0%, transparent 72%),
            linear-gradient(180deg, #07080c 0%, #090a10 100%);
    }}

    .block-container {{
        max-width: 1180px !important;
        padding: 1.8rem 1.4rem 3.2rem 1.4rem !important;
    }}

    /* Hero Frosted Dark-Glass Card */
    .st-key-hero_card {{
        background: linear-gradient(160deg, rgba(24, 26, 35, 0.86) 0%, rgba(13, 15, 22, 0.90) 100%) !important;
        backdrop-filter: blur(24px);
        -webkit-backdrop-filter: blur(24px);
        border: 1px solid var(--glass-border) !important;
        border-radius: 28px !important;
        padding: 20px 30px 28px 30px !important;
        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.08),
            0 30px 70px rgba(0, 0, 0, 0.55) !important;
        margin-bottom: 18px !important;
    }}

    /* Top Navigation Bar inside Hero */
    .st-key-hero_navbar {{
        border-bottom: 1px solid rgba(255, 255, 255, 0.07);
        padding-bottom: 14px;
        margin-bottom: 18px;
    }}
    .st-key-hero_navbar [data-testid="stHorizontalBlock"] {{
        align-items: center !important;
    }}
    .st-key-hero_navbar div[data-testid="stButton"] button {{
        background: transparent !important;
        border: none !important;
        color: #8f94a3 !important;
        font-size: 0.84rem !important;
        font-weight: 500 !important;
        padding: 6px 10px !important;
        border-radius: 999px !important;
        box-shadow: none !important;
    }}
    .st-key-hero_navbar div[data-testid="stButton"] button:hover {{
        color: #ffffff !important;
        background: rgba(255, 255, 255, 0.06) !important;
    }}
    .st-key-hero_navbar div[data-testid="stButton"] button[kind="primary"] {{
        background: #ffffff !important;
        color: #090a0f !important;
        font-weight: 600 !important;
        padding: 7px 16px !important;
    }}
    .st-key-hero_navbar div[data-testid="stButton"] button[kind="primary"]:hover {{
        background: #e8ebf2 !important;
    }}

    .brand-wrap {{
        display: flex;
        align-items: center;
        gap: 10px;
    }}
    .brand-name {{
        font-size: 1.05rem;
        font-weight: 700;
        letter-spacing: -0.025em;
        color: #ffffff;
    }}
    .brand-tag {{
        font-size: 0.68rem;
        font-weight: 500;
        color: var(--text-muted);
        border: 1px solid rgba(255, 255, 255, 0.10);
        padding: 2px 8px;
        border-radius: 999px;
    }}

    .hero-kicker {{
        display: inline-flex;
        align-items: center;
        gap: 8px;
        font-size: 0.75rem;
        font-weight: 500;
        color: #b7bcc9;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 999px;
        padding: 4px 12px;
        margin-bottom: 16px;
    }}
    .hero-kicker-dot {{
        width: 6px;
        height: 6px;
        border-radius: 50%;
        background: #9fe8c7;
    }}
    .hero-headline {{
        font-size: 3.15rem;
        font-weight: 800;
        line-height: 1.03;
        letter-spacing: -0.04em;
        color: #ffffff;
        margin: 0 0 16px 0;
    }}
    .hero-headline span.dim {{
        background: linear-gradient(180deg, #ffffff 10%, rgba(255, 255, 255, 0.58) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}
    .hero-sub {{
        font-size: 0.94rem;
        line-height: 1.6;
        color: var(--text-secondary);
        max-width: 440px;
        margin-bottom: 24px;
    }}
    .hero-sub code {{
        background: rgba(255, 255, 255, 0.08);
        color: #e4e7f0;
        padding: 2px 6px;
        border-radius: 6px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.84rem;
    }}
    .hero-svg {{
        width: 100%;
        max-width: 390px;
        display: block;
        margin: 0 auto;
    }}

    /* 4-Column Bento Dark-Glass Cards */
    .st-key-bento_create,
    .st-key-bento_read,
    .st-key-bento_update,
    .st-key-bento_delete {{
        background: var(--glass-bg) !important;
        backdrop-filter: blur(18px);
        -webkit-backdrop-filter: blur(18px);
        border: 1px solid var(--glass-border) !important;
        border-radius: 22px !important;
        padding: 20px 20px 16px 20px !important;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.05), 0 16px 36px rgba(0, 0, 0, 0.35) !important;
    }}
    {active_bento_sel} {{
        border-color: rgba(255, 255, 255, 0.28) !important;
        background: rgba(28, 32, 44, 0.86) !important;
    }}

    .tile-3d {{
        width: 50px;
        height: 50px;
        border-radius: 15px;
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 16px;
        box-shadow:
            inset 0 1px 0 rgba(255, 255, 255, 0.42),
            inset 0 -8px 14px rgba(0, 0, 0, 0.22),
            0 10px 22px rgba(0, 0, 0, 0.35);
    }}
    .tile-lavender {{
        background: linear-gradient(145deg, rgba(214, 194, 255, 0.34), rgba(138, 114, 204, 0.18));
        border: 1px solid rgba(224, 206, 255, 0.32);
    }}
    .tile-sky {{
        background: linear-gradient(145deg, rgba(178, 224, 255, 0.34), rgba(92, 162, 214, 0.18));
        border: 1px solid rgba(192, 232, 255, 0.32);
    }}
    .tile-mint {{
        background: linear-gradient(145deg, rgba(178, 240, 212, 0.34), rgba(84, 174, 136, 0.18));
        border: 1px solid rgba(192, 245, 220, 0.32);
    }}
    .tile-peach {{
        background: linear-gradient(145deg, rgba(255, 210, 182, 0.34), rgba(204, 128, 92, 0.18));
        border: 1px solid rgba(255, 220, 198, 0.32);
    }}
    .bento-title {{
        font-size: 1.02rem;
        font-weight: 700;
        letter-spacing: -0.015em;
        color: #ffffff;
        margin-bottom: 6px;
    }}
    .bento-desc {{
        font-size: 0.80rem;
        line-height: 1.5;
        color: var(--text-secondary);
        min-height: 58px;
        margin-bottom: 10px;
    }}

    /* Interactive Glass Workspace Panel */
    .st-key-workspace_panel {{
        background: var(--glass-bg-elevated) !important;
        backdrop-filter: blur(22px);
        -webkit-backdrop-filter: blur(22px);
        border: 1px solid var(--glass-border) !important;
        border-radius: 24px !important;
        padding: 24px 26px 24px 26px !important;
        margin-top: 18px !important;
        box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 24px 56px rgba(0, 0, 0, 0.45) !important;
    }}
    .ws-header {{
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 10px;
        margin-bottom: 14px;
    }}
    .ws-title {{
        font-size: 1.12rem;
        font-weight: 700;
        color: #ffffff;
        letter-spacing: -0.02em;
    }}
    .ws-path {{
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.74rem;
        color: var(--text-muted);
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.07);
        padding: 4px 10px;
        border-radius: 999px;
    }}

    /* Inline Glass Banners */
    .glass-banner {{
        border-radius: 14px;
        padding: 11px 15px;
        font-size: 0.84rem;
        font-weight: 500;
        margin: 12px 0;
        display: flex;
        align-items: center;
        gap: 10px;
    }}
    .banner-ok {{
        background: rgba(159, 232, 199, 0.09);
        border: 1px solid rgba(159, 232, 199, 0.28);
        color: #c6f6df;
    }}
    .banner-err {{
        background: rgba(255, 168, 158, 0.09);
        border: 1px solid rgba(255, 168, 158, 0.28);
        color: #ffd0ca;
    }}

    /* Monospace Viewer Box */
    .mono-viewer {{
        background: #0a0b10;
        border: 1px solid rgba(255, 255, 255, 0.09);
        border-radius: 16px;
        padding: 16px 18px;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.84rem;
        line-height: 1.6;
        color: #e4e7ef;
        white-space: pre-wrap;
        word-break: break-word;
        max-height: 340px;
        overflow-y: auto;
        margin: 8px 0 12px 0;
    }}
    .viewer-meta {{
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.73rem;
        color: var(--text-muted);
        margin-bottom: 6px;
    }}

    /* Dark Glass Input & Button Overrides */
    label, .stTextInput label, .stTextArea label, .stSelectbox label {{
        color: #b4b8c5 !important;
        font-size: 0.80rem !important;
        font-weight: 500 !important;
    }}
    div[data-testid="stTextInput"] input {{
        background-color: #0b0c12 !important;
        color: #f4f5f7 !important;
        border: 1px solid rgba(255, 255, 255, 0.10) !important;
        border-radius: 12px !important;
        font-size: 0.88rem !important;
        padding: 0.55rem 0.85rem !important;
    }}
    div[data-testid="stTextInput"] input:focus {{
        border-color: rgba(255, 255, 255, 0.28) !important;
        box-shadow: 0 0 0 1px rgba(255, 255, 255, 0.14) !important;
    }}
    div[data-testid="stTextArea"] textarea {{
        background-color: #0a0b10 !important;
        color: #ebedf4 !important;
        border: 1px solid rgba(255, 255, 255, 0.10) !important;
        border-radius: 14px !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.84rem !important;
        line-height: 1.55 !important;
    }}
    div[data-testid="stTextArea"] textarea:focus {{
        border-color: rgba(255, 255, 255, 0.28) !important;
    }}
    div[data-testid="stSelectbox"] > div > div {{
        background-color: #0b0c12 !important;
        color: #f4f5f7 !important;
        border: 1px solid rgba(255, 255, 255, 0.10) !important;
        border-radius: 12px !important;
    }}

    div[data-testid="stButton"] button,
    div[data-testid="stDownloadButton"] button {{
        border-radius: 999px !important;
        font-size: 0.82rem !important;
        font-weight: 600 !important;
        padding: 0.48rem 1.1rem !important;
        border: 1px solid rgba(255, 255, 255, 0.12) !important;
        background: rgba(255, 255, 255, 0.05) !important;
        color: #e2e5ee !important;
        transition: all 0.16s ease !important;
    }}
    div[data-testid="stButton"] button:hover,
    div[data-testid="stDownloadButton"] button:hover {{
        background: rgba(255, 255, 255, 0.10) !important;
        border-color: rgba(255, 255, 255, 0.24) !important;
        color: #ffffff !important;
    }}
    div[data-testid="stButton"] button[kind="primary"] {{
        background: #ffffff !important;
        color: #090a0f !important;
        border: 1px solid #ffffff !important;
    }}
    div[data-testid="stButton"] button[kind="primary"]:hover {{
        background: #e8ebf2 !important;
        border-color: #e8ebf2 !important;
    }}
    """
    st.html(f"<style>\n{css.strip()}\n</style>")


# ---------------------------------------------------------------------------
# UI Sections
# ---------------------------------------------------------------------------
def render_hero_card(workspace: Path) -> None:
    """Top rounded dark-glass hero card with integrated navbar and 3D sculpture."""
    with st.container(key="hero_card"):
        with st.container(key="hero_navbar"):
            nav_cols = st.columns([2.2, 0.75, 0.75, 0.75, 0.75, 1.4])

            with nav_cols[0]:
                render_raw_html(
                    f"""
                    <div class="brand-wrap">
                        {BRAND_LOGO_SVG}
                        <span class="brand-name">StackFS</span>
                        <span class="brand-tag">pathlib</span>
                    </div>
                    """
                )

            for idx, mode_name in enumerate(["Create", "Read", "Update", "Delete"], start=1):
                with nav_cols[idx]:
                    is_curr = st.session_state.active_mode == mode_name
                    lbl = f"• {mode_name}" if is_curr else mode_name
                    if st.button(lbl, key=f"top_nav_{mode_name}", type="secondary", width="stretch"):
                        set_mode(mode_name)
                        st.rerun()

            with nav_cols[5]:
                if st.button("New File", key="top_new_file_btn", type="primary", width="stretch"):
                    st.session_state.ws_file_name_widget = ""
                    st.session_state.ws_new_name_widget = ""
                    st.session_state.banner = None
                    set_mode("Create")
                    st.rerun()

        hero_left, hero_right = st.columns([1.22, 1.0], gap="large")

        with hero_left:
            render_raw_html(
                f"""
                <div class="hero-kicker">
                    <span class="hero-kicker-dot"></span>
                    <span>Local Workspace · {html.escape(workspace.name)}/</span>
                </div>
                <h1 class="hero-headline">
                    <span class="dim">Create.</span><br>
                    <span class="dim">Read.</span><br>
                    <span>Update.</span>
                </h1>
                <p class="hero-sub">
                    A quiet, developer-focused interface over Python's native <code>pathlib</code> engine —
                    create files with collision checks, inspect text safely, rename or modify in place, and unlink cleanly.
                </p>
                """
            )

            cta1, cta2, _ = st.columns([1.15, 1.25, 1.2])
            with cta1:
                if st.button("Create File", key="hero_create_cta", type="primary", width="stretch"):
                    set_mode("Create")
                    st.rerun()
            with cta2:
                browse_lbl = "Hide Files" if st.session_state.show_browser else "Browse Files"
                if st.button(browse_lbl, key="hero_browse_cta", icon=":material/folder_open:", width="stretch"):
                    st.session_state.show_browser = not st.session_state.show_browser
                    st.rerun()

        with hero_right:
            render_raw_html(HERO_SCULPTURE_SVG)


def render_bento_grid() -> None:
    """4-column dark-glass bento grid representing the four core operations."""
    cards = [
        (
            "Create",
            "Create File",
            "tile-lavender",
            "Enter file name and initial content with duplicate-name validation.",
        ),
        (
            "Read",
            "Read File",
            "tile-sky",
            "Load any existing file by name and inspect its text content.",
        ),
        (
            "Update",
            "Update File",
            "tile-mint",
            "Rename a file, append new lines, or overwrite existing content.",
        ),
        (
            "Delete",
            "Delete File",
            "tile-peach",
            "Remove an existing file by name with instant status feedback.",
        ),
    ]

    cols = st.columns(4, gap="medium")
    for idx, (mode_key, title, tile_cls, desc) in enumerate(cards):
        is_active = st.session_state.active_mode == mode_key
        with cols[idx]:
            with st.container(key=f"bento_{mode_key.lower()}"):
                render_raw_html(
                    f"""
                    <div class="tile-3d {tile_cls}">{BENTO_ICONS[mode_key]}</div>
                    <div class="bento-title">{title}</div>
                    <div class="bento-desc">{desc}</div>
                    """
                )
                btn_lbl = "Active" if is_active else f"Open {mode_key}"
                if st.button(
                    btn_lbl,
                    key=f"bento_btn_{mode_key}",
                    type="primary" if is_active else "secondary",
                    width="stretch",
                ):
                    set_mode(mode_key)
                    st.rerun()


def render_inline_banner() -> None:
    banner = st.session_state.banner
    if not banner:
        return
    ok, msg = banner
    cls = "banner-ok" if ok else "banner-err"
    prefix = "OK" if ok else "Error"
    render_raw_html(
        f'<div class="glass-banner {cls}"><strong>{prefix}</strong><span>{html.escape(msg)}</span></div>'
    )


def render_workspace_panel(workspace: Path, files: list[dict]) -> None:
    """Clean interactive dark-glass workspace below the bento grid."""
    with st.container(key="workspace_panel"):
        render_raw_html(
            f"""
            <div class="ws-header">
                <div class="ws-title">Interactive Workspace</div>
                <div class="ws-path">{html.escape(str(workspace))}</div>
            </div>
            """
        )

        # Optional quick file browser strip toggled via Hero "Browse Files"
        if st.session_state.show_browser:
            if files:
                st.caption(f"Workspace files ({len(files)}) — click any file to load it into the workspace:")
                chip_cols = st.columns(4)
                for idx, f in enumerate(files[:8]):
                    with chip_cols[idx % 4]:
                        if st.button(
                            f"{f['name']} · {f['size']}B",
                            key=f"browse_chip_{idx}_{f['name']}",
                            width="stretch",
                        ):
                            set_mode("Read", file_name=f["name"])
                            st.rerun()
            else:
                st.caption("No files in this workspace directory yet. Use Create below to add your first file.")

        # Mode Selector Row
        mode_cols = st.columns(4, gap="small")
        for idx, m in enumerate(["Create", "Read", "Update", "Delete"]):
            with mode_cols[idx]:
                if st.button(
                    m,
                    key=f"ws_mode_{m}",
                    type="primary" if st.session_state.active_mode == m else "secondary",
                    width="stretch",
                ):
                    set_mode(m)
                    st.rerun()

        st.write("")

        # File Name Input Bar + Existing File Quick Picker
        fn_col, pick_col = st.columns([1.6, 1.0], gap="medium")
        with fn_col:
            st.text_input(
                "File Name",
                placeholder="e.g. notes.txt or src/config.json",
                key="ws_file_name_widget",
            )

        with pick_col:
            existing_names = ["Select existing file..."] + [f["name"] for f in files]
            st.selectbox(
                "Quick Fill",
                options=existing_names,
                key="ws_quick_pick",
                on_change=on_quick_pick,
            )

        mode = st.session_state.active_mode
        active_file = st.session_state.ws_file_name_widget

        # ------------------------------------------------------------------
        # Mode 1: Create File
        # ------------------------------------------------------------------
        if mode == "Create":
            content_val = st.text_area(
                "Initial File Content",
                placeholder="Write text or code to store inside the new file...",
                height=175,
                key="create_editor",
            )
            if st.button("Create File", key="exec_create", type="primary"):
                ok, msg = create_file(workspace, active_file, content_val)
                st.session_state.banner = (ok, msg)
                if ok:
                    st.session_state.loaded_preview = content_val
                st.rerun()

        # ------------------------------------------------------------------
        # Mode 2: Read File
        # ------------------------------------------------------------------
        elif mode == "Read":
            target = active_file.strip()
            live_ok = False
            live_content = ""
            if target:
                live_ok, _, live_content = read_file(workspace, target)

            c_read, c_dl, _ = st.columns([1.0, 1.0, 2.5])
            with c_read:
                if st.button("Read File", key="exec_read", type="primary", width="stretch"):
                    ok, msg, content = read_file(workspace, active_file)
                    st.session_state.banner = (ok, msg)
                    st.session_state.loaded_preview = content if ok else ""
                    st.rerun()

            if live_ok:
                with c_dl:
                    st.download_button(
                        "Download",
                        data=live_content,
                        file_name=Path(target).name,
                        mime="text/plain",
                        width="stretch",
                    )
                lines_count = len(live_content.splitlines()) if live_content else 0
                render_raw_html(
                    f'<div class="viewer-meta">{html.escape(Path(target).name)} · {len(live_content.encode("utf-8"))} bytes · {lines_count} lines</div>'
                )
                rendered = html.escape(live_content) if live_content else "<i>(Empty file)</i>"
                render_raw_html(f'<div class="mono-viewer">{rendered}</div>')

        # ------------------------------------------------------------------
        # Mode 3: Update File (Rename / Append / Overwrite)
        # ------------------------------------------------------------------
        elif mode == "Update":
            sub_cols = st.columns(3, gap="small")
            for idx, op_name in enumerate(["Rename", "Append", "Overwrite"]):
                with sub_cols[idx]:
                    if st.button(
                        op_name,
                        key=f"upd_sub_{op_name}",
                        type="primary" if st.session_state.update_op == op_name else "secondary",
                        width="stretch",
                    ):
                        st.session_state.update_op = op_name
                        st.rerun()

            op = st.session_state.update_op
            st.write("")

            if op == "Rename":
                new_name = st.text_input(
                    "New File Name",
                    placeholder="e.g. renamed_notes.txt",
                    key="ws_new_name_widget",
                )
                if st.button("Rename File", key="exec_rename", type="primary"):
                    ok, msg = rename_file(workspace, active_file, new_name)
                    st.session_state.banner = (ok, msg)
                    if ok:
                        st.session_state.pending_file_name = Path(new_name.strip()).name
                        st.session_state.pending_new_name = ""
                    st.rerun()

            elif op == "Append":
                append_data = st.text_area(
                    "Content to Append (added on a new line)",
                    placeholder="Enter lines to append to the end of the file...",
                    height=155,
                    key="append_editor",
                )
                if st.button("Append Content", key="exec_append", type="primary"):
                    ok, msg = append_file(workspace, active_file, append_data)
                    st.session_state.banner = (ok, msg)
                    st.rerun()

            elif op == "Overwrite":
                target = active_file.strip()
                existing_ok, _, existing_text = read_file(workspace, target) if target else (False, "", "")
                overwrite_data = st.text_area(
                    "New Full File Content",
                    value=existing_text if existing_ok else "",
                    placeholder="Write replacement content for this file...",
                    height=185,
                    key=f"overwrite_editor_{target}",
                )
                if st.button("Overwrite File", key="exec_overwrite", type="primary"):
                    ok, msg = overwrite_file(workspace, active_file, overwrite_data)
                    st.session_state.banner = (ok, msg)
                    st.rerun()

        # ------------------------------------------------------------------
        # Mode 4: Delete File
        # ------------------------------------------------------------------
        elif mode == "Delete":
            target = active_file.strip()
            if target:
                ok, _, content = read_file(workspace, target)
                if ok:
                    preview = html.escape(content[:280] + ("..." if len(content) > 280 else "")) if content else "<i>(Empty file)</i>"
                    render_raw_html(f'<div class="mono-viewer">{preview}</div>')

            if st.button("Delete File", key="exec_delete", type="primary"):
                ok, msg = delete_file(workspace, active_file)
                st.session_state.banner = (ok, msg)
                if ok:
                    st.session_state.pending_file_name = ""
                    st.session_state.loaded_preview = ""
                st.rerun()

        render_inline_banner()

        # Subtle Workspace Directory Selector
        with st.expander("Workspace Directory", expanded=False):
            new_ws = st.text_input("Directory Path", value=st.session_state.workspace_dir, key="ws_dir_field")
            if st.button("Apply Directory", key="apply_ws_dir"):
                candidate = Path(new_ws.strip()).expanduser()
                try:
                    ensure_workspace(candidate)
                    st.session_state.workspace_dir = str(candidate.resolve())
                    st.session_state.pending_file_name = ""
                    st.session_state.banner = (True, f"Workspace switched to '{candidate.resolve()}'.")
                    st.rerun()
                except Exception as err:
                    st.session_state.banner = (False, f"Invalid directory path: {err}")
                    st.rerun()


# ---------------------------------------------------------------------------
# Main Entry
# ---------------------------------------------------------------------------
def main() -> None:
    init_state()
    inject_styles(st.session_state.active_mode)

    workspace = ensure_workspace(Path(st.session_state.workspace_dir))
    files = list_workspace_files(workspace)

    render_hero_card(workspace)
    render_bento_grid()
    render_workspace_panel(workspace, files)


if __name__ == "__main__":
    main()