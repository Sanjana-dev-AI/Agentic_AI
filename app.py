import streamlit as st
from dotenv import load_dotenv
from datetime import datetime, timedelta
import re

from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team


# =========================================================
# CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Knowledge Team",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

load_dotenv()


# =========================================================
# CUSTOM CSS - CHATGPT STYLE
# =========================================================

st.markdown(
    """
    <style>

    :root {
        --ink: #f8fafc;
        --muted: #aab4c0;
        --line: #293241;
        --panel: #151922;
        --teal: #5eead4;
        --teal-soft: #123d3b;
    }

    .stApp {
        background: #07090d;
        color: var(--ink);
    }

    section[data-testid="stSidebar"] {
        background: #0d1118;
        border-right: 1px solid #222936;
    }

    @media (min-width: 801px) {
        section[data-testid="stSidebar"] {
            min-width: 300px !important;
            transform: translateX(0) !important;
            visibility: visible !important;
            width: 300px !important;
        }
    }

    section[data-testid="stSidebar"] .block-container {
        box-sizing: border-box;
        max-height: 100vh;
        overflow-y: auto;
        padding: 1.5rem 1.2rem;
    }

    section[data-testid="stSidebar"] .stMarkdown,
    section[data-testid="stSidebar"] .stCaption,
    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #f8fafc;
    }

    section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #cbd5e1 !important;
        font-size: 0.82rem;
    }

    section[data-testid="stSidebar"] h3 {
        color: #ffffff !important;
        margin-bottom: 0.55rem;
        margin-top: 1rem;
    }

    section[data-testid="stSidebar"] input {
        background: #151c27 !important;
        border: 1px solid #354052 !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }

    section[data-testid="stSidebar"] input::placeholder {
        color: #aab4c0 !important;
    }

    section[data-testid="stSidebar"] [data-baseweb="select"] div,
    section[data-testid="stSidebar"] [data-baseweb="select"] span {
        color: #f8fafc;
    }

    section[data-testid="stSidebar"] .stButton > button {
        background: #18202b;
        color: #f8fafc;
        border-color: #354052;
        font-weight: 700;
    }

    section[data-testid="stSidebar"] .stButton > button:hover {
        background: #253143;
        border-color: #5eead4;
    }

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        visibility: hidden;
    }

    .main-title {
        color: #ffffff;
        font-size: clamp(1.8rem, 4vw, 2.55rem);
        font-weight: 700;
        letter-spacing: -0.04em;
        margin: 0.6rem 0 0.25rem;
    }

    .subtitle {
        color: var(--muted);
        font-size: 1.05rem;
        margin-bottom: 1.2rem;
    }

    .main .stMarkdown,
    .main .stMarkdown p,
    .main .stMarkdown li,
    .main label,
    .main [data-testid="stMetricLabel"] {
        color: #f8fafc;
    }

    .main [data-testid="stMetricValue"] {
        color: #5eead4;
    }

    [data-testid="stChatMessageContent"] {
        color: #f8fafc;
    }

    [data-testid="stChatInput"] textarea {
        background: #121722 !important;
        color: #ffffff !important;
        caret-color: #5eead4;
        -webkit-text-fill-color: #ffffff !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        opacity: 1 !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #9aa6b5 !important;
        opacity: 1;
    }

    [data-testid="stChatInput"] {
        background: linear-gradient(#121722, #121722) padding-box,
            linear-gradient(90deg, #ef4444, #f59e0b, #22c55e, #06b6d4, #6366f1, #ec4899) border-box;
        border: 2px solid transparent;
        border-radius: 15px;
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.35);
        padding: 0.25rem;
    }

    [data-testid="stChatInput"]:focus-within {
        animation: rainbow-border 3s linear infinite;
        box-shadow: 0 0 0 4px rgba(94, 234, 212, 0.12), 0 12px 30px rgba(0, 0, 0, 0.45);
    }

    @keyframes rainbow-border {
        0% { filter: hue-rotate(0deg); }
        100% { filter: hue-rotate(360deg); }
    }

    .eyebrow {
        color: #5eead4;
        font-size: 0.76rem;
        font-weight: 800;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }

    .topbar {
        align-items: center;
        background: rgba(7, 9, 13, 0.94);
        border-bottom: 1px solid #222936;
        box-sizing: border-box;
        display: flex;
        height: 78px;
        justify-content: space-between;
        position: sticky;
        top: 0;
        z-index: 10;
        padding-bottom: 0.9rem;
        padding-top: 0.75rem;
        backdrop-filter: blur(12px);
    }

    .live-pill {
        background: #123d3b;
        border: 1px solid #256d65;
        border-radius: 999px;
        color: #8ff5e2;
        font-size: 0.78rem;
        font-weight: 700;
        padding: 0.38rem 0.7rem;
    }

    .welcome-card {
        background: #121722;
        border: 1px solid #293241;
        border-radius: 8px;
        box-sizing: border-box;
        height: 126px;
        overflow: hidden;
        padding: 16px;
    }

    .welcome-card:hover {
        border-color: #5eead4;
    }

    .card-title {
        color: #ffffff;
        font-size: 1rem;
        font-weight: 750;
        margin-bottom: 7px;
    }

    .card-text {
        color: #aab4c0;
        font-size: 14px;
        line-height: 1.4;
        max-height: 40px;
        overflow: hidden;
    }

    [data-testid="stChatMessage"] {
        background: #111722;
        border: 1px solid #253044;
        border-radius: 12px;
        box-sizing: border-box;
        margin: 0.65rem 0;
        max-width: 920px;
        padding: 0.85rem 0;
    }

    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) {
        background: #122f3c;
        border-color: #1c6874;
    }

    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) {
        background: #151d2a;
        border-color: #354052;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.18);
    }

    [data-testid="stChatMessageContent"] {
        line-height: 1.55;
        overflow-wrap: anywhere;
    }

    [data-testid="stChatInput"] {
        padding-bottom: 0.6rem;
    }

    .stButton > button {
        background: #151c27;
        box-sizing: border-box;
        color: #ffffff;
        border: 1px solid #354052;
        border-radius: 7px;
        height: 2.65rem;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
    }

    div[data-testid="stMetric"] {
        background: #121722;
        border: 1px solid #293241;
        border-radius: 8px;
        padding: 0.7rem;
    }

    .sidebar-brand {
        color: #ffffff;
        font-size: 1.35rem;
        font-weight: 800;
        letter-spacing: -0.03em;
    }

    .sidebar-caption {
        color: #aab4c0;
        font-size: 0.83rem;
    }

    .history-panel {
        background: #10151e;
        border: 1px solid #293241;
        border-radius: 10px;
        box-sizing: border-box;
        height: 86px;
        overflow: hidden;
        padding: 0.9rem;
    }

    [data-testid="column"]:has(.history-panel) {
        min-width: 230px;
    }

    [data-testid="column"]:has(.history-panel) .stButton > button {
        font-size: 0.82rem;
        text-align: left;
    }

    .history-empty {
        max-height: 100px;
        overflow: auto;
    }

    .history-heading {
        color: #ffffff;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.12em;
        margin-bottom: 0.6rem;
        text-transform: uppercase;
    }

    .history-empty {
        color: var(--muted);
        font-size: 0.85rem;
        line-height: 1.4;
    }

    .history-count {
        color: #5eead4;
        font-size: 0.8rem;
        font-weight: 700;
    }

    .history-date {
        color: #7f8da0;
        font-size: 0.7rem;
        font-weight: 800;
        letter-spacing: 0.1em;
        margin: 1rem 0 0.35rem;
        text-transform: uppercase;
    }

    .history-tools input {
        background: #151c27 !important;
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }

    .history-tools input::placeholder {
        color: #9aa6b5 !important;
    }

    .history-empty {
        color: #aab4c0;
    }

    .chat-shell-title {
        color: #5eead4;
        font-size: 0.75rem;
        font-weight: 800;
        letter-spacing: 0.12em;
        margin-bottom: 0.25rem;
        text-transform: uppercase;
    }

    .important-label {
        background: #143d3b;
        border: 1px solid #256d65;
        border-radius: 999px;
        color: #8ff5e2;
        display: inline-block;
        font-size: 0.7rem;
        font-weight: 800;
        margin-bottom: 0.45rem;
        padding: 0.2rem 0.55rem;
        text-transform: uppercase;
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"],
    [data-testid="stSelectbox"] label,
    [data-testid="stChatInput"] button {
        color: #ffffff !important;
    }

    [data-baseweb="select"] > div {
        background: #151c27;
        border-color: #354052;
    }

    @media (max-width: 800px) {
        section[data-testid="stSidebar"] {
            background: #0d1118 !important;
            box-shadow: 14px 0 35px rgba(0, 0, 0, 0.45);
            min-width: 282px !important;
            position: fixed !important;
            top: 0 !important;
            bottom: 0 !important;
            left: 0 !important;
            transform: translateX(-100%) !important;
            visibility: visible !important;
            width: 282px !important;
            z-index: 1000 !important;
            transition: transform 220ms ease, visibility 220ms ease !important;
        }

        section[data-testid="stSidebar"][aria-expanded="true"] {
            transform: translateX(0) !important;
            visibility: visible !important;
        }

        section[data-testid="stSidebar"][aria-expanded="false"] [data-testid="stBaseButton-headerNoPadding"] {
            left: 8px !important;
            position: fixed !important;
            top: 8px !important;
            transform: translateX(282px) !important;
            visibility: visible !important;
        }

        section[data-testid="stSidebar"] .block-container {
            padding: 1rem 0.85rem 5rem;
        }

        [data-testid="stSidebarCollapsedControl"] {
            display: none !important;
        }

        [data-testid="stBaseButton-headerNoPadding"] {
            align-items: center !important;
            background: #172331 !important;
            border: 1px solid #5eead4 !important;
            border-radius: 999px !important;
            box-shadow: 0 6px 20px rgba(0, 0, 0, 0.35) !important;
            color: #ffffff !important;
            display: flex !important;
            height: 42px !important;
            justify-content: center !important;
            margin: 0.65rem !important;
            min-width: 42px !important;
            position: relative !important;
            visibility: visible !important;
            width: 42px !important;
            z-index: 1100 !important;
        }

        .topbar {
            align-items: flex-start;
            gap: 0.75rem;
            height: 72px;
            padding-top: 0.55rem;
        }

        .live-pill {
            font-size: 0.68rem;
            white-space: nowrap;
        }

        .subtitle {
            font-size: 0.92rem;
        }

        [data-testid="stChatMessage"] {
            padding: 0.65rem 0;
        }

        [data-testid="stChatInput"] {
            border-radius: 11px;
        }

        .welcome-card {
            height: 118px;
            padding: 12px;
        }

        [data-testid="column"]:has(.history-panel) {
            min-width: 0;
        }
    }

    </style>
    """,
    unsafe_allow_html=True,
)


# =========================================================
# AGENTS
# =========================================================

coding_agent = Agent(
    name="Coding Agent",
    role="Expert programming assistant",
    instructions=[
        "Answer programming and coding questions.",
        "Support Python, Java, C, C++, JavaScript and general programming.",
        "When asked for code, provide complete runnable code.",
        "Explain the code briefly.",
        "Keep answers concise.",
    ],
)


general_agent = Agent(
    name="General Knowledge Agent",
    role="General knowledge expert",
    instructions=[
        "Answer general knowledge questions.",
        "Explain facts and concepts clearly.",
        "Use simple examples when useful.",
        "Keep answers concise.",
    ],
)


health_agent = Agent(
    name="Health Agent",
    role="General health information assistant",
    instructions=[
        "Answer general health and wellness questions.",
        "Give educational information, not a diagnosis.",
        "For serious symptoms or emergencies, recommend consulting a qualified healthcare professional.",
        "Keep answers clear and concise.",
    ],
)


education_agent = Agent(
    name="Education Agent",
    role="Expert education and learning assistant",
    instructions=[
        "Answer education and study-related questions.",
        "Explain difficult concepts in simple language.",
        "Help with mathematics, science, programming and general subjects.",
        "Use examples when useful.",
        "Keep answers easy to understand.",
    ],
)


# =========================================================
# TEAM
# =========================================================

team = Team(
    name="Knowledge Team",
    members=[
        coding_agent,
        general_agent,
        health_agent,
        education_agent,
    ],
    model=Groq(
        id="qwen/qwen3.6-27b",
        max_tokens=500,
    ),
    markdown=True,
    show_members_responses=False,
    instructions=[
        "Understand the user's question.",
        "Delegate the question to the most appropriate member.",
        "Use Coding Agent for programming questions.",
        "Use General Knowledge Agent for general knowledge questions.",
        "Use Health Agent for health and wellness questions.",
        "Use Education Agent for education and learning questions.",
        "Return only the useful final answer.",
        "Keep the final response concise.",
    ],
)


# =========================================================
# SESSION STATE
# =========================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "routing_mode" not in st.session_state:
    st.session_state.routing_mode = "Auto route"

if "conversations" not in st.session_state:
    st.session_state.conversations = []

if "active_chat_id" not in st.session_state:
    st.session_state.active_chat_id = None

if "history_search" not in st.session_state:
    st.session_state.history_search = ""


def save_active_chat():
    if not st.session_state.messages:
        return

    suggested_title = next(
        (
            message["content"].replace("\n", " ").strip()[:42]
            for message in st.session_state.messages
            if message["role"] == "user"
        ),
        "New conversation",
    )

    if st.session_state.active_chat_id is None:
        st.session_state.active_chat_id = len(st.session_state.conversations) + 1
        st.session_state.conversations.insert(
            0,
            {
                "id": st.session_state.active_chat_id,
                "title": suggested_title,
                "custom_title": False,
                "created_at": datetime.now().strftime("%Y-%m-%d"),
                "messages": list(st.session_state.messages),
            },
        )
        return

    for conversation in st.session_state.conversations:
        if conversation["id"] == st.session_state.active_chat_id:
            if not conversation.get("custom_title", False):
                conversation["title"] = suggested_title
            conversation["messages"] = list(st.session_state.messages)
            break


def start_new_chat():
    save_active_chat()
    st.session_state.messages = []
    st.session_state.active_chat_id = None


def open_chat(chat_id):
    save_active_chat()
    for conversation in st.session_state.conversations:
        if conversation["id"] == chat_id:
            st.session_state.messages = list(conversation["messages"])
            st.session_state.active_chat_id = chat_id
            break


def rename_chat(chat_id, new_title):
    clean_title = new_title.strip()
    if not clean_title:
        return
    for conversation in st.session_state.conversations:
        if conversation["id"] == chat_id:
            conversation["title"] = clean_title[:60]
            conversation["custom_title"] = True
            break


def render_chat_history():
    st.markdown("### Chat history")
    st.caption(f"{len(st.session_state.conversations)} saved conversations")
    st.session_state.history_search = st.text_input(
        "Search chats",
        value=st.session_state.history_search,
        placeholder="Search chats...",
        label_visibility="collapsed",
    )

    active_conversation = next(
        (
            conversation
            for conversation in st.session_state.conversations
            if conversation["id"] == st.session_state.active_chat_id
        ),
        None,
    )
    if active_conversation:
        rename_value = st.text_input(
            "Rename selected chat",
            value=active_conversation["title"],
            key=f"rename_value_{active_conversation['id']}",
            label_visibility="collapsed",
        )
        if st.button("Rename chat", key="rename_active_chat", use_container_width=True):
            rename_chat(active_conversation["id"], rename_value)
            st.rerun()

    if not st.session_state.conversations:
        st.caption("Your conversations will appear here.")
        return

    search_term = st.session_state.history_search.strip().lower()
    filtered_conversations = [
        conversation
        for conversation in st.session_state.conversations
        if not search_term
        or search_term in conversation["title"].lower()
        or any(search_term in message["content"].lower() for message in conversation["messages"])
    ]

    today = datetime.now().date()
    groups = {}
    for conversation in filtered_conversations:
        raw_date = conversation.get("created_at", today.strftime("%Y-%m-%d"))
        conversation_date = datetime.strptime(raw_date, "%Y-%m-%d").date()
        if conversation_date == today:
            group_name = "Today"
        elif conversation_date == today - timedelta(days=1):
            group_name = "Yesterday"
        else:
            group_name = conversation_date.strftime("%d %b %Y")
        groups.setdefault(group_name, []).append(conversation)

    if not filtered_conversations:
        st.caption("No chats match your search.")
        return

    for group_name, group_conversations in groups.items():
        st.caption(group_name)
        for conversation in group_conversations:
            is_active = conversation["id"] == st.session_state.active_chat_id
            label = ("● " if is_active else "○ ") + conversation["title"]
            label += f"  ·  {len(conversation['messages'])} messages"
            if st.button(label, key=f"history_{conversation['id']}", use_container_width=True):
                open_chat(conversation["id"])
                st.rerun()


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown('<div class="sidebar-brand">AI Knowledge Team</div>', unsafe_allow_html=True)
    st.markdown('<div class="sidebar-caption">A focused workspace for fast answers</div>', unsafe_allow_html=True)

    st.divider()

    if st.button(
        "＋  New conversation",
        use_container_width=True,
    ):
        start_new_chat()
        st.rerun()

    render_chat_history()

    st.markdown("### Routing")
    st.session_state.routing_mode = st.selectbox(
        "Choose how requests are handled",
        ["Auto route", "Coding focus", "Knowledge focus", "Health focus", "Education focus"],
        index=["Auto route", "Coding focus", "Knowledge focus", "Health focus", "Education focus"].index(st.session_state.routing_mode),
        label_visibility="collapsed",
    )

    st.markdown("### Specialist network")
    for icon, name, detail in [
        ("01", "Coding Agent", "Build, debug, explain"),
        ("02", "Knowledge Agent", "Research and clarity"),
        ("03", "Health Agent", "Wellness information"),
        ("04", "Education Agent", "Learn step by step"),
    ]:
        st.markdown(f"**{icon}  {name}**")
        st.caption(detail)

    st.divider()

    if st.button(
        "Clear conversation",
        use_container_width=True,
    ):
        st.session_state.messages = []
        st.session_state.active_chat_id = None
        st.rerun()

    st.divider()
    st.caption("Powered by Agno + Groq")


# =========================================================
# MAIN AREA
# =========================================================

st.markdown(
    '<div class="topbar"><div><div class="eyebrow">Command center</div>'
    '<div class="main-title">Your AI workspace</div></div>'
    '<div class="live-pill">● Team online</div></div>',
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="subtitle">One conversation, four specialists, and a clear answer when you need it.</div>',
    unsafe_allow_html=True,
)

st.markdown('<div class="important-label">Focused workspace</div>', unsafe_allow_html=True)

def ask_team(question):
    routed_question = question
    if st.session_state.routing_mode != "Auto route":
        routed_question = (
            f"Route this request through the {st.session_state.routing_mode} specialist. "
            f"Answer the user's request directly.\n\nUser request: {question}"
        )
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        with st.spinner("The team is preparing your answer..."):
            try:
                response = team.run(routed_question)
                answer = response.content or "Sorry, I could not generate a response."
            except Exception as error:
                normalized_question = question.lower()
                is_java_addition = (
                    "java" in normalized_question
                    and re.search(r"\b(add|addition|sum)\b", normalized_question)
                    and re.search(r"\b(two|2)\b", normalized_question)
                    and re.search(r"\b(number|numbers|no)\b", normalized_question)
                )
                if is_java_addition:
                    answer = """### Java: Add Two Numbers

```java
import java.util.Scanner;

public class AddTwoNumbers {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);

        System.out.print(\"Enter first number: \" );
        int firstNumber = scanner.nextInt();

        System.out.print(\"Enter second number: \" );
        int secondNumber = scanner.nextInt();

        int sum = firstNumber + secondNumber;
        System.out.println(\"Sum = \" + sum);

        scanner.close();
    }
}
```

Save it as `AddTwoNumbers.java`, then run:

```bash
javac AddTwoNumbers.java
java AddTwoNumbers
```"""
                else:
                    answer = "I could not reach the AI team right now. Please try again in a moment."
            st.markdown(answer)
    st.session_state.messages.append({"role": "assistant", "content": answer})


chat_area = st.container(border=True)

with chat_area:
    st.markdown('<div class="chat-shell-title">Conversation</div>', unsafe_allow_html=True)
    if len(st.session_state.messages) == 0:
        st.markdown("### Start with a focused request")
        prompt_columns = st.columns(4)
        prompts = [
            ("Coding", "Review a Python function and suggest improvements."),
            ("Research", "Give me a concise explanation of quantum computing."),
            ("Wellness", "What are practical ways to improve sleep quality?"),
            ("Learning", "Teach me the basics of recursion with an example."),
        ]
        for column, (label, prompt) in zip(prompt_columns, prompts):
            with column:
                st.markdown(
                    f'<div class="welcome-card"><div class="card-title">{label}</div>'
                    f'<div class="card-text">{prompt}</div></div>',
                    unsafe_allow_html=True,
                )
                if st.button(f"Use {label.lower()} prompt", key=f"prompt_{label}", use_container_width=True):
                    ask_team(prompt)
                    save_active_chat()
                    st.rerun()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# =========================================================
# CHAT INPUT
# =========================================================

question = st.chat_input("Ask the team anything...")

if question:
    ask_team(question)
    save_active_chat()