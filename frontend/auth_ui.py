import requests
import streamlit as st
import extra_streamlit_components as stx
from datetime import datetime, timedelta, timezone

COOKIE_NAME = "cg_access_token_v2"

def get_cookie_manager():
    return stx.CookieManager(key="cg_auth_cookies")



def logout():
    st.session_state.clear()
    st.session_state.cg_cookie_action = "delete"
    st.session_state.cg_signed_out = True
    st.query_params.clear()
    st.rerun()


def auth_guard(api_url):

    manager = get_cookie_manager()
    action = st.session_state.pop("cg_cookie_action", None)

    if action == "delete":
        manager.cookie_manager(
            method="delete",
            cookie=COOKIE_NAME,
            key="cg_remove_cookie",
            default=False
        )

    elif action == "save":
        manager.set(
            COOKIE_NAME,
            st.session_state.access_token,
            expires_at=datetime.now(timezone.utc)
            + timedelta(minutes=60),
            secure=api_url.startswith("https://"),
            same_site="strict",
            key="cg_write_cookie"
        )

    if not st.session_state.get("access_token"):
        if not st.session_state.get("cg_signed_out"):
            token = st.context.cookies.get(COOKIE_NAME)

            if not token:
                cookies = manager.cookie_manager(
                    method="getAll",
                    key="cg_restore_ready",
                    default=None
                )

                if cookies is None:
                    st.stop()

                token = cookies.get(COOKIE_NAME)

            if token:
                st.session_state.access_token = token


    if st.session_state.get("access_token"):

        try:
            response = requests.get(
                f"{api_url}/auth/me",
                headers={
                    "Authorization":
                    f"Bearer {st.session_state.access_token}"
                },
                timeout=90
            )

            if response.status_code == 200:
                st.session_state.user = response.json()
                return

            if response.status_code == 401:
                st.session_state.clear()
                st.session_state.cg_signed_out = True
                st.session_state.cg_cookie_action = "delete"
                st.session_state.auth_notice = (
                    "Session expired. Please sign in again."
                )
                st.rerun()

            st.error(f"Unable to validate your session. HTTP {response.status_code}")
            st.stop()

        except requests.RequestException:
            st.error("The service is temporarily unavailable.")
            st.stop()

    st.html("""
    <style>
    [data-testid="stSidebar"],
    [data-testid="stSidebarCollapsedControl"] {
        display: none !important;
    }

    .auth-brand {
        text-align: center;
        font-size: 40px;
        letter-spacing: -1.5px;
        font-weight: 800;
        color: #f8fafc;
        margin-top: 25px;
    }

    .auth-subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 14px;
        margin-bottom: 30px;
    }

    [data-testid="stForm"] {
        background: #111d30;
        border: 1px solid #26364c;
        border-radius: 20px;
        padding: 32px;
        box-shadow: 0 18px 60px rgba(0,0,0,.25);
    }

    .stFormSubmitButton button {
        background: linear-gradient(
            110deg, #2563eb, #1d4ed8
        );
        color: white;
        border: none;
        border-radius: 10px;
        min-height: 48px;
        font-weight: 600;
    }
    </style>
    """)

    left, center, right = st.columns([1, 2, 1])

    with center:

        st.html(
            '<div class="auth-brand">🛡️ ClaimGuard AI</div>')

        st.html(
            '<div class="auth-subtitle">'
            'EVIDENCE INTELLIGENCE · VERIFY BEFORE YOU TRUST'
            '</div>')

        notice = st.session_state.pop("auth_notice", None)

        if notice:
            st.warning(notice)

        if st.session_state.pop("registration_success", False):
            st.session_state.auth_mode = "Sign In"
            st.success("Account created successfully! Please sign in.")

        mode = st.radio(
            "Authentication",
            ["Sign In", "Create Account"],
            horizontal=True,
            key="auth_mode",
            label_visibility="collapsed"
        )

        if mode == "Sign In":

            with st.form("login_form"):

                st.subheader("Welcome back")

                st.caption(
                    "Sign in to your investigation workspace."
                )

                email = st.text_input(
                    "Email address",
                    placeholder="you@example.com",
                    value=st.session_state.get("registered_email", "")
                )

                password = st.text_input(
                    "Password",
                    type="password"
                )

                submitted = st.form_submit_button(
                    "Sign In →",
                    use_container_width=True
                )

            if submitted:

                if not email.strip() or not password:
                    st.warning("Enter email and password.")

                else:
                    try:

                        response = requests.post(
                            f"{api_url}/auth/login",
                            json={
                                "email": email.strip(),
                                "password": password
                            },
                            timeout=90
                        )

                        if response.status_code == 200:

                            token = response.json()["access_token"]

                            st.session_state.pop("cg_signed_out", None)
                            st.session_state.access_token = token
                            st.session_state.cg_cookie_action = "save"
                            st.rerun()

                        elif response.status_code == 401:
                            st.error("Invalid email or password.")

                        else:
                            if response.status_code == 429:
                                st.warning("Too many login attempts. Please wait one minute.")
                            elif response.status_code == 422:
                                st.error("Enter a valid email and password.")
                            else:
                                st.error("Login service unavailable. Please try again.")

                    except requests.RequestException:
                        st.error("The service is temporarily unavailable. Please try again.")

        else:

            with st.form("signup_form"):

                st.subheader("Create your account")

                st.caption(
                    "Start your evidence intelligence journey."
                )

                full_name = st.text_input("Full name")

                email = st.text_input("Email address")

                password = st.text_input(
                    "Password",
                    type="password"
                )

                confirm = st.text_input(
                    "Confirm password",
                    type="password"
                )

                submitted = st.form_submit_button(
                    "Create Account →",
                    use_container_width=True
                )

            if submitted:

                if len(full_name.strip()) < 2:
                    st.warning("Enter your full name.")

                elif not email.strip():
                    st.warning("Enter your email.")

                elif len(password) < 8:
                    st.warning("Use at least 8 characters.")

                elif password != confirm:
                    st.error("Passwords do not match.")

                else:
                    try:

                        response = requests.post(
                            f"{api_url}/auth/register",
                            json={
                                "full_name": full_name.strip(),
                                "email": email.strip(),
                                "password": password
                            },
                            timeout=90
                        )

                        if response.status_code == 201:
                            st.session_state.registered_email = email.strip()
                            st.session_state.registration_success = True
                            st.rerun()

                        elif response.status_code == 409:
                            st.error("Email already registered.")

                        else:
                            if response.status_code == 429:
                                st.warning("Too many registration attempts. Please wait one minute.")
                            elif response.status_code in (400, 422):
                                st.error("Enter a valid email, name and password (8-128 characters).")
                            else:
                                st.error("Registration service unavailable. Please try again.")

                    except requests.RequestException:
                        st.error("The service is temporarily unavailable. Please try again.")

        st.divider()
        st.caption("Your personal investigation workspace")
        st.caption("ClaimGuard AI · Verify before you trust.")

    st.stop()
