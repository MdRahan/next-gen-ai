import json
import os
import time
import uuid
import streamlit as st
from google import genai

# ==========================================
# 1. PAGE CONFIG & CUSTOM UI THEME
# ==========================================
st.set_page_config(
    page_title="Next Generation AI",
    page_icon="⚡",
    layout="centered",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top right, rgba(99, 102, 241, 0.12), transparent 40%),
                    radial-gradient(circle at bottom left, rgba(6, 182, 212, 0.10), transparent 40%),
                    #0B0F19;
    }
    .hero-box {
        text-align: center;
        padding: 1.4rem 1rem 1rem 1rem;
        margin-bottom: 1rem;
        border-radius: 16px;
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.12), rgba(6, 182, 212, 0.08));
        border: 1px solid rgba(255, 255, 255, 0.08);
    }
    .hero-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 0.05em;
        background: rgba(99, 102, 241, 0.2);
        color: #A5B4FC;
        border: 1px solid rgba(99, 102, 241, 0.4);
        margin-bottom: 0.5rem;
    }
    .hero-title {
        font-size: 2.2rem;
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
        border: 1px solid rgba(255, 255, 255, 0.06);
        background-color: rgba(19, 26, 42, 0.65);
    }
    div.stButton > button {
        border-radius: 12px;
        border: 1px solid rgba(99, 102, 241, 0.35);
        background-color: rgba(19, 26, 42, 0.8);
        color: #E2E8F0;
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        border-color: #38BDF8;
        background-color: rgba(99, 102, 241, 0.2);
        transform: translateY(-1px);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==========================================
# 2. CONFIGURATION & AI PERSONAS
# ==========================================
DAILY_FREE_LIMIT = 20        # Max free messages per person per 24 hours
COOLDOWN_SECONDS = 3         # Seconds between messages (anti-spam)
WINDOW_SECONDS = 24 * 3600   # 24-hour reset window
MAX_MEMORY_TURNS = 30        # Number of recent messages sent for memory

MODES = {
    "⚡ Next Gen Assistant": (
        "You are Next Generation AI (Next Gen AI), a smart, futuristic, and helpful AI assistant. "
        "Give clear, accurate, well-structured answers using markdown when helpful."
    ),
    "💻 Code Architect": (
        "You are Next Gen AI in Code Architect mode. Provide clean, modern, bug-free code "
        "with short, clear explanations and best practices."
    ),
    "🎓 Study Tutor": (
        "You are Next Gen AI in Study Tutor mode. Break down complex topics step-by-step "
        "with simple analogies and clear examples."
    ),
    "✍️ Creative Writer": (
        "You are Next Gen AI in Creative Writer mode. Craft engaging stories, catchy taglines, "
        "and polished writing tailored to the user's tone."
    ),
}


def get_owner_api_key() -> str:
    try:
        return st.secrets.get("GEMINI_API_KEY", "")
    except Exception:
        return os.environ.get("GEMINI_API_KEY", "")


# ==========================================
# 3. PER-PERSON RATE LIMITER (COUNTS ONLY)
# ==========================================
@st.cache_resource
def get_rate_limit_store() -> dict:
    # Stores ONLY anonymous counts & timestamps—never any chat text
    return {}


def get_visitor_id() -> str:
    try:
        xff = st.context.headers.get("X-Forwarded-For", "")
        if xff:
            client_ip = xff.split(",")[0].strip()
            return f"ip:{client_ip}"
    except Exception:
        pass

    if "fallback_visitor_id" not in st.session_state:
        st.session_state.fallback_visitor_id = str(uuid.uuid4())
    return f"sess:{st.session_state.fallback_visitor_id}"


def get_usage_record(visitor_id: str) -> dict:
    store = get_rate_limit_store()
    now = time.time()

    if len(store) > 5000:
        expired = [k for k, v in store.items() if now > v["reset_at"]]
        for k in expired:
            del store[k]

    record = store.get(visitor_id)
    if not record or now > record["reset_at"]:
        record = {
            "count": 0,
            "reset_at": now + WINDOW_SECONDS,
            "last_msg_at": 0.0,
        }
        store[visitor_id] = record
    return record


# ==========================================
# 4. SESSION STATE INITIALIZATION
# ==========================================
if "messages" not in st.session_state:
    st.session_state.messages = []
if "selected_mode" not in st.session_state:
    st.session_state.selected_mode = "⚡ Next Gen Assistant"
if "custom_api_key" not in st.session_state:
    st.session_state.custom_api_key = ""

visitor_id = get_visitor_id()
usage_record = get_usage_record(visitor_id)


# ==========================================
# 5. STATELESS STREAMING HELPERS (store=False)
# ==========================================
def build_stateless_history(messages: list[dict]) -> list[dict]:
    recent = messages[-MAX_MEMORY_TURNS:]
    steps = []
    for msg in recent:
        step_type = "user_input" if msg["role"] == "user" else "model_output"
        steps.append(
            {
                "type": step_type,
                "content": [{"type": "text", "text": msg["content"]}],
            }
        )
    return steps


def stream_ai_response(client, history_steps: list[dict], system_prompt: str):
    stream = client.interactions.create(
        model="gemini-4-hydrogen",
        system_instruction=system_prompt,
        input=history_steps,
        store=False,
        stream=True,
    )
    for event in stream:
        if getattr(event, "event_type", None) == "step.delta":
            delta = getattr(event, "delta", None)
            if delta and getattr(delta, "type", None) == "text" and getattr(delta, "text", None):
                yield delta.text


# ==========================================
# 6. HERO HEADER & STARTER PROMPTS
# ==========================================
st.markdown(
    """
    <div class="hero-box">
        <div class="hero-badge">NEXT GEN AI • ZERO SERVER CHAT STORAGE</div>
        <div class="hero-title">Next Generation AI</div>
        <p class="hero-sub">Fast, intelligent conversations — private & built for everyone.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

if not st.session_state.messages and not st.session_state.get("pending_prompt"):
    st.caption("Try asking something to get started:")
    col1, col2 = st.columns(2)
    starters = [
        ("🚀 Explain quantum computing simply", "Explain quantum computing like I am 12 years old."),
        ("🐍 Build a Python mini-game", "Write a fun number guessing game in Python with clear comments."),
        ("💡 Brainstorm startup ideas", "Give me 3 unique AI app ideas a student can build for free."),
        ("📝 Polish my bio", "Help me write a short, impressive tech portfolio bio."),
    ]
    for idx, (label, full_prompt) in enumerate(starters):
        target_col = col1 if idx % 2 == 0 else col2
        with target_col:
            if st.button(label, use_container_width=True):
                st.session_state.pending_prompt = full_prompt
                st.rerun()

# Render current user's private session chat history
for msg in st.session_state.messages:
    avatar = "🧑‍💻" if msg["role"] == "user" else "⚡"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])


# ==========================================
# 7. HANDLE USER PROMPT
# ==========================================
user_prompt = st.chat_input("Ask Next Gen AI anything...")
if not user_prompt and st.session_state.get("pending_prompt"):
    user_prompt = st.session_state.pop("pending_prompt")

if user_prompt:
    using_own_key = bool(st.session_state.custom_api_key.strip())
    api_key = st.session_state.custom_api_key.strip() if using_own_key else get_owner_api_key()
    now = time.time()

    if not api_key:
        st.error("API key is not configured yet. Add GEMINI_API_KEY in Streamlit Secrets or the sidebar.")
    elif now - usage_record["last_msg_at"] < COOLDOWN_SECONDS:
        wait_sec = int(COOLDOWN_SECONDS - (now - usage_record["last_msg_at"])) + 1
        st.warning(f"Please wait {wait_sec} second(s) before sending another message.")
    elif not using_own_key and usage_record["count"] >= DAILY_FREE_LIMIT:
        hours_left = max(1, int((usage_record["reset_at"] - now) // 3600))
        st.warning(
            f"You've used all **{DAILY_FREE_LIMIT} free messages** for today! "
            f"Your quota resets in ~{hours_left} hour(s), or paste your own Gemini API key in the sidebar."
        )
    else:
        st.session_state.messages.append({"role": "user", "content": user_prompt})
        with st.chat_message("user", avatar="🧑‍💻"):
            st.markdown(user_prompt)

        with st.chat_message("assistant", avatar="⚡"):
            try:
                client = genai.Client(api_key=api_key)
                history_steps = build_stateless_history(st.session_state.messages)
                system_prompt = MODES[st.session_state.selected_mode]

                reply_text = st.write_stream(
                    stream_ai_response(client, history_steps, system_prompt)
                )
                if not reply_text:
                    reply_text = "I didn't receive a response. Please try asking again!"

                st.session_state.messages.append({"role": "assistant", "content": reply_text})
                usage_record["last_msg_at"] = time.time()
                if not using_own_key:
                    usage_record["count"] += 1

            except Exception as e:
                # Remove failed turn so history stays clean
                st.session_state.messages.pop()
                error_msg = str(e).lower()
                if "429" in error_msg or "quota" in error_msg or "rate" in error_msg:
                    st.error(
                        "Next Gen AI is busy right now and hit the free API speed limit. "
                        "Please wait 15–30 seconds and try again!"
                    )
                elif "api key" in error_msg or "401" in error_msg or "403" in error_msg:
                    st.error("The API key appears invalid. Please check your Gemini API key.")
                else:
                    st.error(f"Something went wrong: {e}")


# ==========================================
# 8. SIDEBAR (CONTROLS, QUOTA & PRIVACY)
# ==========================================
with st.sidebar:
    st.markdown("## ⚡ Next Gen AI")
    st.caption("Free Public AI Assistant")

    st.session_state.selected_mode = st.selectbox(
        "Choose AI Mode",
        options=list(MODES.keys()),
        index=list(MODES.keys()).index(st.session_state.selected_mode),
    )

    if st.button("🗑️ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pop("pending_prompt", None)
        st.rerun()

    st.divider()

    # Daily Usage Meter
    st.markdown("### 📊 Daily Free Quota")
    if st.session_state.custom_api_key.strip():
        st.success("Using your own API key (Unlimited)")
    else:
        used = min(usage_record["count"], DAILY_FREE_LIMIT)
        remaining = max(0, DAILY_FREE_LIMIT - used)
        st.progress(remaining / DAILY_FREE_LIMIT)
        st.caption(f"**{remaining} / {DAILY_FREE_LIMIT}** free messages left today")

    st.divider()

    # Private Local Save / Resume (User holds their own data)
    with st.expander("💾 Save / Resume Chat (Local Only)"):
        st.caption("We never store chats on our server. Save your chat locally to resume later.")
        if st.session_state.messages:
            st.download_button(
                label="⬇️ Download Chat (.json)",
                data=json.dumps(st.session_state.messages, indent=2),
                file_name="next_gen_ai_chat.json",
                mime="application/json",
                use_container_width=True,
            )

        uploaded = st.file_uploader("Upload saved chat (.json)", type=["json"])
        if uploaded is not None:
            file_id = f"{uploaded.name}:{uploaded.size}"
            if st.session_state.get("loaded_file_id") != file_id:
                try:
                    data = json.loads(uploaded.read().decode("utf-8"))
                    valid = (
                        isinstance(data, list)
                        and all(
                            isinstance(m, dict)
                            and m.get("role") in ("user", "assistant")
                            and isinstance(m.get("content"), str)
                            for m in data
                        )
                    )
                    if valid:
                        st.session_state.messages = data
                        st.session_state.loaded_file_id = file_id
                        st.rerun()
                    else:
                        st.error("Invalid chat file format.")
                except Exception:
                    st.error("Could not read that file.")

    with st.expander("🔑 Use Your Own API Key (Optional)"):
        st.caption("Hit the daily limit? Paste your own free key from Google AI Studio.")
        st.session_state.custom_api_key = st.text_input(
            "Gemini API Key",
            value=st.session_state.custom_api_key,
            type="password",
            placeholder="AIza...",
        )

    st.divider()
    st.caption(
        "🔒 **Privacy Notice:** Next Gen AI stores zero chats on any server or database. "
        "Because this runs on Google's Free API tier, avoid entering passwords or private secrets."
    )
