import os
import requests
import streamlit as st
from premium_loader import premium_loader
from datetime import datetime
from html import escape
from auth_ui import auth_guard, logout

API_URL = os.getenv(
    "API_URL", "http://127.0.0.1:8003"
).rstrip("/")

st.set_page_config(
    page_title="ClaimGuard AI",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.html("""
<style>

[data-testid="stToolbar"],
[data-testid="stToolbarActions"],
[data-testid="stDecoration"],
[data-testid="stStatusWidget"],
#MainMenu {
    display: none !important;
}


/* Disable Streamlit screen dimming during processing */
[data-stale="true"] {
    opacity: 1 !important;
    filter: none !important;
    transition: none !important;
}

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

.stApp {
    background: #080e1a;
    color: #f1f5f9;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.block-container {
    padding-top: 3rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: #0e1626;
    border-right: 1px solid #233047;
}

[data-testid="stSidebar"] .stRadio label {
    padding: 8px 0;
}

[data-testid="stMetric"] {
    background: #111d30;
    border: 1px solid #26364c;
    border-radius: 14px;
    padding: 22px;
}

[data-testid="stMetricValue"] {
    font-size: 25px !important;
}

[data-testid="stMetricValue"] > div {
    font-size: 25px !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: unset !important;
}

[data-testid="stMetricValue"] {
    font-weight: 700;
    color: #f8fafc;
}

.stButton > button {
    background: linear-gradient(110deg,#2563eb,#1d4ed8);
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 46px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #3b82f6;
    color: white;
}

.hero {
    background: linear-gradient(120deg,#142747,#101b30,#111827);
    border: 1px solid #294264;
    border-radius: 20px;
    padding: 35px;
    margin-bottom: 25px;
}

.eyebrow {
    color: #60a5fa;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
}

.hero-title {
    font-size: clamp(28px,4vw,44px);
    font-weight: 800;
    color: #f8fafc;
    margin: 12px 0;
}

.hero-description {
    color: #94a3b8;
    font-size: 15px;
    line-height: 1.7;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #f8fafc;
}

.section-label {
    color: #60a5fa;
    font-size: 11px;
    letter-spacing: 1.5px;
    font-weight: 700;
    margin: 20px 0 10px;
}

.agent-card {
    background: #111d30;
    border: 1px solid #26364c;
    border-radius: 14px;
    padding: 20px;
    margin-bottom: 12px;
    min-height: 155px;
}

.agent-icon {
    font-size: 27px;
    margin-bottom: 10px;
}

.agent-title {
    font-weight: 700;
    font-size: 15px;
    color: #f1f5f9;
}

.agent-description {
    color: #94a3b8;
    font-size: 12px;
    margin-top: 8px;
    line-height: 1.6;
}

.pipeline {
    display: flex;
    flex-wrap: wrap;
    gap: 12px;
    margin: 15px 0;
}

.pipeline-step {
    flex: 1;
    min-width: 110px;
    background: #111d30;
    border: 1px solid #26364c;
    padding: 18px 10px;
    border-radius: 12px;
    text-align: center;
    color: #cbd5e1;
    font-size: 13px;
}

[data-testid="stFileUploaderDropzone"] {
    background: #111d30;
    border: 1px dashed #3b82f6;
    border-radius: 14px;
    padding: 25px;
}

footer {
    visibility: hidden;
}

.stApp {background: radial-gradient(ellipse at 85% 0%,#14223c 0%,#090f1c 45%);}
.block-container {max-width:1180px;padding-top:3.2rem;}
[data-testid="stSidebar"] {background:#0c1422;border-right:1px solid #202d41;}
[data-testid="stSidebar"] .stRadio label {padding:10px 12px;border-radius:9px;margin:2px 0;}
[data-testid="stSidebar"] .stRadio label:hover {background:#192940;}
[data-testid="stSidebar"] .stRadio label:has(input:checked) {background:#1a3052;}
.hero {background:linear-gradient(120deg,#142744,#101a2c 75%);padding:32px;border-radius:18px;box-shadow:0 14px 40px #0002;}
.hero-title {font-weight:700;letter-spacing:-1.5px;}
.brand {font-size:23px;letter-spacing:-.8px;}
[data-testid="stMetric"],.agent-card {background:#101b2c;border-color:#23334a;box-shadow:0 8px 24px #0001;}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius:14px;}
.stTextArea textarea,.stTextInput input {background:#0b1423;}
.stButton > button {transition:background .2s,box-shadow .2s;}
.stButton > button:hover {box-shadow:0 4px 20px #2563eb44;}
[data-testid="stSidebar"] .stButton > button {background:#162337;border:1px solid #2b3b52;}
.cg-verdict {padding:15px 18px;border:1px solid var(--tone);border-radius:12px;background:#101b2c;color:var(--tone);font-weight:700;letter-spacing:.4px;margin:8px 0 18px;}
.cg-source {font-size:15px;font-weight:600;line-height:1.5;color:#e2e8f0;}
.cg-meta {font-size:12px;color:#9caec5;margin:8px 0;}
</style>
""")


auth_guard(API_URL)

# SESSION STATE

if "history" not in st.session_state:
    st.session_state.history = []


# API COMMUNICATION

def api_request(endpoint, **kwargs):

    try:
        response = requests.post(
            f"{API_URL}/{endpoint}",
            headers={"Authorization": f"Bearer {st.session_state.access_token}"},
            timeout=600,
            **kwargs
        )

        if response.ok:
            return response.json()

        if response.status_code == 401:
            st.session_state.clear()
            st.session_state.auth_notice = "Session expired. Please sign in again."
            st.rerun()

        if response.status_code == 429:
            st.warning("The service is busy or has reached its usage limit. Please try again later.")
        else:
            try:
                detail = response.json().get(
                    "detail", "Request failed"
                )
            except ValueError:
                detail = "Request failed"

            st.error("Unable to complete this request. Please try again.")

    except requests.exceptions.Timeout:
        st.error("Request timed out. Please try again.")

    except requests.exceptions.ConnectionError:
        st.error("The service is temporarily unavailable. Please try again.")

    except requests.exceptions.RequestException:
        st.error("Unable to complete the request.")

    return None


def backend_online():

    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )
        return response.ok

    except requests.exceptions.RequestException:
        return False


def hero(label, title, description):

    st.html(f"""
    <div class="hero">
        <div class="eyebrow">{label}</div>
        <div class="hero-title">{title}</div>
        <div class="hero-description">{description}</div>
    </div>
    """)


def pipeline():

    st.html("""
    <div class="pipeline">
        <div class="pipeline-step">01<br>Extract Claims</div>
        <div class="pipeline-step">02<br>Plan Research</div>
        <div class="pipeline-step">03<br>Collect Evidence</div>
        <div class="pipeline-step">04<br>Verify Sources</div>
        <div class="pipeline-step">05<br>Final Verdict</div>
    </div>
    """)


def show_verdict(result, report_key="current"):

    st.subheader("Investigation Report")

    st.write(result.get("claim", ""))

    verdicts = result.get(
        "final_verdicts", {}
    ).get("verdicts", [])

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Execution Time",
        f"{result.get('execution_time', 0)}s"
    )

    c2.metric(
        "Research Attempts",
        result.get("research_attempts", 0)
    )

    c3.metric("Claims Analyzed", len(verdicts))

    try:
        from pdf_report import generate_pdf
        pdf_data = generate_pdf(result)

        st.download_button(
            "Download Investigation Report (PDF)",
            data=pdf_data,
            file_name="ClaimGuardAI_Investigation_Report.pdf",
            mime="application/pdf",
            icon=":material/download:",
            on_click="ignore",
            key=f"pdf_report_{report_key}"
        )

    except Exception as error:
        print(f"PDF generation error: {error}")
        st.warning("PDF report could not be generated.")


    for index, item in enumerate(verdicts, 1):

        with st.container(border=True):

            st.caption(f"SUB-CLAIM {index:02d}")
            st.subheader(item.get("claim", ""))

            verdict = item.get(
                "verdict", "UNVERIFIED"
            )

            tones = {"SUPPORTED": "#6ee7b7", "FALSE": "#fca5a5",
                     "MISLEADING": "#fcd34d", "PARTIALLY_TRUE": "#fcd34d",
                     "UNVERIFIED": "#93c5fd"}
            tone = tones.get(verdict, "#93c5fd")
            label = escape(str(verdict).replace("_", " "))
            st.html(f'<div class="cg-verdict" style="--tone:{tone}">{label}</div>')

            st.markdown("**Evidence Analysis**")
            st.write(item.get("explanation", ""))

            citations = item.get("citations", [])

            st.markdown(
                f"**Source Citations ({len(citations)})**"
            )

            if not citations:
                st.caption("No reliable citations available.")

            for source in citations:

                with st.container(border=True):

                    title = escape(str(source.get("title", "Unknown Source")))
                    source_type = source.get("source_type")
                    url = source.get("url")
                    page = source.get("page")

                    is_document = source_type == "document"

                    if is_document:
                        st.caption("📄 DOCUMENT EVIDENCE")
                    else:
                        st.caption("🌐 WEB EVIDENCE")

                    st.html(f'<div class="cg-source">{title}</div>')

                    a, b = st.columns(2)

                    a.caption(
                        f"Credibility: {source.get('credibility', 'N/A')}"
                    )

                    b.caption(
                        f"Stance: {source.get('stance', 'N/A')}"
                    )

                    if is_document:

                        if isinstance(page, int) and page >= 0:
                            st.caption(f"Page: {page + 1}")

                        st.caption(
                            "Uploaded document — not independently verified."
                        )

                    elif isinstance(url, str) and url.startswith(
                        ("https://", "http://")
                    ):
                        st.link_button("View source ↗", url)







st.html("""
<style>
.stAppDeployButton,
[data-testid="stAppDeployButton"],
[data-testid="stToolbarActions"],
#MainMenu,
footer {
    display: none !important;
}

[data-testid="stSidebar"] .stButton button {
    justify-content: flex-start !important;
    padding-left: 16px !important;
}

[data-testid="stSidebar"] .stButton button > div {
    justify-content: flex-start !important;
    width: 100%;
}

[data-testid="stSidebar"] .stButton button p {
    text-align: left !important;
}
</style>
""")

# SIDEBAR

st.html("""
<style>
[data-testid="stSidebar"] {
    background: #0D1524 !important;
    border-right: 1px solid #1E293B;
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {
    gap: 0.45rem;
}

[data-testid="stSidebar"] .stButton button {
    width: 100%;
    min-height: 44px;
    background: transparent;
    border: 1px solid transparent;
    border-radius: 9px;
    color: #AEBED3;
    box-shadow: none;
    font-weight: 500;
    transition: all 0.18s ease;
    justify-content: flex-start;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: #18263B;
    border-color: #263C59;
    color: #F8FAFC;
}

[data-testid="stSidebar"] .stButton button[kind="primary"] {
    background: linear-gradient(90deg,#1D3558,#172840);
    border: 1px solid #29466D;
    color: #93C5FD;
    box-shadow: inset 3px 0 0 #60A5FA;
}

[data-testid="stSidebar"] .stButton button p {
    font-size: 14px;
    font-weight: 500;
}

[data-testid="stSidebar"] hr {
    border-color: #223047;
    margin: 14px 0;
}

.cg-nav-heading {
    font-size: 10px;
    letter-spacing: 1.8px;
    font-weight: 700;
    color: #8494AD;
    margin: 14px 0 8px;
}

.cg-sidebar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 8px 0 16px;
}

.cg-brand-icon {
    width: 43px;
    height: 43px;
    background: linear-gradient(145deg,#3B82F6,#1D4ED8);
    border-radius: 12px;
    display: flex;
    align-items: center;
    justify-content: center;
    box-shadow: 0 5px 20px rgba(37,99,235,0.25);
}

.cg-brand-name {
    color: #F8FAFC;
    font-size: 20px;
    font-weight: 800;
    letter-spacing: -0.7px;
}

.cg-brand-caption {
    color: #94A3B8;
    font-size: 10px;
    letter-spacing: 0.5px;
}

.cg-profile {
    display: flex;
    align-items: center;
    gap: 12px;
    padding: 12px;
    background: #111E30;
    border: 1px solid #24354D;
    border-radius: 12px;
    margin: 6px 0;
}

.cg-avatar {
    width: 38px;
    height: 38px;
    flex-shrink: 0;
    border-radius: 50%;
    background: #1D3558;
    color: #93C5FD;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
}

.cg-profile-name {
    color: #F8FAFC;
    font-size: 13px;
    font-weight: 600;
}

.cg-profile-email {
    color: #94A3B8;
    font-size: 10px;
    overflow-wrap: anywhere;
}
</style>
""")

from html import escape

PAGE_ROUTES = {
    "overview": "◈  Overview",
    "investigate": "⌕  Verify Claim",
    "knowledge-base": "▤  Knowledge Base",
    "history": "◷  History",
    "architecture": "⚙  AI Agents",
    "analytics": "▥  Evaluation",
    "about": "ⓘ  About"
}

current_route = st.query_params.get("page", "overview")

st.session_state.cg_active_page = PAGE_ROUTES.get(
    current_route, PAGE_ROUTES["overview"]
)


def navigate_to(target):
    st.session_state.cg_active_page = target

    for route, page_name in PAGE_ROUTES.items():
        if page_name == target:
            st.query_params["page"] = route
            break


with st.sidebar:

    st.html("""
    <div class="cg-sidebar-brand">
        <div class="cg-brand-icon">
            <svg width="25" height="25" viewBox="0 0 24 24"
                 fill="none" stroke="white" stroke-width="1.8"
                 stroke-linecap="round" stroke-linejoin="round">
                <path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11z"/>
                <path d="m9 12 2 2 4-4"/>
            </svg>
        </div>
        <div>
            <div class="cg-brand-name">ClaimGuard AI</div>
            <div class="cg-brand-caption">Evidence Intelligence</div>
        </div>
    </div>
    """)

    st.divider()

    groups = {
        "WORKSPACE": [
            ("Overview", "◈  Overview", ":material/dashboard:"),
            ("Investigate Claim", "⌕  Verify Claim", ":material/search:"),
            ("Knowledge Base", "▤  Knowledge Base", ":material/folder_open:"),
            ("Investigation History", "◷  History", ":material/history:")
        ],
        "INTELLIGENCE": [
            ("AI Architecture", "⚙  AI Agents", ":material/psychology:"),
            ("Analytics", "▥  Evaluation", ":material/analytics:"),
            ("About Platform", "ⓘ  About", ":material/info:")
        ]
    }

    for heading, items in groups.items():

        st.html(
            f'<div class="cg-nav-heading">{heading}</div>')

        for label, target, icon in items:

            st.button(
                label,
                icon=icon,
                key=f"cg_nav_{target}",
                type="primary" if (
                    st.session_state.cg_active_page == target
                ) else "secondary",
                use_container_width=True,
                on_click=navigate_to,
                args=(target,)
            )

    st.divider()

    user = st.session_state.get("user", {})
    name = escape(str(user.get("full_name") or "User"))
    email = escape(str(user.get("email") or ""))
    initial = escape(str(user.get("full_name") or "U")[0].upper())

    st.html(f"""
    <div class="cg-profile">
        <div class="cg-avatar">{initial}</div>
        <div style="min-width:0">
            <div class="cg-profile-name">{name}</div>
            <div class="cg-profile-email">{email}</div>
        </div>
    </div>
    """)

    if st.button(
        "Sign out",
        icon=":material/logout:",
        key="cg_signout",
        use_container_width=True
    ):
        logout()

page = st.session_state.cg_active_page


# OVERVIEW

if page == "◈  Overview":

    hero(
        "AI-POWERED EVIDENCE INTELLIGENCE",
        "Verify before you trust.",
        "Investigate factual claims using autonomous AI agents, "
        "live web research and intelligent document retrieval."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Core AI Agents", "7")
    c2.metric("Research Engine", "Agentic RAG")
    c3.metric("Evidence", "Web + Docs")
    c4.metric(
        "Session Investigations",
        len(st.session_state.history)
    )

    st.html(
        '<div class="section-label">INVESTIGATION PIPELINE</div>')

    pipeline()

    st.subheader("Platform Capabilities")

    a, b, c = st.columns(3)

    features = [
        (
            "🔍", "Intelligent Verification",
            "Investigate factual statements using "
            "multi-agent evidence analysis."
        ),
        (
            "🌐", "Live Web Intelligence",
            "Retrieve relevant sources through "
            "Tavily web research."
        ),
        (
            "📚", "Document Intelligence",
            "Retrieve relevant document evidence "
            "using vector embeddings and ChromaDB."
        )
    ]

    for column, feature in zip([a,b,c], features):

        icon, title, description = feature

        with column:
            st.html(f"""
            <div class="agent-card">
                <div class="agent-icon">{icon}</div>
                <div class="agent-title">{title}</div>
                <div class="agent-description">
                    {description}
                </div>
            </div>
            """)

    st.info(
        "Select Verify Claim from the sidebar "
        "to start an investigation."
    )


# CLAIM VERIFICATION

elif page == "⌕  Verify Claim":

    hero(
        "INVESTIGATION WORKSPACE",
        "Investigate with confidence.",
        "Submit a factual statement and investigate "
        "the evidence behind it."
    )

    with st.container(border=True):

        claim = st.text_area(
            "Factual Claim",
            placeholder="Enter a statement to investigate...",
            height=160,
            max_chars=5000
        )

        st.caption(
            "Search the web, compare evidence and assess the claim."
        )

        if st.button(
            "Investigate Claim →",
            use_container_width=True
        ):

            st.session_state.pop("verification", None)

            if len(claim.strip()) < 3:
                st.warning("Enter a valid factual claim.")

            else:

                loader = st.empty()

                loader.html("""
                <style>
                .cg-loader {
                    background: linear-gradient(145deg, #0B1120, #111C30);
                    border: 1px solid #263B59;
                    border-radius: 18px;
                    padding: 26px;
                    margin: 16px 0;
                    color: #F8FAFC;
                    box-shadow: 0 0 30px rgba(37,99,235,0.08);
                }
                .cg-header {
                    display: flex;
                    align-items: center;
                    gap: 15px;
                    margin-bottom: 22px;
                }
                .cg-orb {
                    width: 48px;
                    height: 48px;
                    flex-shrink: 0;
                    border-radius: 50%;
                    border: 3px solid #1E3A5F;
                    border-top-color: #38BDF8;
                    border-right-color: #818CF8;
                    animation: cg-spin 1.2s linear infinite;
                    box-shadow: 0 0 18px rgba(56,189,248,0.25);
                }
                .cg-title {
                    font-size: 21px;
                    font-weight: 700;
                    color: #F8FAFC;
                }
                .cg-subtitle {
                    color: #94A3B8;
                    font-size: 11px;
                    letter-spacing: 2px;
                    margin-top: 5px;
                }
                .cg-track {
                    height: 5px;
                    background: #1E293B;
                    border-radius: 20px;
                    overflow: hidden;
                    margin: 22px 0;
                }
                .cg-progress {
                    height: 100%;
                    width: 35%;
                    border-radius: 20px;
                    background: linear-gradient(
                        90deg,#2563EB,#38BDF8,#818CF8
                    );
                    animation: cg-slide 1.8s ease-in-out infinite;
                }
                .cg-grid {
                    display: grid;
                    grid-template-columns: repeat(2,minmax(0,1fr));
                    gap: 10px;
                }
                .cg-agent {
                    background: rgba(30,41,59,0.65);
                    border: 1px solid #26354A;
                    border-radius: 10px;
                    padding: 13px;
                    font-size: 13px;
                    color: #CBD5E1;
                }
                .cg-dot {
                    display: inline-block;
                    width: 7px;
                    height: 7px;
                    background: #38BDF8;
                    border-radius: 50%;
                    margin-right: 8px;
                    box-shadow: 0 0 8px #38BDF8;
                }
                .cg-footer {
                    margin-top: 22px;
                    padding-top: 16px;
                    border-top: 1px solid #26354A;
                    font-size: 12px;
                    color: #94A3B8;
                    animation: cg-pulse 2s ease-in-out infinite;
                }
                @keyframes cg-spin {
                    to { transform: rotate(360deg); }
                }
                @keyframes cg-slide {
                    from { transform: translateX(-100%); }
                    to { transform: translateX(300%); }
                }
                @keyframes cg-pulse {
                    0%,100% { opacity: 1; }
                    50% { opacity: 0.45; }
                }
                @media (max-width: 600px) {
                    .cg-grid { grid-template-columns: 1fr; }
                }
                @media (prefers-reduced-motion: reduce) {
                    .cg-orb,.cg-progress,.cg-footer {
                        animation: none;
                    }
                }
                </style>
                <div class="cg-loader">
                    <div class="cg-header">
                        <div class="cg-orb"></div>
                        <div>
                            <div class="cg-title">
                                AI Investigation in Progress
                            </div>
                            <div class="cg-subtitle">
                                CLAIMGUARD INTELLIGENCE ENGINE
                            </div>
                        </div>
                    </div>
                    <div class="cg-track">
                        <div class="cg-progress"></div>
                    </div>
                    <div class="cg-grid">
                        <div class="cg-agent"><span class="cg-dot"></span>Claim Extraction</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Research Planning</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Web Research</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Document RAG</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Evidence Verification</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Source Credibility</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Verdict Generation</div>
                        <div class="cg-agent"><span class="cg-dot"></span>Adaptive Research</div>
                    </div>
                    <div class="cg-footer">
                        Analyzing evidence and generating
                        reliable conclusions...
                    </div>
                </div>
                """)

                try:
                    result = api_request(
                        "verify",
                        json={"claim": claim.strip()}
                    )
                finally:
                    loader.empty()

                if result:

                    st.session_state.verification = result

                    st.session_state.history.insert(0, {
                        "timestamp": datetime.now().strftime(
                            "%d %b %Y, %H:%M"
                        ),
                        "result": result
                    })

    st.caption("Investigation workflow")
    pipeline()

    if st.session_state.get("verification"):
        show_verdict(st.session_state.verification)


# KNOWLEDGE BASE

elif page == "▤  Knowledge Base":

    hero(
        "DOCUMENT INTELLIGENCE",
        "Knowledge Base",
        "Upload reference documents for semantic "
        "retrieval and evidence analysis."
    )

    st.info(
        "Your personal knowledge base. "
        "Documents are indexed separately for your account."
    )

    st.caption(
        "Document excerpts may be processed by external AI services. "
        "Avoid uploading confidential information."
    )


    from html import escape
    import hashlib

    st.html("""
    <style>
    .cg-document {
        display: flex;
        align-items: center;
        gap: 16px;
        background: #111C2D;
        border: 1px solid #263B55;
        border-radius: 14px;
        padding: 20px;
        margin: 14px 0;
    }
    .cg-document-icon {
        width: 48px;
        height: 48px;
        flex-shrink: 0;
        border-radius: 12px;
        background: #1D3558;
        color: #93C5FD;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 700;
        font-size: 12px;
    }
    .cg-document-name {
        color: #F8FAFC;
        font-size: 15px;
        font-weight: 600;
        overflow-wrap: anywhere;
    }
    .cg-document-meta {
        color: #94A3B8;
        font-size: 12px;
        margin-top: 5px;
    }
    .cg-document-ready {
        color: #34D399;
        font-size: 12px;
        font-weight: 600;
        margin-left: auto;
        white-space: nowrap;
    }
    .cg-doc-loader {
        padding: 24px;
        background: #111C2D;
        border: 1px solid #294363;
        border-radius: 14px;
        margin: 15px 0;
    }
    .cg-doc-track {
        height: 4px;
        background: #24344B;
        border-radius: 10px;
        overflow: hidden;
        margin: 20px 0;
    }
    .cg-doc-progress {
        height: 100%;
        width: 35%;
        background: linear-gradient(
            90deg,#2563EB,#38BDF8,#818CF8
        );
        border-radius: 10px;
        animation: cg-doc-slide 1.8s ease-in-out infinite;
    }
    @keyframes cg-doc-slide {
        from { transform: translateX(-100%); }
        to { transform: translateX(300%); }
    }
    @media (prefers-reduced-motion: reduce) {
        .cg-doc-progress { animation: none; }
    }
    </style>
    """)

    uploaded = st.file_uploader(
        "Add a reference document",
        type=["pdf", "txt"],
        key="cg_document_upload"
    )

    st.caption("Supported formats: PDF and TXT · Up to 10 MB")

    if uploaded:

        file_bytes = uploaded.getvalue()
        file_type = escape(uploaded.name.split(".")[-1].upper())
        file_name = escape(uploaded.name)
        file_size = f"{uploaded.size / 1024:.2f} KB"

        document_key = hashlib.sha256(
            uploaded.name.encode() + file_bytes
        ).hexdigest()

        completed = st.session_state.setdefault(
            "cg_completed_documents", {}
        )

        already_added = document_key in completed

        st.html(f"""
        <div class="cg-document">
            <div class="cg-document-icon">{file_type}</div>
            <div style="flex:1;min-width:0">
                <div class="cg-document-name">{file_name}</div>
                <div class="cg-document-meta">
                    {file_type} · {file_size}
                </div>
            </div>
        </div>
        """)

        if st.button(
            "Document Added" if already_added
            else "Add to Knowledge Base",
            icon=":material/check_circle:" if already_added
            else ":material/add_circle:",
            type="primary",
            use_container_width=True,
            disabled=already_added,
            key="cg_add_document"
        ):

            if uploaded.size > 10 * 1024 * 1024:
                st.error("Please select a file smaller than 10 MB.")

            elif not file_bytes:
                st.error("This document is empty.")

            else:

                loader = st.empty()

                loader.html("""
                <div class="cg-doc-loader" role="status">
                    <div style="font-size:19px;font-weight:700;color:#F8FAFC">
                        Preparing your document
                    </div>
                    <div style="font-size:12px;color:#94A3B8;margin-top:8px">
                        DOCUMENT INTELLIGENCE
                    </div>
                    <div class="cg-doc-track">
                        <div class="cg-doc-progress"></div>
                    </div>
                    <div style="font-size:13px;color:#94A3B8">
                        Making your document available for future investigations...
                    </div>
                </div>
                """)

                try:
                    result = api_request(
                        "upload",
                        files={
                            "file": (
                                uploaded.name,
                                file_bytes,
                                uploaded.type
                            )
                        }
                    )
                finally:
                    loader.empty()

                if result:
                    completed[document_key] = result
                    st.rerun()

        if document_key in completed:

            st.html(f"""
            <div class="cg-document">
                <div class="cg-document-icon"
                     style="background:#123B32;color:#34D399">
                    &#10003;
                </div>
                <div style="flex:1;min-width:0">
                    <div class="cg-document-name">
                        Document ready
                    </div>
                    <div class="cg-document-meta">
                        {file_name} has been added to your knowledge base.
                    </div>
                </div>
                <div class="cg-document-ready">Ready</div>
            </div>
            """)

            st.caption(
                "Relevant information from this document "
                "can now support future investigations."
            )


# AI AGENTS

elif page == "⚙  AI Agents":

    hero(
        "MULTI-AGENT ARCHITECTURE",
        "Meet the AI Agents",
        "Specialized components coordinated "
        "through LangGraph."
    )

    agents = [
        ("01", "Claim Extraction",
         "Extracts self-contained factual claims."),
        ("02", "Research Planner",
         "Creates targeted evidence search queries."),
        ("03", "Web Research",
         "Collects relevant online evidence."),
        ("04", "Document RAG",
         "Retrieves semantic document evidence."),
        ("05", "Evidence Verification",
         "Evaluates supporting and contradictory evidence."),
        ("06", "Source Credibility",
         "Applies source credibility heuristics."),
        ("07", "Verdict Agent",
         "Produces evidence-based verdicts and citations."),
        ("↻", "Adaptive Research",
         "Refines research when evidence is insufficient.")
    ]

    columns = st.columns(3)

    for index, agent in enumerate(agents):

        number, title, description = agent

        with columns[index % 3]:

            st.html(f"""
            <div class="agent-card">
                <div class="eyebrow">AGENT {number}</div>
                <div class="agent-title"
                     style="margin-top:15px">{title}</div>
                <div class="agent-description">
                    {description}
                </div>
            </div>
            """)

    st.subheader("Workflow Architecture")
    pipeline()

    st.caption(
        "Architecture overview, not live agent execution status."
    )


# EVALUATION

elif page == "▥  Evaluation":

    hero(
        "PERFORMANCE ANALYTICS",
        "Evaluation Dashboard",
        "Measure claim verification performance "
        "against a labeled test dataset."
    )

    st.warning(
        "Live evaluation consumes API quota "
        "and may take several minutes."
    )

    limit = st.slider(
        "Test Samples",
        min_value=1,
        max_value=5,
        value=2
    )

    if st.button(
        "Run Model Evaluation",
        use_container_width=True
    ):

        st.session_state.pop("evaluation", None)

        with premium_loader("Analyzing system performance", "Assessing verification quality and evidence reliability..."):

            result = api_request(
                "evaluate",
                json={"limit": limit}
            )

        if result:
            st.session_state.evaluation = result

    result = st.session_state.get("evaluation")

    if result:

        metrics = result.get("metrics") or {}

        columns = st.columns(4)
        chart_data = {}

        for column, key, label in zip(
            columns,
            ["accuracy", "precision", "recall", "f1_score"],
            ["Accuracy", "Precision", "Recall", "F1 Score"]
        ):

            value = metrics.get(key)

            if isinstance(value, (int, float)):
                column.metric(label, f"{value * 100:.2f}%")
                chart_data[label] = value * 100
            else:
                column.metric(label, "N/A")

        if chart_data:

            import pandas as pd

            st.subheader("Performance Metrics")

            st.bar_chart(
                pd.DataFrame(
                    list(chart_data.items()),
                    columns=["Metric", "Score (%)"]
                ).set_index("Metric")
            )

        st.subheader("Test Results")

        st.dataframe(
            result.get("results", []),
            use_container_width=True
        )

        st.caption(
            "Results apply only to the evaluated test samples."
        )

        st.download_button("Download evaluation report", data=__import__("json").dumps(result, indent=2), file_name="evaluation_report.json", mime="application/json")


# HISTORY

elif page == "◷  History":

    hero(
        "INVESTIGATION RECORDS",
        "Investigation History",
        "Access your saved investigations and evidence reports."
    )

    headers = {
        "Authorization": f"Bearer {st.session_state.access_token}"
    }

    try:
        response = requests.get(
            f"{API_URL}/history",
            headers=headers,
            timeout=15
        )

        if response.status_code == 401:
            logout()

        response.raise_for_status()

        history = response.json().get("history", [])

    except requests.RequestException:
        st.error("Unable to retrieve investigation history.")
        st.stop()

    st.metric("Completed Investigations", len(history))

    if not history:
        st.info("No investigations completed yet.")

    else:
        for entry in history:

            result = entry["result"]

            with st.expander(
                f"{entry['created_at']} | {entry['claim'][:100]}"
            ):
                show_verdict(result, report_key=f"history_{record['id']}")

        confirm = st.checkbox(
            "I understand that deleting history is permanent."
        )

        if st.button(
            "Delete All History",
            disabled=not confirm
        ):
            try:
                response = requests.delete(
                    f"{API_URL}/history",
                    headers=headers,
                    timeout=15
                )

                if response.status_code == 401:
                    logout()

                response.raise_for_status()

                st.session_state.history = []
                st.session_state.pop("verification", None)
                st.rerun()

            except requests.RequestException:
                st.error("Unable to delete history.")


# ABOUT

elif page == "ⓘ  About":

    hero(
        "PROJECT OVERVIEW",
        "About ClaimGuard AI",
        "AI-Native Multi-Agent Claim Verification "
        "& Evidence Intelligence System."
    )

    st.subheader("Mission")

    st.write(
        "Help users investigate factual claims "
        "through transparent evidence retrieval, "
        "source assessment and explainable verdicts."
    )

    st.subheader("Technology Stack")

    technologies = {
        "AI & Orchestration": "Groq · LangChain · LangGraph",
        "Research": "Tavily API · Agentic RAG",
        "Vector Database": "ChromaDB",
        "Embeddings": "HuggingFace",
        "Backend": "Python · FastAPI · REST API",
        "Frontend": "Streamlit",
        "Authentication": "JWT · Argon2",
        "Relational Database": "MySQL",
        "Testing": "Pytest",
        "Planned Deployment": "Render · Streamlit Cloud"
    }

    for name, value in technologies.items():

        with st.container(border=True):
            st.caption(name)
            st.write(value)

    st.info(
        "AI verdicts are evidence-based assessments, "
        "not guarantees of factual accuracy."
    )


st.divider()

st.caption(
    "ClaimGuard AI · Verify before you trust."
)
