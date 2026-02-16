import html
import time
import streamlit as st

st.set_page_config(page_title="Hello App", page_icon="👋")

st.title("Hello World 🚀")

name = st.text_input("Enter your name", placeholder="Your name here")

if name and name.strip():
    safe_name = html.escape(name.strip())
    # Unique id per run so the browser mounts new elements and replays animations each time
    run_id = int(time.time() * 1000)
    greeting_html = f"""
    <style>
    .greeting-wrapper {{
        position: relative;
        min-height: 60vh;
        overflow: visible;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
    }}
    .greeting-container {{
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        min-height: 50vh;
    }}
    .greeting-text {{
        font-size: 4rem;
        font-weight: bold;
        text-align: center;
        animation: zoomIn 0.6s ease-out forwards;
    }}
    @keyframes zoomIn {{
        from {{
            transform: scale(0.2);
            opacity: 0;
        }}
        to {{
            transform: scale(1);
            opacity: 1;
        }}
    }}
    .balloons {{
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 100vh;
        pointer-events: none;
        overflow: visible;
    }}
    .balloon {{
        position: absolute;
        bottom: -2em;
        font-size: 2rem;
        animation: floatUp 4s ease-in forwards;
    }}
    .balloon:nth-child(1) {{ left: 10%; animation-delay: 0.9s; animation-duration: 4.5s; }}
    .balloon:nth-child(2) {{ left: 25%; animation-delay: 1.1s; animation-duration: 4s; }}
    .balloon:nth-child(3) {{ left: 40%; animation-delay: 0.8s; animation-duration: 5s; }}
    .balloon:nth-child(4) {{ left: 55%; animation-delay: 1.2s; animation-duration: 4.2s; }}
    .balloon:nth-child(5) {{ left: 70%; animation-delay: 1s; animation-duration: 4.8s; }}
    .balloon:nth-child(6) {{ left: 85%; animation-delay: 1.15s; animation-duration: 4.3s; }}
    @keyframes floatUp {{
        from {{
            transform: translateY(0) translateX(0);
            opacity: 1;
        }}
        to {{
            transform: translateY(-120vh) translateX(10px);
            opacity: 0.9;
        }}
    }}
    </style>
    <div id="greeting-{run_id}" class="greeting-wrapper">
        <div class="greeting-container">
            <div class="greeting-text">Hello, {safe_name}!</div>
        </div>
        <div class="balloons">
            <span class="balloon">🎈</span>
            <span class="balloon">🎈</span>
            <span class="balloon">🎈</span>
            <span class="balloon">🎈</span>
            <span class="balloon">🎈</span>
            <span class="balloon">🎈</span>
        </div>
    </div>
    """
    st.markdown(greeting_html, unsafe_allow_html=True)
else:
    st.write("Hello World")
