"""Account creation page for AI Interviewer."""

import streamlit as st

from auth import create_account, is_authenticated
from auth_ui import (
    render_auth_brand,
    render_auth_css,
    render_auth_heading,
    render_demo_link,
)


st.set_page_config(
    page_title="Create Account · AI Interviewer",
    page_icon="AI",
    layout="centered",
)

if is_authenticated():
    st.switch_page("pages/interview.py")

render_auth_css()
render_auth_brand()
render_auth_heading(
    "Create your account",
    "Start preparing for your next interview with personalized feedback.",
)

with st.form("signup_form"):
    name = st.text_input(
        "Full Name",
        placeholder="Enter your full name",
        help="Enter the name you want shown with your account.",
        autocomplete="name",
        required=True,
    )
    email = st.text_input(
        "Email Address",
        placeholder="Enter your email address",
        help="Use a valid email address that you can access.",
        autocomplete="email",
        required=True,
    )
    password = st.text_input(
        "Password",
        type="password",
        placeholder="Create a password",
        help="Use at least 8 characters.",
        autocomplete="new-password",
        required=True,
    )
    confirm_password = st.text_input(
        "Confirm Password",
        type="password",
        placeholder="Re-enter your password",
        help="Re-enter the same password.",
        autocomplete="new-password",
        required=True,
    )
    submitted = st.form_submit_button(
        "Create Account",
        type="primary",
        use_container_width=True,
    )

    if submitted:
        if not name.strip() or not email.strip() or not password:
            st.error("Please complete every account field.")
            st.stop()
        if password != confirm_password:
            st.error("The passwords do not match.")
        else:
            try:
                account = create_account(name, email, password)
                st.session_state["auth_user"] = account
                st.rerun()
            except ValueError as error:
                st.error(str(error))
            except Exception:
                st.error(
                    "Your account could not be created right now. "
                    "Please try again."
                )

render_demo_link()
st.markdown(
    '<div class="auth-links">'
    'Already have an account? <a href="./login" target="_top">Log in</a>'
    "</div>",
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="auth-note">By creating an account, you can save your session while this browser tab remains open.</div>',
    unsafe_allow_html=True,
)
