import streamlit as st
from contextlib import contextmanager
from html import escape


@contextmanager
def premium_loader(title, description):

    loader = st.empty()

    loader.markdown(f"""
    <style>
    .cg-universal-loader {{
        background: linear-gradient(135deg,#111C2D,#0D1524);
        border: 1px solid #294363;
        border-radius: 16px;
        padding: 24px;
        margin: 14px 0;
        box-shadow: 0 8px 30px rgba(0,0,0,0.12);
    }}

    .cg-ul-header {{
        display: flex;
        align-items: center;
        gap: 14px;
    }}

    .cg-ul-icon {{
        width: 44px;
        height: 44px;
        flex-shrink: 0;
        border-radius: 12px;
        background: #1D3558;
        display: flex;
        align-items: center;
        justify-content: center;
        color: #60A5FA;
    }}

    .cg-ul-title {{
        font-size: 17px;
        font-weight: 700;
        color: #F8FAFC;
    }}

    .cg-ul-brand {{
        color: #94A3B8;
        font-size: 10px;
        letter-spacing: 2px;
        margin-top: 5px;
    }}

    .cg-ul-track {{
        height: 4px;
        background: #24344B;
        border-radius: 20px;
        overflow: hidden;
        margin: 22px 0 16px;
    }}

    .cg-ul-progress {{
        height: 100%;
        width: 35%;
        background: linear-gradient(
            90deg,#2563EB,#38BDF8,#818CF8
        );
        border-radius: 20px;
        animation: cg-ul-slide 1.8s ease-in-out infinite;
    }}

    .cg-ul-description {{
        color: #94A3B8;
        font-size: 12px;
        line-height: 1.6;
    }}

    @keyframes cg-ul-slide {{
        from {{ transform: translateX(-100%); }}
        to {{ transform: translateX(300%); }}
    }}

    @media (prefers-reduced-motion: reduce) {{
        .cg-ul-progress {{ animation: none; }}
    }}
    </style>

    <div class="cg-universal-loader" role="status">
        <div class="cg-ul-header">
            <div class="cg-ul-icon">
                <svg width="24" height="24"
                     viewBox="0 0 24 24"
                     fill="none"
                     stroke="currentColor"
                     stroke-width="1.8"
                     stroke-linecap="round"
                     stroke-linejoin="round">
                    <path d="M12 22s8-4 8-11V5l-8-3-8 3v6c0 7 8 11 8 11z"/>
                    <path d="m9 12 2 2 4-4"/>
                </svg>
            </div>
            <div>
                <div class="cg-ul-title">
                    {escape(title)}
                </div>
                <div class="cg-ul-brand">
                    CLAIMGUARD AI
                </div>
            </div>
        </div>

        <div class="cg-ul-track">
            <div class="cg-ul-progress"></div>
        </div>

        <div class="cg-ul-description">
            {escape(description)}
        </div>
    </div>
    """, unsafe_allow_html=True)

    try:
        yield
    finally:
        loader.empty()
