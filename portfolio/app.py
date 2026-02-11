import streamlit as st
import sys
from pathlib import Path

# Add project root to path
# This is necessary because we are running from d:/safeGuardAi/portfolio/app.py
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from portfolio.user_data import NAME, ROLE, BIO, SOCIAL_LINKS, PROJECTS, PROFILE_PIC
from portfolio.llm_helper import PortfolioLLM
import os

# --- Page Config ---
st.set_page_config(
    page_title=f"{NAME} - Portfolio",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS ---
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
    }
    .profile-img {
        border-radius: 50%;
        border: 4px solid #1E88E5; 
        box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    }
    h1, h2, h3 {
        color: #0D47A1;
    }
    .chat-row {
        display: flex;
        margin: 5px;
        width: 100%;
    }
    .user-bubble {
        background-color: #E3F2FD;
        padding: 10px;
        border-radius: 10px;
        margin-left: auto;
        max-width: 80%;
    }
    .bot-bubble {
        background-color: #FFFFFF;
        padding: 10px;
        border-radius: 10px;
        border: 1px solid #E0E0E0; 
        max-width: 80%;
    }
</style>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    # Check if profile pic matches a local file or is a URL
    if "http" in PROFILE_PIC:
        st.image(PROFILE_PIC, width=200)
    else:
        try:
            st.image( str(Path(__file__).parent / PROFILE_PIC), width=200 )
        except Exception:
            st.image("https://placehold.co/200x200?text=No+Image", width=200)

    st.title(NAME)
    st.write(f"**{ROLE}**")
    st.markdown("---")
    
    st.write("### Connect with me")
    for platform, link in SOCIAL_LINKS.items():
        st.markdown(f"[{platform}]({link})")
    
    st.markdown("---")
    if st.button("Download Resume"):
        st.toast("Resume download feature coming soon!") # Placeholder

# --- Main Content ---

tab1, tab2 = st.tabs(["📂 Portfolio", "💬 Chat Assistant"])

with tab1:
    st.header(f"Welcome to my Portfolio")
    st.write(BIO)
    
    st.markdown("### 🚀 Featured Projects")
    
    # Display projects in a grid
    cols = st.columns(2)
    for i, project in enumerate(PROJECTS):
        with cols[i % 2]:
            with st.container(border=True):
                st.subheader(project["title"])
                st.write(project["description"])
                st.write("**Tech Stack:** " + ", ".join(project["tech_stack"]))
                st.link_button("View Project", project["link"])

with tab2:
    st.header(f"Chat with {NAME}'s AI Assistant")
    st.info("Ask me anything about my experience, skills, or projects!")
    
    # Initialize Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = []
        # Initial greeting
        st.session_state.messages.append({"role": "assistant", "content": f"Hi! I'm {NAME}'s AI assistant. How can I help you today?"})

    # Display Chat History
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Ask a question..."):
        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate Response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    llm = PortfolioLLM() # Re-instantiate or keep in session state
                    # Pass history excluding the first greeting if needed, or include all
                    # For simple turns, we just pass the last query or basic history context in llm_helper
                    
                    response = llm.get_response(prompt, st.session_state.messages)
                    st.markdown(response)
                    
                    # Add assistant response to history
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    
                except Exception as e:
                    st.error(f"Error: {e}")
