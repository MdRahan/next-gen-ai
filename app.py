import datetime
import json
import os
import re
import time
import uuid
import streamlit as st
import streamlit.components.v1 as components
from google import genai
from google.genai import types

try:
    from openai import OpenAI
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False

try:
    from groq import Groq
    HAS_GROQ = True
except ImportError:
    HAS_GROQ = False

try:
    from streamlit_local_storage import LocalStorage
    HAS_LOCAL_STORAGE = True
except ImportError:
    HAS_LOCAL_STORAGE = False

# ==========================================
# 1. PAGE CONFIG & CUSTOM UI THEME
# ==========================================
st.set_page_config(
    page_title="Next Generation AI • by Rahan",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top right, rgba(99, 102, 241, 0.14), transparent 40%),
                    radial-gradient(circle at bottom left, rgba(6, 182, 212, 0.11), transparent 40%),
                    #0B0F19;
    }
    .hero-box {
        text-align: center;
        padding: 1.4rem 1rem 1rem 1rem;
        margin-bottom: 1rem;
        border-radius: 16px;
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.14), rgba(6, 182, 212, 0.08));
        border: 1px solid rgba(255, 255, 255, 0.09);
    }
    .hero-badge {
        display: inline-block;
        padding: 0.25rem 0.85rem;
        border-radius: 999px;
        font-size: 0.74rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        background: rgba(99, 102, 241, 0.22);
        color: #A5B4FC;
        border: 1px solid rgba(99, 102, 241, 0.45);
        margin-bottom: 0.5rem;
    }
    .hero-title {
        font-size: 2.25rem;
        font-weight: 800;
        margin: 0.2rem 0;
        background: linear-gradient(90deg, #FFFFFF, #A5B4FC, #38BDF8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .hero-sub {
        color: #94A3B8;
        font-size: 0.95rem;
        margin: 0;
    }
    [data-testid="stChatMessage"] {
        border-radius: 14px;
        padding: 0.85rem 1rem;
        border: 1px solid rgba(255, 255, 255, 0.07);
        background-color: rgba(19, 26, 42, 0.68);
    }
    div.stButton > button {
        border-radius: 10px;
        border: 1px solid rgba(99, 102, 241, 0.35);
        background-color: rgba(19, 26, 42, 0.85);
        color: #E2E8F0;
        font-size: 13px;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        border-color: #38BDF8;
        background-color: rgba(99, 102, 241, 0.22);
        transform: translateY(-1px);
    }
    [data-testid="stChatMessage"] div.stButton > button {
        padding: 0 0.45rem;
        min-height: 30px;
        height: 30px;
        min-width: 32px;
        border-radius: 8px;
        font-size: 14px;
        line-height: 1;
        background-color: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.12);
    }
    [data-testid="stChatMessage"] div.stButton > button:hover {
        background-color: rgba(99, 102, 241, 0.22);
        border-color: #38BDF8;
        transform: none;
    }
    .model-tag {
        color: #64748B;
        font-size: 0.75rem;
        margin-right: 0.35rem;
        user-select: none;
    }
    [data-testid="stElementContainer"]:has(iframe[title*="local_storage"]),
    .element-container:has(iframe[title*="local_storage"]) {
        height: 0px !important;
        min-height: 0px !important;
        overflow: hidden !important;
        margin: 0 !important;
        padding: 0 !important;
        opacity: 0 !important;
        pointer-events: none !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 2. CONFIGURATION, SECURITY & MODELS
# ==========================================
FAST_MODEL = "gemini-3.5-flash-lite"

OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"
# Flagship Ultra (GLM), Flagship Pro (Neo 3 & Particle-1), and Auto Router
OR_ULTRA_LATEST = "~z-ai/glm-latest:free"
OR_ULTRA_GLM53 = "z-ai/glm-5.3:free"
OR_PRO_NEO3 = "nvidia/nemotron-3-ultra-550b-a55b:free"
OR_PRO_PARTICLE = "particle-ai/particle-1:free"
OR_FREE_ROUTER = "openrouter/free"

# Flagship (Groq active production + backup models)
GROQ_FLAGSHIP_PRIMARY = "openai/gpt-oss-120b"
GROQ_FLAGSHIP_QWEN = "qwen/qwen3.8-27b"
GROQ_FLAGSHIP_BACKUP = "openai/gpt-oss-20b"

FLASH_OPTION = "⚡ Flash (Fast everyday tasks, live search & vision)"
DEEP_OPTION = "🧠 Flagship Ultra / Pro (Deep reasoning, complex logic & coding)"
MODEL_OPTIONS = [FLASH_OPTION, DEEP_OPTION]
THINKING_OPTIONS = ["Low", "Medium", "High"]
LOCAL_STORAGE_KEY = "next_gen_ai_chat_v1"

MAX_AUTO_PARTS = 4
OR_TOTAL_DEADLINE_SEC = 200.0
# Dead-queue guard triggers ONLY when 0 chunks arrive at all
DEAD_QUEUE_BY_LEVEL = {"Low": 18.0, "Medium": 25.0, "High": 35.0}
# Active-thinking ceiling applies while rea
