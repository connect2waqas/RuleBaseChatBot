import streamlit as st

from code_1 import EXIT_COMMANDS, get_response, responses

st.set_page_config(
    page_title="LogicBot – Rule-Based AI",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 LogicBot")
st.caption("Project 1: Rule-Based AI Chatbot from DecodeLabs")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi there! Welcome to DecodeLabs. I'm LogicBot — a deterministic, rule-based chatbot. Type a message below or browse commands in the sidebar.",
        }
    ]

with st.sidebar:
    st.header("About")
    st.markdown(
        """
        LogicBot uses **explicit rules** — no machine learning, no hallucinations.

        - Input → dictionary lookup → output
        - Case-insensitive matching
        - Deterministic responses every time
        """
    )

    st.divider()
    st.header("Quick commands")
    sample_commands = [
        "hello",
        "what is ai",
        "what is rule based ai",
        "tell me a joke",
        "rules",
        "help",
    ]
    for cmd in sample_commands:
        if st.button(cmd, key=f"cmd_{cmd}", use_container_width=True):
            st.session_state.pending_input = cmd

    st.divider()
    st.header("All commands")
    with st.expander(f"Browse {len(responses)} commands"):
        st.text(", ".join(sorted(responses.keys())))

    if st.button("Clear chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared. What would you like to explore?",
            }
        ]
        st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

pending = st.session_state.pop("pending_input", None)
user_input = st.chat_input("Type your message here...") or pending

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    normalized = user_input.strip().lower()
    if normalized in EXIT_COMMANDS:
        reply = "Goodbye! Come back soon to learn more AI."
        st.session_state.messages.append({"role": "assistant", "content": reply})
        st.rerun()

    reply = get_response(user_input)
    if reply:
        st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()
