"""Shared presentation helpers for login and signup pages."""

import streamlit as st


def render_auth_css():
    """Apply the blue-and-white authentication page styling."""
    st.markdown(
        """
        <style>
        :root {
            --blue: #2563eb;
            --navy: #0f172a;
            --muted: #64748b;
            --border: #e2e8f0;
        }
        html, body, .stApp {
            background: #f8fbff;
            color: var(--navy);
            font-family: Inter, "Segoe UI", sans-serif;
        }
        #MainMenu, footer, header { visibility: hidden; }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stMainBlockContainer"] {
            max-width: 680px;
            padding-top: 46px;
            padding-bottom: 46px;
        }
        [data-testid="stForm"] {
            padding: 30px;
            border: 1px solid var(--border);
            border-radius: 14px;
            background: #ffffff;
            box-shadow: 0 20px 55px rgba(15,23,42,.09);
        }
        [data-testid="stTextInput"] input {
            min-height: 46px;
            border-color: #cbd5e1;
            border-radius: 8px;
            background: #ffffff;
            color: var(--navy);
        }
        [data-testid="stTextInput"] input:focus {
            border-color: var(--blue);
            box-shadow: 0 0 0 2px rgba(37,99,235,.14);
        }
        [data-testid="stFormSubmitButton"] button {
            width: 100%;
            min-height: 46px;
            border: 0;
            border-radius: 8px;
            background: var(--blue);
            color: #ffffff;
            font-weight: 700;
        }
        [data-testid="stFormSubmitButton"] button:hover {
            background: #1d4ed8;
            color: #ffffff;
        }
        .auth-brand {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            margin-bottom: 28px;
            color: var(--navy);
            font-size: 18px;
            font-weight: 750;
            text-decoration: none;
        }
        .auth-brand-mark {
            width: 36px;
            height: 36px;
            display: grid;
            place-items: center;
            border-radius: 9px;
            background: var(--blue);
            color: #ffffff;
            box-shadow: 0 6px 16px rgba(37,99,235,.22);
        }
        .auth-heading {
            margin: 0 0 24px;
            text-align: center;
        }
        .auth-heading h1 {
            margin: 0;
            color: var(--navy);
            font-size: 34px;
            letter-spacing: -.035em;
        }
        .auth-heading p {
            margin: 10px 0 0;
            color: var(--muted);
            font-size: 15px;
            line-height: 1.55;
        }
        .auth-links {
            margin-top: 22px;
            text-align: center;
            color: var(--muted);
            font-size: 14px;
        }
        .auth-links a {
            color: var(--blue);
            font-weight: 700;
            text-decoration: none;
        }
        .demo-link {
            display: block;
            width: 100%;
            min-height: 46px;
            margin-top: 12px;
            padding: 12px 18px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            background: #ffffff;
            color: #334155;
            text-align: center;
            font-size: 14px;
            font-weight: 700;
            text-decoration: none;
        }
        .demo-link:hover {
            border-color: #94a3b8;
            background: #f8fafc;
            color: #334155;
        }
        .auth-note {
            margin-top: 20px;
            color: #94a3b8;
            text-align: center;
            font-size: 12px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_auth_brand():
    """Render the shared authentication brand header."""
    st.markdown(
        """
        <a class="auth-brand" href="/" target="_top">
            <span class="auth-brand-mark">AI</span>
            AI Interviewer
        </a>
        """,
        unsafe_allow_html=True,
    )


def render_auth_heading(title, description):
    """Render the authentication page heading."""
    st.markdown(
        f"""
        <div class="auth-heading">
            <h1>{title}</h1>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_auth_links(message, link_text, page_path):
    """Render a reliable Streamlit account navigation link."""
    st.markdown(
        f'<div class="auth-links">{message}</div>',
        unsafe_allow_html=True,
    )
    st.page_link(page_path, label=link_text)


def render_demo_link():
    """Render a reliable one-click demo page link."""
    st.page_link(
        "pages/interview.py",
        label="Try Demo — No account needed →",
        query_params={"demo": "true"},
    )
