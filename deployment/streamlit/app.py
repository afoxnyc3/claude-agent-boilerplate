"""
Streamlit Deployment - Web UI for the agent
Perfect for MVP and demo deployments
"""

import asyncio
import sys
from pathlib import Path

import streamlit as st

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agent import send_query


# Page config
st.set_page_config(
    page_title="AI Agent",
    page_icon="🤖",
    layout="wide",
)


# Custom CSS
st.markdown("""
<style>
    .stChatMessage {
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .user-message {
        background-color: #e3f2fd;
    }
    .assistant-message {
        background-color: #f5f5f5;
    }
</style>
""", unsafe_allow_html=True)


def init_session_state():
    """Initialize session state variables"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "conversation_active" not in st.session_state:
        st.session_state.conversation_active = False


async def process_query(prompt: str, output_style: str = None):
    """Process user query and return response"""
    result, messages = await send_query(
        prompt=prompt,
        continue_conversation=st.session_state.conversation_active,
        output_style=output_style,
    )
    st.session_state.conversation_active = True
    return result


def main():
    init_session_state()

    # Header
    st.title("🤖 AI Agent")
    st.markdown("---")

    # Sidebar configuration
    with st.sidebar:
        st.header("⚙️ Configuration")

        output_style = st.selectbox(
            "Output Style",
            options=[None, "concise", "detailed"],
            format_func=lambda x: "Default" if x is None else x.title()
        )

        if st.button("🔄 Clear Conversation"):
            st.session_state.messages = []
            st.session_state.conversation_active = False
            st.rerun()

        st.markdown("---")
        st.markdown("### 📚 About")
        st.markdown("""
        This agent is powered by Claude Code SDK.

        **Features:**
        - Multi-turn conversations
        - Custom output styles
        - Tool integration
        - Subagent delegation
        """)

    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask me anything..."):
        # Add user message
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.markdown(prompt)

        # Get agent response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = asyncio.run(process_query(prompt, output_style))

            st.markdown(response)

        # Add assistant message
        st.session_state.messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()
