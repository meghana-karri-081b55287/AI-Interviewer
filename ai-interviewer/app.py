"""Streamlit page for the AI Interviewer application."""

import time
from html import escape as escape_html

import streamlit as st
from streamlit.components.v1 import html

import ai_helpers
import avatar
from landing import render_landing
from utils import clean_one_line, read_resume


E1 = "Please type your name so I know what to call you."
E2 = "Please type the role you are applying for."
E3 = "That file is not a PDF. Please upload your resume as a .pdf file."
E4 = "I couldn't find any text in this PDF. It may be a scanned picture. Please upload a PDF where you can select and copy the text."
E5 = "I couldn't open this PDF. It may be damaged or password-protected. Please try another file."
E7 = "The AI could not write your questions right now. Please wait a moment and click Try again."
E8 = "The AI could not score your interview right now. Your answers are kept for this session. Please wait a moment and click Try again."
E9 = "The free avatar minutes for this month are used up. You can still practise in Text mode."
E10 = "The video interviewer could not start right now. You can try again, or use Text mode."
E11 = "The Beyond Presence key was not accepted. Check BEY_API_KEY in your .env file."
E12 = "I couldn't get the interview transcript. Please wait a few seconds and click Try again, or use Text mode."
E13 = "I didn't hear any answers in the interview. You can try the video interview again or use Text mode."
E14 = "Please answer at least one question before submitting."
UNKNOWN_ERROR = "Something went wrong. Please click Start over and try again."
MEGHANA_AVATAR = (
    "https://images.unsplash.com/photo-1494790108377-be9c29b29330"
    "?auto=format&fit=crop&w=160&h=160&q=85"
)


# Reset all session memory and return to the first screen.
def clear_session():
    auth_user = st.session_state.get("auth_user")
    demo_mode = st.session_state.get("demo_mode")
    st.session_state.clear()
    if auth_user:
        st.session_state["auth_user"] = auth_user
    if demo_mode:
        st.session_state["demo_mode"] = demo_mode
    st.session_state["step"] = "name"
    st.rerun()


# Render the dashboard styling to match the blue-and-white landing page.
def render_dashboard_css():
    st.markdown(
        """
        <style>
        :root {
            --blue: #2563eb;
            --blue-dark: #1d4ed8;
            --navy: #0f172a;
            --muted: #64748b;
            --border: #e2e8f0;
            --soft: #eff6ff;
        }
        html, body, .stApp {
            background: #ffffff;
            color: var(--navy);
            font-family: Inter, "Segoe UI", sans-serif;
        }
        #MainMenu, footer, header { visibility: hidden; }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stAppViewContainer"] { background: #ffffff; }
        [data-testid="stMainBlockContainer"] {
            max-width: 980px;
            padding-top: 26px;
            padding-bottom: 48px;
        }
        [data-testid="stChatMessage"] {
            border: 1px solid var(--border);
            border-radius: 12px;
            background: #ffffff;
            box-shadow: 0 7px 20px rgba(15,23,42,.045);
        }
        [data-testid="stChatMessageAvatar"] img {
            object-fit: cover;
            border: 2px solid #dbeafe;
        }
        [data-testid="stTextInput"] input,
        [data-testid="stTextArea"] textarea {
            border-color: #cbd5e1;
            border-radius: 9px;
            background: #ffffff;
            color: var(--navy);
        }
        [data-testid="stTextInput"] input:focus,
        [data-testid="stTextArea"] textarea:focus {
            border-color: var(--blue);
            box-shadow: 0 0 0 2px rgba(37,99,235,.13);
        }
        [data-testid="stButton"] button,
        [data-testid="stFormSubmitButton"] button {
            min-height: 42px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            background: #ffffff;
            color: #334155;
            font-weight: 700;
        }
        [data-testid="stButton"] button:hover,
        [data-testid="stFormSubmitButton"] button:hover {
            border-color: var(--blue);
            background: var(--soft);
            color: var(--blue-dark);
        }
        [data-testid="stButton"] button[kind="primary"],
        [data-testid="stFormSubmitButton"] button[kind="primary"] {
            border: 0;
            background: var(--blue);
            color: #ffffff;
        }
        [data-testid="stButton"] button[kind="primary"]:hover,
        [data-testid="stFormSubmitButton"] button[kind="primary"]:hover {
            background: var(--blue-dark);
            color: #ffffff;
        }
        .dashboard-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            min-height: 42px;
            color: var(--navy);
            font-size: 17px;
            font-weight: 750;
            letter-spacing: -.02em;
        }
        .dashboard-mark {
            width: 34px;
            height: 34px;
            display: grid;
            place-items: center;
            border-radius: 9px;
            background: var(--blue);
            color: #ffffff;
            box-shadow: 0 5px 14px rgba(37,99,235,.20);
        }
        .account-chip {
            display: flex;
            align-items: center;
            justify-content: flex-end;
            min-height: 42px;
            color: #475569;
            font-size: 13px;
            font-weight: 650;
        }
        .topbar-divider {
            height: 1px;
            margin: 14px 0 28px;
            background: var(--border);
        }
        .dashboard-title {
            color: var(--navy);
            font-size: 38px;
            line-height: 1.15;
            letter-spacing: -.035em;
            font-weight: 780;
        }
        .dashboard-subtitle {
            color: var(--muted);
            font-size: 16px;
            line-height: 1.65;
        }
        .typing-message {
            color: var(--muted);
            font-size: 14px;
            font-style: italic;
        }
        @media (max-width: 700px) {
            [data-testid="stMainBlockContainer"] {
                padding: 18px 12px 36px;
            }
            .dashboard-brand { font-size: 15px; }
            .account-chip { justify-content: flex-start; }
            .dashboard-title { font-size: 31px; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


# Show account controls in a clean top bar.
def show_start_over():
    account = st.session_state.get("auth_user")
    if isinstance(account, dict) and account.get("name"):
        account_name = account["name"]
    elif st.session_state.get("demo_mode"):
        account_name = "Demo account"
    else:
        account_name = "Interview session"

    columns = st.columns([4, 2, 1, 1])
    with columns[0]:
        st.markdown(
            '<div class="dashboard-brand">'
            '<span class="dashboard-mark">AI</span>'
            'AI Interviewer'
            "</div>",
            unsafe_allow_html=True,
        )
    with columns[1]:
        st.markdown(
            f'<div class="account-chip">{escape_html(account_name)}</div>',
            unsafe_allow_html=True,
        )
    with columns[2]:
        if st.button("Start over"):
            clear_session()
    with columns[3]:
        if st.button("Sign out"):
            st.session_state.pop("auth_user", None)
            st.session_state.pop("demo_mode", None)
            st.switch_page("pages/login.py")
    st.markdown('<div class="topbar-divider"></div>', unsafe_allow_html=True)


# Show a typed assistant message with Meghana's professional avatar.
def show_assistant_message(message, typing=True):
    if typing:
        placeholder = st.empty()
        with placeholder.container():
            with st.chat_message("assistant", avatar=MEGHANA_AVATAR):
                st.markdown(
                    '<span class="typing-message">Meghana is typing...</span>',
                    unsafe_allow_html=True,
                )
        time.sleep(1.4)
        placeholder.empty()

    st.chat_message("assistant", avatar=MEGHANA_AVATAR).write(
        f"**Meghana**\n\n{message}"
    )


# Show a friendly error only when it matches a documented message.
def show_error(error):
    message = str(error)
    known = (
        E1,
        E2,
        E3,
        E4,
        E5,
        E7,
        E8,
        E9,
        E10,
        E11,
        E12,
        E13,
        E14,
    )
    if message in known or message.startswith("A required API key is missing"):
        st.error(message)
    else:
        st.error(UNKNOWN_ERROR)


# Initialize the app state once for a fresh browser session.
def initialize_session():
    if "step" not in st.session_state:
        st.session_state["step"] = "name"
        st.session_state["chat"] = []


# Draw the saved assistant and user chat bubbles.
def show_chat():
    for item in st.session_state["chat"]:
        if item["who"] == "assistant":
            show_assistant_message(item["text"])
        else:
            st.chat_message("user").write(item["text"])


# Show the welcome screen and collect the user's name.
def show_name_screen():
    st.markdown('<div class="dashboard-title">AI Interviewer</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="dashboard-subtitle">'
        "Practise a real interview with an AI video interviewer. "
        "It takes about 5 minutes."
        "</div>",
        unsafe_allow_html=True,
    )

    # Check usage only once for this browser session.
    if "minutes_left" not in st.session_state:
        st.caption("Checking free avatar minutes...")
        try:
            st.session_state["minutes_left"] = avatar.get_minutes_left()
        except Exception:
            st.session_state["minutes_left"] = None

    minutes = st.session_state["minutes_left"]
    if minutes is None:
        st.write("Free avatar minutes left this month: unknown")
    else:
        st.write(f"Free avatar minutes left this month: {minutes}")
        if minutes < 2:
            st.warning(E9)

    show_chat()
    show_assistant_message("Hi! What's your name?")
    name = st.chat_input("Type your name and press Enter")
    if name is None:
        return
    if not name.strip():
        st.error(E1)
        return

    name = clean_one_line(name, 40)
    st.session_state["name"] = name
    st.session_state["chat"].append({"who": "user", "text": name})
    st.session_state["step"] = "role"
    st.rerun()


# Show the role screen and collect the desired job role.
def show_role_screen():
    show_chat()
    name = st.session_state["name"]
    show_assistant_message(
        f"Nice to meet you, {name}! Which role are you applying for?"
    )
    st.caption("For example: AI Engineer, Software Developer")
    role = st.chat_input("Type the role, for example AI Engineer")
    if role is None:
        return
    if not role.strip():
        st.error(E2)
        return

    role = clean_one_line(role, 60)
    st.session_state["role"] = role
    st.session_state["chat"].append({"who": "user", "text": role})
    st.session_state["step"] = "resume"
    st.rerun()


# Repeat only the question-writing step after a question error.
def retry_questions():
    try:
        with st.spinner("Writing your interview questions..."):
            questions = ai_helpers.make_questions(
                st.session_state["role"], st.session_state["resume_text"]
            )
        st.session_state["questions"] = questions
        st.session_state["chat"].append(
            {
                "who": "assistant",
                "text": f"Your 3 questions are ready, {st.session_state['name']}.",
            }
        )
        st.session_state["step"] = "choose"
        st.rerun()
    except Exception as error:
        show_error(error)


# Show the resume upload screen and create the interview questions.
def show_resume_screen():
    show_chat()
    show_assistant_message(
        "Great. Please upload your resume as a PDF."
    )
    uploaded_file = st.file_uploader(
        "Upload your resume (PDF only, up to 5 MB)",
        type=["pdf"],
    )
    if st.button("Continue", disabled=uploaded_file is None):
        process_resume(uploaded_file)
    st.caption(
        "Your resume text is sent to an AI service to write your questions. "
        "This app does not store it anywhere."
    )

    # A question retry uses saved resume text and does not read the PDF again.
    if st.session_state.get("questions_retry"):
        if st.button("Try again"):
            retry_questions()
            return
        st.error(E7)


# Read the PDF and write questions when the Continue button is clicked.
def process_resume(uploaded_file):
    try:
        with st.spinner("Reading your resume..."):
            resume_text = read_resume(uploaded_file)
        st.session_state["resume_text"] = resume_text
    except Exception as error:
        show_error(error)
        return

    try:
        with st.spinner("Writing your interview questions..."):
            questions = ai_helpers.make_questions(
                st.session_state["role"], resume_text
            )
        st.session_state["questions"] = questions
        st.session_state["chat"].append(
            {
                "who": "assistant",
                "text": f"Your 3 questions are ready, {st.session_state['name']}.",
            }
        )
        st.session_state["step"] = "choose"
        st.rerun()
    except Exception as error:
        if str(error) == E7:
            st.session_state["questions_retry"] = True
        else:
            show_error(error)


# Show the video or text mode choice.
def show_choose_screen():
    show_chat()
    show_assistant_message("How would you like to take the interview?")

    video_col, text_col = st.columns(2)
    minutes = st.session_state["minutes_left"]
    video_disabled = isinstance(minutes, (int, float)) and minutes < 2
    with video_col:
        if st.button("Start video interview", disabled=video_disabled):
            start_video()
        st.caption(
            "Uses up to 2 free avatar minutes. Allow your microphone when "
            "the browser asks."
        )
        if video_disabled:
            st.warning(E9)

    with text_col:
        if st.button("Use text mode"):
            st.session_state["mode"] = "text"
            st.session_state["step"] = "text"
            st.rerun()
        st.caption("Same 3 questions, but you type your answers.")


# Create the Beyond Presence interviewer for video mode.
def start_video():
    try:
        with st.spinner("Getting your video interviewer ready..."):
            agent_id = avatar.create_interviewer(
                st.session_state["name"],
                st.session_state["role"],
                st.session_state["questions"],
            )
        st.session_state["agent_id"] = agent_id
        st.session_state["mode"] = "video"
        st.session_state["step"] = "video"
        st.rerun()
    except Exception as error:
        show_error(error)


# Show the embedded video interviewer.
def show_video_screen():
    st.header(f"Your interview, {st.session_state['name']}")
    st.write(
        "Allow your microphone when your browser asks. The interviewer will "
        "greet you and ask 3 short questions, one at a time. Speak your answer, "
        "then wait for the next question. The interview lasts about 90 seconds "
        "and ends by itself after at most 2 minutes."
    )
    agent_id = st.session_state["agent_id"]
    html(
        f'<iframe src="https://bey.chat/{agent_id}" '
        'allow="camera; microphone; fullscreen" allowfullscreen '
        'style="width:100%; height:600px; border:none; '
        'border-radius:12px;"></iframe>',
        height=620,
    )
    st.link_button(
        "Video not showing? Open it in a new tab",
        f"https://bey.chat/{agent_id}",
    )
    if st.button("I finished the interview"):
        st.session_state["step"] = "scoring"
        st.rerun()


# Show the three text questions and collect typed answers.
def show_text_screen():
    st.header(f"Text interview for {st.session_state['role']}")
    st.write("Answer each question in a few sentences.")
    answers = []
    for index, question in enumerate(st.session_state["questions"], 1):
        st.markdown(f"**Question {index} of 3: {question}**")
        answers.append(
            st.text_area(
                f"Answer {index}",
                key=f"answer_{index}",
                height=150,
                label_visibility="hidden",
                placeholder="Type your answer here",
            )
        )

    if st.button("Submit my answers"):
        if not any(answer.strip() for answer in answers):
            st.error(E14)
            return
        st.session_state["answers"] = answers
        st.session_state["step"] = "scoring"
        st.rerun()


# Format typed answers for the scoring prompt.
def format_text_answers(questions, answers):
    lines = []
    for index, (question, answer) in enumerate(zip(questions, answers), 1):
        lines.append(f"Question {index}: {question}")
        lines.append(f"Answer {index}: {answer}")
    return "\n".join(lines)


# Collect a video transcript or use typed answers, then score the interview.
def show_scoring_screen():
    if st.session_state["mode"] == "video":
        try:
            with st.spinner("Collecting what was said in your interview..."):
                conversation_text = avatar.get_conversation_text(
                    st.session_state["agent_id"]
                )
            st.session_state["conversation_text"] = conversation_text
        except Exception as error:
            show_error(error)
            message = str(error)
            if message == E13:
                if st.button("Try the video interview again"):
                    st.session_state["step"] = "choose"
                    st.rerun()
            else:
                if st.button("Try again"):
                    st.rerun()
            if st.button("Use text mode"):
                st.session_state["mode"] = "text"
                st.session_state["step"] = "text"
                st.rerun()
            return
    else:
        conversation_text = format_text_answers(
            st.session_state["questions"], st.session_state["answers"]
        )

    try:
        with st.spinner("Scoring your answers..."):
            result = ai_helpers.score_interview(
                st.session_state["role"],
                st.session_state["resume_text"],
                st.session_state["questions"],
                conversation_text,
            )
        st.session_state["result"] = result
        st.session_state["step"] = "scorecard"
        st.rerun()
    except Exception as error:
        show_error(error)
        if st.button("Try again"):
            st.rerun()


# Show the scorecard and let the user start another interview.
def show_scorecard_screen():
    result = st.session_state["result"]
    st.title("Your interview scorecard")
    st.write(
        f"{st.session_state['name']} · {st.session_state['role']}"
    )

    score_col, fit_col = st.columns(2)
    with score_col:
        st.metric("Interview score", f"{result['interview_score']} / 100")
    with fit_col:
        st.metric(
            "Resume fit for this role",
            f"{result['resume_fit_percent']}%",
        )

    st.header("How you did, question by question")
    for index, answer in enumerate(result["answers"], 1):
        title = (
            f"Q{index}: {answer['question']}  ·  "
            f"{answer['score']}/10"
        )
        with st.expander(title):
            st.write("What you said:")
            st.write(answer["summary"])
            st.write("What was missing:")
            if answer["missing"]:
                for item in answer["missing"]:
                    st.write(f"- {item}")
            else:
                st.write("Nothing important was missing.")

    st.header("Skills missing from your resume")
    for skill in result["missing_skills"]:
        st.write(f"- {skill}")

    st.header("One project to add to your resume")
    st.info(result["project_idea"])

    if st.button("Start a new interview"):
        clear_session()


# Dispatch to the one screen selected by the session step.
def main():
    st.set_page_config(
        page_title="AI Interviewer",
        layout="wide",
        initial_sidebar_state="collapsed",
    )
    render_dashboard_css()
    initialize_session()
    show_start_over()
    step = st.session_state["step"]
    if step == "name":
        show_name_screen()
    elif step == "role":
        show_role_screen()
    elif step == "resume":
        show_resume_screen()
    elif step == "choose":
        show_choose_screen()
    elif step == "video":
        show_video_screen()
    elif step == "text":
        show_text_screen()
    elif step == "scoring":
        show_scoring_screen()
    elif step == "scorecard":
        show_scorecard_screen()


if __name__ == "__main__":
    render_landing()
