import streamlit as st
from typing import List, Tuple

# We assume these are already defined earlier in your notebook (Steps 1–6):
# - detect_lang()
# - retrieve(query, k=4)
# - generate_reply(user_query: str, chat_history: List[Tuple[str,str]]) -> (str, List[dict])

st.set_page_config(page_title="Karsaaz EBS Concierge", page_icon="💬", layout="centered")

st.title("Karsaaz EBS Concierge")
st.caption("Ask about any Karsaaz product. I’ll answer briefly and route you if another product fits better.")

# Session state for chat history: list of (role, text)
if "history" not in st.session_state:
    st.session_state.history = []

# Optional: show KB hits for debugging
with st.expander("KB hits (debug)"):
    st.write("Turn this off in production.")

# Chat UI
for role, text in st.session_state.history:
    with st.chat_message("user" if role=="user" else "assistant"):
        st.markdown(text)

# Quick replies (contextual defaults)
DEFAULT_QUICK = ["Pricing", "Features", "Start Guide", "Get a Quote"]

def run_inference(prompt: str):
    # Append user message
    st.session_state.history.append(("user", prompt))
    # Generate
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            reply, hits = generate_reply(prompt, st.session_state.history)
            st.markdown(reply)
            # Save to history
            st.session_state.history.append(("assistant", reply))
            # Debug view of KB hits
            with st.expander("KB hits (debug)", expanded=False):
                st.json(hits)

# Input bar
user_input = st.chat_input("Type your message…")
if user_input:
    run_inference(user_input)

# Quick reply buttons
st.divider()
st.write("Quick replies:")
cols = st.columns(len(DEFAULT_QUICK))
for i, label in enumerate(DEFAULT_QUICK):
    if cols[i].button(label):
        run_inference(label)
