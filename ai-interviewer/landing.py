"""Premium landing page for the AI Interviewer Streamlit app."""

import streamlit as st


def render_landing():
    """Render the landing page and link to the existing interview app."""
    st.set_page_config(
        page_title="AI Interviewer",
        page_icon="AI",
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    st.html(
        """
        <style>
        :root {
            --blue: #2563eb;
            --blue-dark: #1d4ed8;
            --navy: #0f172a;
            --text: #334155;
            --muted: #64748b;
            --border: #e2e8f0;
            --soft: #eff6ff;
            --soft-blue: #dbeafe;
        }
        html { scroll-behavior: smooth; }
        body, .stApp {
            background: #ffffff;
            color: var(--navy);
            font-family: Inter, "Segoe UI", sans-serif;
        }
        #MainMenu, footer, header { visibility: hidden; }
        [data-testid="stSidebar"] { display: none; }
        [data-testid="stAppViewContainer"] {
            background: #ffffff;
        }
        [data-testid="stMainBlockContainer"] {
            max-width: 100%;
            padding: 0;
        }
        [data-testid="stVerticalBlock"] {
            gap: 0;
        }
        .landing {
            width: 100%;
            overflow: hidden;
            background: #ffffff;
            color: var(--navy);
        }
        .landing * { box-sizing: border-box; }
        .landing a { text-decoration: none; }
        .container {
            max-width: 1180px;
            margin: 0 auto;
            padding-left: 28px;
            padding-right: 28px;
        }
        .nav-shell {
            position: sticky;
            top: 0;
            z-index: 20;
            background: rgba(255,255,255,.94);
            border-bottom: 1px solid rgba(226,232,240,.75);
            backdrop-filter: blur(14px);
        }
        .nav {
            height: 76px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 24px;
        }
        .brand {
            display: flex;
            align-items: center;
            gap: 11px;
            color: var(--navy);
            font-size: 18px;
            font-weight: 750;
            letter-spacing: -.02em;
            white-space: nowrap;
        }
        .brand-mark {
            width: 34px;
            height: 34px;
            display: grid;
            place-items: center;
            background: var(--blue);
            border-radius: 9px;
            color: #fff;
            box-shadow: 0 5px 14px rgba(37,99,235,.22);
        }
        .nav-links {
            display: flex;
            align-items: center;
            gap: 32px;
        }
        .nav-links a {
            color: #475569;
            font-size: 14px;
            font-weight: 600;
            transition: color .2s ease;
        }
        .nav-links a:hover { color: var(--blue); }
        .nav-actions {
            display: flex;
            align-items: center;
            gap: 10px;
        }
        .btn {
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
            min-height: 46px;
            padding: 0 20px;
            border-radius: 9px;
            font-size: 14px;
            font-weight: 700;
            transition: transform .2s ease, box-shadow .2s ease, background .2s ease;
        }
        .btn:hover { transform: translateY(-1px); }
        .btn-primary {
            color: #fff;
            background: var(--blue);
            box-shadow: 0 7px 18px rgba(37,99,235,.20);
        }
        .btn-primary:hover {
            background: var(--blue-dark);
            box-shadow: 0 9px 22px rgba(37,99,235,.25);
        }
        .btn-secondary {
            color: #334155;
            background: #fff;
            border: 1px solid #cbd5e1;
        }
        .btn-secondary:hover {
            border-color: #94a3b8;
            background: #f8fafc;
        }
        .hero {
            padding: 92px 0 88px;
            background:
                linear-gradient(180deg, #ffffff 0%, #ffffff 72%, #f8fbff 100%);
        }
        .hero-grid {
            display: grid;
            grid-template-columns: 1fr 1.05fr;
            align-items: center;
            gap: 72px;
        }
        .eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 7px 11px;
            margin-bottom: 22px;
            border: 1px solid #bfdbfe;
            border-radius: 999px;
            background: var(--soft);
            color: #1d4ed8;
            font-size: 11px;
            font-weight: 800;
            letter-spacing: .09em;
        }
        .eyebrow-dot {
            width: 6px;
            height: 6px;
            border-radius: 50%;
            background: var(--blue);
        }
        h1 {
            max-width: 620px;
            margin: 0;
            color: var(--navy);
            font-size: clamp(43px, 5vw, 68px);
            line-height: 1.05;
            letter-spacing: -.045em;
            font-weight: 780;
        }
        h1 span { color: var(--blue); }
        .hero-copy {
            max-width: 590px;
            margin: 24px 0 30px;
            color: var(--muted);
            font-size: 18px;
            line-height: 1.72;
        }
        .hero-actions {
            display: flex;
            flex-wrap: wrap;
            gap: 12px;
        }
        .trust-list {
            display: flex;
            flex-wrap: wrap;
            gap: 19px;
            margin-top: 27px;
            color: #475569;
            font-size: 12px;
            font-weight: 650;
        }
        .trust-list span {
            display: inline-flex;
            align-items: center;
            gap: 7px;
        }
        .check {
            width: 16px;
            height: 16px;
            display: grid;
            place-items: center;
            border-radius: 50%;
            background: #dbeafe;
            color: #2563eb;
            font-size: 10px;
        }
        .preview-shell {
            position: relative;
            padding: 12px;
            border: 1px solid #dbe5f2;
            border-radius: 18px;
            background: #f8fafc;
            box-shadow: 0 28px 70px rgba(15,23,42,.13);
        }
        .preview {
            overflow: hidden;
            border: 1px solid #dbe4ef;
            border-radius: 12px;
            background: #fff;
        }
        .preview-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 13px 16px;
            border-bottom: 1px solid #e2e8f0;
            background: #fff;
        }
        .window-dots { display: flex; gap: 5px; }
        .window-dots i {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #cbd5e1;
        }
        .preview-title {
            color: #334155;
            font-size: 11px;
            font-weight: 700;
        }
        .preview-status {
            display: flex;
            align-items: center;
            gap: 6px;
            color: #475569;
            font-size: 10px;
        }
        .live-dot {
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #22c55e;
        }
        .preview-body {
            display: grid;
            grid-template-columns: 1.15fr .85fr;
            min-height: 360px;
        }
        .avatar-panel {
            display: grid;
            place-items: center;
            padding: 28px;
            background: #eef4fb;
        }
        .avatar-card {
            width: 100%;
            max-width: 270px;
            text-align: center;
        }
        .avatar-face {
            width: 112px;
            height: 112px;
            display: grid;
            place-items: center;
            margin: 0 auto 16px;
            border: 7px solid #fff;
            border-radius: 50%;
            background: linear-gradient(145deg,#bfdbfe,#60a5fa);
            box-shadow: 0 12px 30px rgba(37,99,235,.18);
        }
        .avatar-face svg { width: 62px; height: 62px; }
        .avatar-name {
            color: #0f172a;
            font-size: 14px;
            font-weight: 750;
        }
        .avatar-role {
            margin-top: 4px;
            color: #64748b;
            font-size: 10px;
        }
        .mode-pills {
            display: flex;
            justify-content: center;
            gap: 7px;
            margin-top: 16px;
        }
        .mode-pills span {
            padding: 5px 8px;
            border: 1px solid #dbeafe;
            border-radius: 6px;
            background: #fff;
            color: #475569;
            font-size: 9px;
            font-weight: 700;
        }
        .interview-panel {
            display: flex;
            flex-direction: column;
            padding: 23px;
            border-left: 1px solid #e2e8f0;
        }
        .session-meta {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            padding-bottom: 15px;
            border-bottom: 1px solid #e2e8f0;
        }
        .session-meta strong {
            display: block;
            color: #0f172a;
            font-size: 11px;
        }
        .session-meta small {
            color: #64748b;
            font-size: 9px;
        }
        .timer {
            padding: 6px 9px;
            border-radius: 6px;
            background: #eff6ff;
            color: #2563eb;
            font-size: 11px;
            font-weight: 800;
        }
        .question-label {
            margin: 18px 0 8px;
            color: #2563eb;
            font-size: 9px;
            font-weight: 800;
            letter-spacing: .07em;
            text-transform: uppercase;
        }
        .question {
            color: #0f172a;
            font-size: 14px;
            line-height: 1.45;
            font-weight: 730;
        }
        .answer-line {
            height: 58px;
            margin-top: 16px;
            padding: 10px;
            border: 1px solid #e2e8f0;
            border-radius: 8px;
            background: #f8fafc;
            color: #94a3b8;
            font-size: 9px;
        }
        .wave {
            display: flex;
            align-items: flex-end;
            gap: 3px;
            height: 20px;
            margin-top: auto;
        }
        .wave i {
            width: 3px;
            border-radius: 3px;
            background: #60a5fa;
        }
        .wave i:nth-child(1){height:7px}.wave i:nth-child(2){height:13px}
        .wave i:nth-child(3){height:19px}.wave i:nth-child(4){height:11px}
        .wave i:nth-child(5){height:16px}.wave i:nth-child(6){height:8px}
        .value-strip {
            border-top: 1px solid #e2e8f0;
            border-bottom: 1px solid #e2e8f0;
            background: #f8fbff;
        }
        .value-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
        }
        .value-item {
            display: flex;
            align-items: center;
            gap: 12px;
            min-height: 94px;
            padding: 20px 24px;
            border-right: 1px solid #e2e8f0;
            color: #334155;
            font-size: 13px;
            font-weight: 730;
        }
        .value-item:first-child { border-left: 1px solid #e2e8f0; }
        .icon-box {
            width: 38px;
            height: 38px;
            flex: 0 0 auto;
            display: grid;
            place-items: center;
            border: 1px solid #bfdbfe;
            border-radius: 9px;
            background: #fff;
            color: #2563eb;
        }
        .icon-box svg { width: 19px; height: 19px; }
        .section { padding: 104px 0; }
        .section-soft { background: #f8fafc; }
        .section-heading {
            max-width: 670px;
            margin: 0 auto 54px;
            text-align: center;
        }
        .section-heading h2,
        .split-copy h2 {
            margin: 0;
            color: var(--navy);
            font-size: clamp(34px,4vw,46px);
            line-height: 1.15;
            letter-spacing: -.035em;
        }
        .section-heading p,
        .split-copy > p {
            margin: 17px 0 0;
            color: var(--muted);
            font-size: 17px;
            line-height: 1.65;
        }
        .feature-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 18px;
        }
        .feature-card {
            padding: 27px;
            border: 1px solid var(--border);
            border-radius: 12px;
            background: #fff;
            box-shadow: 0 8px 24px rgba(15,23,42,.045);
            transition: transform .25s ease, box-shadow .25s ease;
        }
        .feature-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 16px 34px rgba(15,23,42,.08);
        }
        .feature-card h3 {
            margin: 20px 0 10px;
            color: var(--navy);
            font-size: 16px;
            letter-spacing: -.01em;
        }
        .feature-card p {
            margin: 0;
            color: var(--muted);
            font-size: 14px;
            line-height: 1.65;
        }
        .steps {
            position: relative;
            display: grid;
            grid-template-columns: repeat(3,1fr);
            gap: 38px;
        }
        .steps::before {
            content: "";
            position: absolute;
            top: 30px;
            left: 16%;
            right: 16%;
            height: 1px;
            background: #dbeafe;
        }
        .step {
            position: relative;
            z-index: 1;
            text-align: center;
        }
        .step-number {
            width: 60px;
            height: 60px;
            display: grid;
            place-items: center;
            margin: 0 auto 21px;
            border: 8px solid #fff;
            border-radius: 50%;
            background: var(--blue);
            color: #fff;
            box-shadow: 0 0 0 1px #bfdbfe;
            font-size: 13px;
            font-weight: 800;
        }
        .step h3 {
            margin: 0 0 10px;
            color: var(--navy);
            font-size: 17px;
        }
        .step p {
            max-width: 310px;
            margin: 0 auto;
            color: var(--muted);
            font-size: 14px;
            line-height: 1.65;
        }
        .score-section {
            background: #f8fbff;
        }
        .split {
            display: grid;
            grid-template-columns: .82fr 1.18fr;
            align-items: center;
            gap: 72px;
        }
        .split-copy .eyebrow { margin-bottom: 18px; }
        .split-copy > p { margin-bottom: 26px; }
        .copy-list {
            display: grid;
            gap: 14px;
        }
        .copy-list div {
            display: flex;
            align-items: flex-start;
            gap: 11px;
            color: #475569;
            font-size: 14px;
            line-height: 1.55;
        }
        .copy-list .check { margin-top: 2px; }
        .scorecard {
            padding: 24px;
            border: 1px solid #dbe4ef;
            border-radius: 16px;
            background: #fff;
            box-shadow: 0 25px 60px rgba(15,23,42,.11);
        }
        .score-head {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 19px;
        }
        .score-head strong {
            color: #0f172a;
            font-size: 14px;
        }
        .sample-pill {
            padding: 5px 8px;
            border-radius: 5px;
            background: #eff6ff;
            color: #2563eb;
            font-size: 9px;
            font-weight: 800;
            text-transform: uppercase;
            letter-spacing: .06em;
        }
        .score-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 12px;
        }
        .score-stat {
            display: flex;
            align-items: center;
            gap: 14px;
            padding: 16px;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            background: #f8fafc;
        }
        .progress-ring {
            width: 55px;
            height: 55px;
            display: grid;
            place-items: center;
            border-radius: 50%;
            background: conic-gradient(#2563eb 78%, #dbeafe 0);
        }
        .progress-ring::after {
            content: "78";
            width: 43px;
            height: 43px;
            display: grid;
            place-items: center;
            border-radius: 50%;
            background: #fff;
            color: #0f172a;
            font-size: 12px;
            font-weight: 800;
        }
        .score-stat small {
            display: block;
            color: #64748b;
            font-size: 9px;
        }
        .score-stat strong {
            display: block;
            margin-top: 4px;
            color: #0f172a;
            font-size: 17px;
        }
        .score-detail {
            display: grid;
            grid-template-columns: 1.15fr .85fr;
            gap: 12px;
            margin-top: 12px;
        }
        .dashboard-card {
            padding: 16px;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
        }
        .dashboard-card h4 {
            margin: 0 0 12px;
            color: #0f172a;
            font-size: 11px;
        }
        .answer-row {
            padding: 10px 0;
            border-top: 1px solid #edf2f7;
        }
        .answer-row:first-of-type { border-top: 0; }
        .answer-row strong {
            display: block;
            color: #334155;
            font-size: 10px;
            line-height: 1.4;
        }
        .answer-row span {
            color: #64748b;
            font-size: 9px;
            line-height: 1.45;
        }
        .skill-tags {
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
        }
        .skill-tags span {
            padding: 6px 8px;
            border: 1px solid #bfdbfe;
            border-radius: 6px;
            background: #eff6ff;
            color: #1d4ed8;
            font-size: 9px;
            font-weight: 700;
        }
        .project-note {
            margin-top: 13px;
            padding: 11px;
            border-left: 3px solid #2563eb;
            border-radius: 5px;
            background: #eff6ff;
            color: #475569;
            font-size: 9px;
            line-height: 1.5;
        }
        .why-grid {
            display: grid;
            grid-template-columns: repeat(2,1fr);
            gap: 0 70px;
        }
        .why-item {
            display: grid;
            grid-template-columns: 44px 1fr;
            gap: 17px;
            padding: 28px 0;
            border-bottom: 1px solid #e2e8f0;
        }
        .why-item h3 {
            margin: 0 0 7px;
            color: #0f172a;
            font-size: 16px;
        }
        .why-item p {
            margin: 0;
            color: #64748b;
            font-size: 14px;
            line-height: 1.65;
        }
        .cta-section {
            padding: 82px 0;
            background: #0f172a;
        }
        .cta {
            max-width: 760px;
            margin: 0 auto;
            text-align: center;
        }
        .cta h2 {
            margin: 0;
            color: #fff;
            font-size: clamp(34px,4vw,48px);
            line-height: 1.15;
            letter-spacing: -.035em;
        }
        .cta p {
            margin: 18px auto 28px;
            color: #cbd5e1;
            font-size: 16px;
            line-height: 1.65;
        }
        .cta .btn-primary {
            background: #fff;
            color: #0f172a;
            box-shadow: none;
        }
        .cta .btn-primary:hover { background: #eff6ff; }
        .cta-small {
            margin-top: 16px;
            color: #94a3b8;
            font-size: 12px;
        }
        .footer {
            padding: 58px 0 28px;
            background: #fff;
        }
        .footer-top {
            display: flex;
            justify-content: space-between;
            gap: 40px;
            padding-bottom: 40px;
        }
        .footer-brand {
            max-width: 370px;
        }
        .footer-brand p {
            margin: 15px 0 0;
            color: #64748b;
            font-size: 13px;
            line-height: 1.65;
        }
        .footer-links {
            display: flex;
            align-items: flex-start;
            gap: 28px;
            padding-top: 8px;
        }
        .footer-links a {
            color: #475569;
            font-size: 13px;
            font-weight: 650;
        }
        .footer-links a:hover { color: #2563eb; }
        .footer-bottom {
            padding-top: 25px;
            border-top: 1px solid #e2e8f0;
            color: #94a3b8;
            font-size: 12px;
        }
        @media (max-width: 980px) {
            .nav-links { display: none; }
            .hero { padding-top: 70px; }
            .hero-grid,
            .split {
                grid-template-columns: 1fr;
                gap: 52px;
            }
            .hero-copy { max-width: 680px; }
            .feature-grid { grid-template-columns: repeat(2,1fr); }
            .value-grid { grid-template-columns: repeat(2,1fr); }
            .value-item:nth-child(2) { border-right: 0; }
            .value-item:nth-child(3),
            .value-item:nth-child(4) { border-top: 1px solid #e2e8f0; }
            .split-copy { max-width: 680px; }
        }
        @media (max-width: 700px) {
            .container { padding-left: 20px; padding-right: 20px; }
            .nav { height: 68px; }
            .nav-actions .btn {
                min-height: 40px;
                padding: 0 13px;
                font-size: 12px;
            }
            .hero { padding: 54px 0 62px; }
            h1 { font-size: 43px; }
            .hero-copy { font-size: 16px; }
            .hero-actions .btn { width: 100%; }
            .trust-list { display: grid; gap: 11px; }
            .preview-body { grid-template-columns: 1fr; }
            .avatar-panel { min-height: 290px; }
            .interview-panel { border-left: 0; border-top: 1px solid #e2e8f0; }
            .value-grid { grid-template-columns: 1fr; }
            .value-item,
            .value-item:first-child {
                border-left: 0;
                border-right: 0;
                border-top: 1px solid #e2e8f0;
            }
            .value-item:first-child { border-top: 0; }
            .section { padding: 76px 0; }
            .section-heading { margin-bottom: 38px; }
            .feature-grid,
            .why-grid { grid-template-columns: 1fr; }
            .steps {
                grid-template-columns: 1fr;
                gap: 36px;
            }
            .steps::before {
                top: 30px;
                bottom: 30px;
                left: 30px;
                right: auto;
                width: 1px;
                height: auto;
            }
            .step { display: grid; grid-template-columns: 60px 1fr; gap: 18px; text-align:left; }
            .step-number { margin: 0; }
            .step h3 { margin-top: 6px; }
            .step p { margin: 0; }
            .score-grid,
            .score-detail { grid-template-columns: 1fr; }
            .why-item { padding: 23px 0; }
            .cta-section { padding: 66px 0; }
            .footer-top { flex-direction: column; }
            .footer-links { flex-wrap: wrap; }
        }
        </style>

        <div class="landing" id="home">
            <div class="nav-shell">
                <div class="container nav">
                    <a class="brand" href="#home" aria-label="AI Interviewer home">
                        <span class="brand-mark">
                            <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 15a4 4 0 0 1-4 4H8l-5 3 1.7-5.1A8 8 0 1 1 21 15Z"/>
                                <path d="M8 12h.01M12 12h.01M16 12h.01"/>
                            </svg>
                        </span>
                        AI Interviewer
                    </a>
                    <nav class="nav-links" aria-label="Primary navigation">
                        <a href="#home">Home</a>
                        <a href="#features">Features</a>
                        <a href="#how-it-works">How It Works</a>
                        <a href="#why">Why AI Interviewer</a>
                    </nav>
                    <div class="nav-actions">
                        <a class="btn btn-secondary" href="./login" target="_blank" rel="noopener">Sign In</a>
                        <a class="btn btn-primary" href="./signup" target="_blank" rel="noopener">Sign Up</a>
                    </div>
                </div>
            </div>

            <section class="hero">
                <div class="container hero-grid">
                    <div>
                        <div class="eyebrow"><span class="eyebrow-dot"></span>AI-POWERED INTERVIEW PREPARATION</div>
                        <h1>Your Next Interview. <span>Your Best Performance.</span></h1>
                        <p class="hero-copy">Practice real-world interviews with an AI interviewer, discover your strengths and weaknesses, and get a personalized roadmap to land your dream job.</p>
                        <div class="hero-actions">
                            <a class="btn btn-primary" href="./login" target="_top">Start Your Interview →</a>
                            <a class="btn btn-secondary" href="#features">Explore Features</a>
                            <a class="btn btn-secondary" href="./interview?demo=true" target="_top">Try Demo →</a>
                        </div>
                        <div class="trust-list">
                            <span><i class="check">✓</i>5-Minute Mock Interviews</span>
                            <span><i class="check">✓</i>Resume-Based Questions</span>
                            <span><i class="check">✓</i>Personalized AI Feedback</span>
                        </div>
                    </div>
                    <div class="preview-shell" aria-label="AI Interviewer product preview">
                        <div class="preview">
                            <div class="preview-top">
                                <div class="window-dots"><i></i><i></i><i></i></div>
                                <span class="preview-title">AI Interviewer · Live Session</span>
                                <span class="preview-status"><i class="live-dot"></i>Ready</span>
                            </div>
                            <div class="preview-body">
                                <div class="avatar-panel">
                                    <div class="avatar-card">
                                        <div class="avatar-face">
                                            <svg viewBox="0 0 64 64" fill="none">
                                                <circle cx="32" cy="21" r="11" fill="#fff"/>
                                                <path d="M14 57c2-14 10-21 18-21s16 7 18 21" fill="#fff"/>
                                                <path d="M24 21c1 7 4 10 8 10s7-3 8-10" stroke="#2563eb" stroke-width="2"/>
                                            </svg>
                                        </div>
                                        <div class="avatar-name">AI Interviewer</div>
                                        <div class="avatar-role">Professional interview assistant</div>
                                        <div class="mode-pills"><span>VIDEO</span><span>TEXT</span></div>
                                    </div>
                                </div>
                                <div class="interview-panel">
                                    <div class="session-meta">
                                        <div><strong>Sarah · AI Engineer</strong><small>Interview session 01</small></div>
                                        <span class="timer">04:32</span>
                                    </div>
                                    <div class="question-label">Question 1 of 3</div>
                                    <div class="question">Tell me about a project where you applied machine learning to solve a real problem.</div>
                                    <div class="answer-line">Your response is being captured...</div>
                                    <div class="wave"><i></i><i></i><i></i><i></i><i></i><i></i></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <section class="value-strip" aria-label="Product value propositions">
                <div class="container value-grid">
                    <div class="value-item"><span class="icon-box">↗</span>Resume-Aware Interviews</div>
                    <div class="value-item"><span class="icon-box">◉</span>Real-Time AI Interaction</div>
                    <div class="value-item"><span class="icon-box">✓</span>Detailed Answer Analysis</div>
                    <div class="value-item"><span class="icon-box">⌁</span>Personalized Career Guidance</div>
                </div>
            </section>

            <section class="section" id="features">
                <div class="container">
                    <div class="section-heading">
                        <h2>Everything You Need to Interview Better.</h2>
                        <p>More than just practice. Get actionable insights that help you become a stronger candidate.</p>
                    </div>
                    <div class="feature-grid">
                        <article class="feature-card">
                            <span class="icon-box">◎</span>
                            <h3>AI-Powered Mock Interviews</h3>
                            <p>Experience realistic interview conversations with an AI interviewer that helps you prepare for the questions that matter.</p>
                        </article>
                        <article class="feature-card">
                            <span class="icon-box">▣</span>
                            <h3>Video &amp; Text Interview Modes</h3>
                            <p>Choose how you practice. Build confidence through video-based conversations or sharpen your responses with text interviews.</p>
                        </article>
                        <article class="feature-card">
                            <span class="icon-box">▤</span>
                            <h3>Resume-Based Preparation</h3>
                            <p>Upload your resume and prepare for interviews with questions tailored to your background, experience, and target job role.</p>
                        </article>
                        <article class="feature-card">
                            <span class="icon-box">✦</span>
                            <h3>Personalized AI Feedback</h3>
                            <p>Understand what went well, identify weaknesses, discover missing skills, and receive practical recommendations to improve.</p>
                        </article>
                    </div>
                </div>
            </section>

            <section class="section section-soft" id="how-it-works">
                <div class="container">
                    <div class="section-heading">
                        <h2>From Preparation to Progress in 3 Simple Steps.</h2>
                        <p>Start practicing, understand your performance, and take the next step toward your career goals.</p>
                    </div>
                    <div class="steps">
                        <div class="step">
                            <div class="step-number">01</div>
                            <div><h3>Set Up Your Interview</h3><p>Enter your name, select your target job role, and upload your resume to personalize your interview experience.</p></div>
                        </div>
                        <div class="step">
                            <div class="step-number">02</div>
                            <div><h3>Meet Your AI Interviewer</h3><p>Choose video or text mode and complete a focused five-minute mock interview with your AI interviewer.</p></div>
                        </div>
                        <div class="step">
                            <div class="step-number">03</div>
                            <div><h3>Get Your Performance Report</h3><p>Review your overall score, question-by-question feedback, missing skills, and personalized project recommendation.</p></div>
                        </div>
                    </div>
                </div>
            </section>

            <section class="section score-section">
                <div class="container split">
                    <div class="split-copy">
                        <div class="eyebrow"><span class="eyebrow-dot"></span>PERFORMANCE SCORECARD</div>
                        <h2>Don't Just Practice. Understand Your Performance.</h2>
                        <p>Every interview ends with insights that help you identify exactly where you stand and what you need to improve.</p>
                        <div class="copy-list">
                            <div><i class="check">✓</i><span>See an overall interview score and resume fit.</span></div>
                            <div><i class="check">✓</i><span>Understand strengths and gaps for every answer.</span></div>
                            <div><i class="check">✓</i><span>Turn feedback into a practical next project.</span></div>
                        </div>
                    </div>
                    <div class="scorecard" aria-label="Sample interview scorecard preview">
                        <div class="score-head"><strong>Interview Performance</strong><span class="sample-pill">Sample Preview</span></div>
                        <div class="score-grid">
                            <div class="score-stat"><div class="progress-ring"></div><div><small>Overall Performance</small><strong>78 / 100</strong></div></div>
                            <div class="score-stat"><div class="icon-box">65%</div><div><small>Resume Fit</small><strong>Good match</strong></div></div>
                        </div>
                        <div class="score-detail">
                            <div class="dashboard-card">
                                <h4>Answer-by-Answer Feedback</h4>
                                <div class="answer-row"><strong>Q1 · Describe a machine learning project.</strong><span>Strong example and clear outcome. Add more detail on model trade-offs.</span></div>
                                <div class="answer-row"><strong>Q2 · Explain your system architecture.</strong><span>Good structure. Clarify how the system handles scaling.</span></div>
                            </div>
                            <div class="dashboard-card">
                                <h4>Missing Skills</h4>
                                <div class="skill-tags"><span>REST APIs</span><span>System Design</span><span>Database Optimization</span></div>
                                <div class="project-note"><strong>Recommended Project</strong><br>Build a REST API analytics dashboard with caching and database optimization.</div>
                            </div>
                        </div>
                    </div>
                </div>
            </section>

            <section class="section" id="why">
                <div class="container">
                    <div class="section-heading">
                        <h2>A Smarter Way to Prepare for Your Next Opportunity.</h2>
                    </div>
                    <div class="why-grid">
                        <div class="why-item"><span class="icon-box">◌</span><div><h3>Practice Without Pressure</h3><p>Improve your interview confidence in a comfortable environment.</p></div></div>
                        <div class="why-item"><span class="icon-box">≡</span><div><h3>Feedback That Matters</h3><p>Understand exactly what needs improvement instead of receiving generic advice.</p></div></div>
                        <div class="why-item"><span class="icon-box">⌕</span><div><h3>Know Your Skill Gaps</h3><p>Discover missing skills that could affect your interview performance.</p></div></div>
                        <div class="why-item"><span class="icon-box">↗</span><div><h3>Build What Comes Next</h3><p>Get a project recommendation that turns feedback into practical learning.</p></div></div>
                    </div>
                </div>
            </section>

            <section class="cta-section">
                <div class="container cta">
                    <h2>Your Next Opportunity Starts With Preparation.</h2>
                    <p>Take five minutes to understand your strengths, improve your answers, and get one step closer to your career goals.</p>
                    <a class="btn btn-primary" href="./login" target="_top">Start Your Free Mock Interview →</a>
                    <a class="btn btn-secondary" href="./interview?demo=true" target="_top">Try Demo →</a>
                    <div class="cta-small">Five minutes. Personalized feedback. A clearer path forward.</div>
                </div>
            </section>

            <footer class="footer">
                <div class="container">
                    <div class="footer-top">
                        <div class="footer-brand">
                            <a class="brand" href="#home">
                                <span class="brand-mark">AI</span>
                                AI Interviewer
                            </a>
                            <p>Helping students become interview-ready through personalized AI-powered practice.</p>
                        </div>
                        <nav class="footer-links" aria-label="Footer navigation">
                            <a href="#home">Home</a>
                            <a href="#features">Features</a>
                            <a href="#how-it-works">How It Works</a>
                            <a href="./login" target="_top">Dashboard</a>
                            <a href="./interview?demo=true" target="_top">Try Demo</a>
                        </nav>
                    </div>
                    <div class="footer-bottom">© 2026 AI Interviewer. All rights reserved.</div>
                </div>
            </footer>
        </div>
        """,
    )
