"""Login page for AI Interviewer."""

import streamlit as st

from auth import authenticate, is_authenticated
from auth_ui import (
    render_auth_brand,
    render_auth_css,
    render_auth_heading,
    render_auth_links,
    render_demo_link,
)


st.set_page_config(
    page_title="Login · AI Interviewer",
    page_icon="AI",
    layout="centered",
)

if is_authenticated():
    st.switch_page("pages/interview.py")

render_auth_css()
render_auth_brand()
render_auth_heading(
    "Welcome back",
    "Sign in to continue your interview preparation.",
)

with st.form("login_form"):
    email = st.text_input(
        "Enter your email address",
        placeholder="you@example.com",
        help="Enter the email address you used to create your account.",
        autocomplete="email",
        required=True,
    )
    password = st.text_input(
        "Enter your password",
        type="password",
        placeholder="Enter your password",
        help="Enter the password for your account.",
        autocomplete="current-password",
        required=True,
    )
    submitted = st.form_submit_button(
        "Sign in",
        type="primary",
        use_container_width=True,
    )

    if submitted:
        if not email.strip() or not password:
            st.error("Please enter both your email address and password.")
            st.stop()
        try:
            account = authenticate(email, password)
            if account is None:
                st.error("Email or password is incorrect.")
            else:
                st.session_state["auth_user"] = account
                st.rerun()
        except Exception:
            st.error(
                "We could not sign you in right now. Please try again."
            )

render_demo_link()
render_auth_links(
    "New to AI Interviewer?",
    "Create an account",
    "pages/signup.py",
)
st.markdown(
    '<div class="auth-note">Your account data is stored securely on this server.</div>',
    unsafe_allow_html=True,
)
