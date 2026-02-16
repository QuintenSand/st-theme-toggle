import streamlit as st

def theme_toggle(
    theme_1_name="Light", 
    theme_1_colors={"bg": "#FFFFFF", "txt": "#31333F"},
    theme_2_name="Dark",
    theme_2_colors={"bg": "#0E1117", "txt": "#FAFAFA"},
    key="theme_toggle"
):
    """
    Injects a floating theme toggle button in the top right corner.
    """
    if key not in st.session_state:
        st.session_state[key] = theme_1_name

    current_is_theme_1 = st.session_state[key] == theme_1_name
    active = theme_1_colors if current_is_theme_1 else theme_2_colors
    next_theme = theme_2_name if current_is_theme_1 else theme_1_name

    # The CSS "Patch"
    st.markdown(f"""
        <style>
            .stApp {{
                background-color: {active['bg']};
                color: {active['txt']};
                transition: all 0.5s ease;
            }}
            /* Target the header to ensure the button stays on top */
            header[data-testid="stHeader"] {{
                background-color: rgba(0,0,0,0) !important;
            }}
            .st-emotion-cache-18ni7ap {{ 
                z-index: 999999; 
            }}
            #theme-toggle-wrapper {{
                position: fixed;
                top: 10px;
                right: 60px;
                z-index: 1000000;
            }}
        </style>
        <div id="theme-toggle-wrapper"></div>
    """, unsafe_allow_html=True)

    # Placing the button
    with st.container():
        if st.button(f"Go {next_theme}", key=f"{key}_btn"):
            st.session_state[key] = next_theme
            st.rerun()

    return st.session_state[key]