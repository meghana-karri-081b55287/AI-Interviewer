"""Streamlit route that opens the existing interview application."""

import streamlit as st

from app import main
from auth import is_authenticated


demo = str(st.query_params.get("demo", "")).lower() == "true"
if demo:
    st.session_state["demo_mode"] = True
    main()
elif is_authenticated():
    main()
else:
    st.switch_page("pages/login.py")
