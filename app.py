import streamlit as st

st.set_page_config(page_title="DealBot", layout="wide")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("DealBot Controls")

scan_button = st.sidebar.button("🔍 Scan Deals")
clear_button = st.sidebar.button("🧹 Clear Chat")

st.sidebar.write("---")
st.sidebar.write("Filters coming soon...")


# -----------------------------
# Main Layout
# -----------------------------
st.title("DealBot Dashboard")

col1, col2 = st.columns([1, 1])

# -----------------------------
# Chat / Commands (Left Column)
# -----------------------------
with col1:
    st.subheader("💬 Chat / Commands")

    # Chat history stored in session_state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Display chat history
    for msg in st.session_state.messages:
        st.write(msg)

    # Chat input
    user_input = st.text_input("Type a message:", key="chat_input")

    # Send button
    if st.button("Send"):
        if user_input.strip() != "":
            st.session_state.messages.append(f"**You:** {user_input}")
            st.rerun()


# -----------------------------
# Results Panel (Right Column)
# -----------------------------
with col2:
    st.subheader("📊 Results")

    if scan_button:
        st.write("Scanning deals... (placeholder)")
        st.write("This will connect to your backend engine later.")

    if clear_button:
        st.session_state.messages = []
        st.rerun()

    st.write("Results will appear here.")