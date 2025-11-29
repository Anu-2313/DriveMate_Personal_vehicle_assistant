# app.py
import streamlit as st
from chatbot import create_chatbot, get_response
import time

# Modern DriveMate UI with Sidebar Layout
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* Hide default Streamlit elements */
    .stApp > header { visibility: hidden; }
    .stApp > div:first-child { padding-top: 0; }
    
    /* Main layout */
    .main {
        background: #0f0f0f;
        min-height: 100vh;
        display: flex;
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar styling */
    .sidebar {
        background: linear-gradient(180deg, #1a1a1a 0%, #0f0f0f 100%);
        border-right: 1px solid #2a2a2a;
    }
    
    .sidebar .stMarkdown {
        color: #ffffff !important;
    }
    
    .sidebar .stMarkdown h3 {
        color: #ffc107 !important;
        font-weight: 700 !important;
        margin-bottom: 1rem !important;
    }
    
    .sidebar .stButton > button {
        background: #2a2a2a !important;
        border: 1px solid #3a3a3a !important;
        border-radius: 12px !important;
        color: #ffffff !important;
        font-weight: 500 !important;
        transition: all 0.2s ease !important;
        margin-bottom: 0.5rem !important;
    }
    
    .sidebar .stButton > button:hover {
        background: #3a3a3a !important;
        border-color: #ffc107 !important;
        transform: translateY(-1px) !important;
    }
    
    .sidebar-header {
        text-align: center;
        margin-bottom: 2rem;
        padding-bottom: 1.5rem;
        border-bottom: 1px solid #2a2a2a;
    }
    
    .logo-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.75rem;
        margin-bottom: 1rem;
    }
    
    .logo-icon {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #ffc107, #ff8f00);
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
        box-shadow: 0 4px 12px rgba(255, 193, 7, 0.3);
    }
    
    .logo-text {
        font-size: 1.5rem;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -0.02em;
    }
    
    .sidebar-section {
        margin-bottom: 2rem;
    }
    
    .section-title {
        font-size: 0.75rem;
        font-weight: 600;
        color: #888888;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        margin-bottom: 1rem;
    }
    
    .sidebar-button {
        width: 100%;
        background: #2a2a2a;
        border: 1px solid #3a3a3a;
        border-radius: 12px;
        padding: 0.875rem 1rem;
        color: #ffffff;
        font-weight: 500;
        font-size: 0.9rem;
        margin-bottom: 0.5rem;
        transition: all 0.2s ease;
        cursor: pointer;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    
    .sidebar-button:hover {
        background: #3a3a3a;
        border-color: #ffc107;
        transform: translateY(-1px);
    }
    
    .sidebar-button-icon {
        font-size: 1.1rem;
        opacity: 0.8;
    }
    
    /* Main content area */
    .main-content {
        flex: 1;
        background: #0f0f0f;
        min-height: 100vh;
    }
    
    .content-container {
        padding: 2rem;
        max-width: 1000px;
        margin: 0 auto;
    }
    
    /* Welcome banner */
    .welcome-banner {
        background: linear-gradient(135deg, #ff6b35 0%, #f7931e 100%);
        border-radius: 20px;
        padding: 2.5rem;
        margin-bottom: 2rem;
        position: relative;
        overflow: hidden;
        box-shadow: 0 20px 40px rgba(255, 107, 53, 0.2);
    }
    
    .welcome-banner::before {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 200px;
        height: 200px;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="40" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="2"/><circle cx="50" cy="50" r="25" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="1"/></svg>');
        opacity: 0.3;
    }
    
    .banner-content {
        position: relative;
        z-index: 2;
    }
    
    .banner-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #ffffff;
        margin: 0 0 0.5rem 0;
        letter-spacing: -0.02em;
    }
    
    .banner-subtitle {
        font-size: 1.1rem;
        color: rgba(255, 255, 255, 0.9);
        margin: 0 0 1.5rem 0;
        font-weight: 400;
    }
    
    .status-badge {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        background: rgba(0, 0, 0, 0.2);
        color: #ffffff;
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 500;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .status-dot {
        width: 8px;
        height: 8px;
        background: #4ade80;
        border-radius: 50%;
        animation: pulse 2s infinite;
    }
    
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }
    
    .car-illustration {
        position: absolute;
        right: 2rem;
        top: 50%;
        transform: translateY(-50%);
        font-size: 4rem;
        opacity: 0.8;
        z-index: 1;
    }
    
    /* Chat interface */
    .chat-container {
        background: #1a1a1a;
        border-radius: 16px;
        padding: 2rem;
        border: 1px solid #2a2a2a;
        margin-bottom: 2rem;
    }
    
    .chat-messages {
        max-height: 500px;
        overflow-y: auto;
        margin-bottom: 1.5rem;
    }
    
    .message {
        display: flex;
        align-items: flex-start;
        gap: 0.75rem;
        margin-bottom: 1rem;
        animation: slideIn 0.3s ease-out;
    }
    
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .message-avatar {
        width: 32px;
        height: 32px;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.9rem;
        flex-shrink: 0;
    }
    
    .user-avatar {
        background: linear-gradient(135deg, #3b82f6, #1d4ed8);
        color: white;
    }
    
    .bot-avatar {
        background: linear-gradient(135deg, #ffc107, #ff8f00);
        color: white;
    }
    
    .message-content {
        flex: 1;
        background: #2a2a2a;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        border: 1px solid #3a3a3a;
    }
    
    .message-content p {
        margin: 0;
        color: #ffffff;
        line-height: 1.5;
    }
    
    .thinking-message {
        display: flex;
        align-items: center;
        gap: 0.75rem;
        color: #888888;
        font-style: italic;
    }
    
    .thinking-dots {
        display: flex;
        gap: 0.25rem;
    }
    
    .thinking-dot {
        width: 6px;
        height: 6px;
        background: #888888;
        border-radius: 50%;
        animation: thinking 1.5s infinite;
    }
    
    .thinking-dot:nth-child(2) { animation-delay: 0.2s; }
    .thinking-dot:nth-child(3) { animation-delay: 0.4s; }
    
    @keyframes thinking {
        0%, 60%, 100% { opacity: 0.3; }
        30% { opacity: 1; }
    }
    
    /* Input styling */
    .chat-input-container {
        position: relative;
    }
    
    .chat-input {
        width: 100%;
        background: #2a2a2a;
        border: 1px solid #3a3a3a;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        color: #ffffff;
        font-size: 1rem;
        font-family: 'Inter', sans-serif;
        transition: all 0.2s ease;
    }
    
    .chat-input:focus {
        outline: none;
        border-color: #ffc107;
        box-shadow: 0 0 0 3px rgba(255, 193, 7, 0.1);
    }
    
    .chat-input::placeholder {
        color: #888888;
    }
    
    /* Responsive design */
    @media (max-width: 768px) {
        .sidebar {
            transform: translateX(-100%);
            transition: transform 0.3s ease;
        }
        
        .main-content {
            margin-left: 0;
        }
        
        .welcome-banner {
            padding: 1.5rem;
        }
        
        .banner-title {
            font-size: 2rem;
        }
        
        .car-illustration {
            display: none;
        }
    }
    
    /* Custom scrollbar */
    .chat-messages::-webkit-scrollbar {
        width: 6px;
    }
    
    .chat-messages::-webkit-scrollbar-track {
        background: #1a1a1a;
    }
    
    .chat-messages::-webkit-scrollbar-thumb {
        background: #3a3a3a;
        border-radius: 3px;
    }
    
    .chat-messages::-webkit-scrollbar-thumb:hover {
        background: #4a4a4a;
    }
</style>
""", unsafe_allow_html=True)

# Set up Streamlit app
st.set_page_config(
    page_title="DriveMate — Personal Vehicle Assistant", 
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "conversation" not in st.session_state:
    st.session_state.conversation = create_chatbot()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Main layout container
st.markdown('<div class="main">', unsafe_allow_html=True)

# Sidebar with DriveMate branding
with st.sidebar:
    # Logo and branding
    st.markdown("""
    <div style="text-align: center; margin-bottom: 2rem; padding-bottom: 1.5rem; border-bottom: 1px solid #2a2a2a;">
        <div style="display: flex; align-items: center; justify-content: center; gap: 0.75rem; margin-bottom: 1rem;">
            <div style="width: 40px; height: 40px; background: linear-gradient(135deg, #ffc107, #ff8f00); border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; box-shadow: 0 4px 12px rgba(255, 193, 7, 0.3);">🚗</div>
            <div style="font-size: 1.5rem; font-weight: 800; color: #ffffff; letter-spacing: -0.02em;">DriveMate</div>
            </div>
            </div>
            """, unsafe_allow_html=True)

    # Clear Chat button
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.chat_history = []
        st.rerun()
    
    st.markdown("---")
    
    # Quick Actions
    st.markdown("### 🚀 Quick Actions")
    
    if st.button("🔧 Maintenance Check", use_container_width=True):
        st.session_state.chat_history.append(("You", "What maintenance should I perform on my vehicle?"))
        st.rerun()
    
    if st.button("⛽ Fuel Tips", use_container_width=True):
        st.session_state.chat_history.append(("You", "How can I improve my vehicle's fuel efficiency?"))
        st.rerun()
    
    if st.button("🛣️ Route Help", use_container_width=True):
        st.session_state.chat_history.append(("You", "What's the best route for my trip?"))
        st.rerun()
    
    st.markdown("---")
    
    # Features
    st.markdown("### 🎯 Features")
    st.markdown("""
    - 🔧 **Maintenance Guidance**
    - ⛽ **Fuel Efficiency Tips**  
    - 🛣️ **Route Optimization**
    - 🚨 **Safety Alerts**
    - 📱 **Smart Integration**
    """)
    
    st.markdown("---")
    
    # Session info
    st.markdown("### 📊 Session Info")
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Messages", len(st.session_state.chat_history))
    with col2:
        st.metric("Status", "🟢 Active")

# Main content area
st.markdown('<div class="main-content">', unsafe_allow_html=True)
st.markdown('<div class="content-container">', unsafe_allow_html=True)

# Welcome banner
st.markdown("""
<div class="welcome-banner">
    <div class="banner-content">
        <h1 class="banner-title">DriveMate — Personal Vehicle Assistant</h1>
        <p class="banner-subtitle">Smart, fast and reliable help for your journeys</p>
        <div class="status-badge">
            <div class="status-dot"></div>
            Online • Powered by AI
        </div>
    </div>
    <div class="car-illustration">🚗</div>
</div>
""", unsafe_allow_html=True)

# Chat interface
st.markdown('<div class="chat-container">', unsafe_allow_html=True)

# Show thinking message if no chat history
if not st.session_state.chat_history:
    st.markdown("""
    <div class="thinking-message">
        <div class="thinking-dots">
            <div class="thinking-dot"></div>
            <div class="thinking-dot"></div>
            <div class="thinking-dot"></div>
        </div>
        DriveMate is thinking...
    </div>
    """, unsafe_allow_html=True)

# Chat messages
if st.session_state.chat_history:
    st.markdown('<div class="chat-messages">', unsafe_allow_html=True)
    
    for i, (role, text) in enumerate(st.session_state.chat_history):
        if role == "You":
            st.markdown(f"""
            <div class="message">
                <div class="message-avatar user-avatar">👤</div>
                <div class="message-content">
                    <p>{text}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="message">
                <div class="message-avatar bot-avatar">🚗</div>
                <div class="message-content">
                    <p>{text}</p>
                </div>
            </div>
            """, unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Chat input
st.markdown('<div class="chat-input-container">', unsafe_allow_html=True)
user_input = st.text_input(
    "Message", 
    placeholder="Ask about vehicle maintenance, driving tips, or automotive questions...", 
    key="chat_input",
    label_visibility="collapsed"
)
st.markdown('</div>', unsafe_allow_html=True)

# When user sends message
if user_input:
    with st.spinner("DriveMate is analyzing your request..."):
        response = get_response(st.session_state.conversation, user_input)
        st.session_state.chat_history.append(("You", user_input))
        st.session_state.chat_history.append(("Bot", response))
        st.rerun()

st.markdown('</div>', unsafe_allow_html=True)  # Close chat-container
st.markdown('</div>', unsafe_allow_html=True)  # Close content-container
st.markdown('</div>', unsafe_allow_html=True)  # Close main-content
st.markdown('</div>', unsafe_allow_html=True)  # Close main


