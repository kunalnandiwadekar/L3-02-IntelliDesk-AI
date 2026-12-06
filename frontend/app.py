import os
import requests
import streamlit as st


API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
).rstrip("/")


st.set_page_config(
    page_title="IntelliDesk AI",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ---------------- CSS STYLING ----------------

st.markdown("""
<style>

.stApp {
    background: #eef2f7;
    color: #17243a;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg, #1c2c46, #111b2c
    );
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 14px;
}

[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(
        120deg, #17243a, #223c60
    );
    padding: 25px 30px;
    border-radius: 16px;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 32px;
    margin: 0;
}

.hero p {
    color: #a7bcd4 !important;
    margin: 8px 0 0 0;
}

.metric-card {
    background: white;
    border: 1px solid #dbe2ea;
    border-radius: 15px;
    padding: 22px;
    min-height: 130px;
    box-shadow: 0 4px 12px
        rgba(20, 35, 60, 0.06);
}

.metric-number {
    color: #2459b8;
    font-size: 36px;
    font-weight: 700;
}

.metric-label {
    color: #64748b;
    font-size: 15px;
    margin-top: 10px;
}

.metric-icon {
    float: right;
    font-size: 26px;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: white;
    border-radius: 15px;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(
        90deg, #1684ed, #30259d
    );
    color: white;
    border: none;
    border-radius: 10px;
    min-height: 48px;
    font-weight: 600;
}

.stButton > button[kind="primary"]:hover {
    color: white;
    opacity: 0.9;
}

.stTextArea textarea {
    background: #f8fafc;
    color: #17243a;
    border-radius: 10px;
}

.stTextArea textarea:focus {
    border-color: #2583e8;
}

.output-heading {
    background: #e0f2f1;
    color: #164e63;
    padding: 14px;
    border-radius: 8px;
    font-weight: 600;
}

h1, h2, h3 {
    color: #17243a;
}

/* Final UI improvements */

.block-container {
    max-width: 1500px;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
}

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #dcfce7;
}

[data-testid="stSidebar"] [data-testid="stAlert"] * {
    color: #166534 !important;
}

[data-testid="stVerticalBlockBorderWrapper"],
[data-testid="stVerticalBlock"][style*="border"] {
    background: #ffffff;
    border-radius: 15px;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 8px 12px;
    border-radius: 8px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #293e5c;
}

</style>
""", unsafe_allow_html=True)


# ---------------- API FUNCTIONS ----------------

def api_get(endpoint):

    try:

        response = requests.get(
            f"{API_URL}{endpoint}",
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except requests.RequestException:

        return None


def generate_response(task_type, user_input, tone):

    response = requests.post(
        f"{API_URL}/generate",

        json={
            "task_type": task_type,
            "user_input": user_input,
            "tone": tone
        },

        timeout=120
    )

    response.raise_for_status()

    return response.json()


# ---------------- SESSION STATE ----------------

if "last_output" not in st.session_state:

    st.session_state.last_output = {}


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown("## 🤖 IntelliDesk AI")

    st.caption("Business Automation Assistant")

    st.divider()

    st.markdown("**WORKSPACE**")

    page = st.radio(

        "Navigation",

        [
            "Dashboard",
            "Email Generator",
            "Summarizer",
            "Action Extractor",
            "Task History"
        ],

        label_visibility="collapsed"
    )

    st.divider()

    health = api_get("/health")

    if health and health.get("status") == "healthy":

        st.success("Backend connected")

    else:

        st.error("Backend offline")

    st.caption("Powered by LangChain & Groq")

    st.caption("IntelliDesk AI · v1.0")


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🤖 IntelliDesk AI</h1>
    <p>Automate your everyday business tasks with AI.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- DASHBOARD METRICS ----------------

def show_metrics():

    stats = api_get("/stats")

    if stats is None:

        st.warning("Unable to load dashboard statistics.")
        return

    metrics = [

        ("Total Tasks", stats["total"], "📋"),

        ("Emails", stats["emails"], "✉️"),

        (
            "Other Tasks",
            stats["summaries"] + stats["actions"],
            "⚡"
        )
    ]

    columns = st.columns(3)

    for column, metric in zip(columns, metrics):

        label, value, icon = metric

        with column:

            st.markdown(f"""
                <div class="metric-card">
                    <span class="metric-icon">{icon}</span>
                    <div class="metric-number">{value}</div>
                    <div class="metric-label">{label}</div>
                </div>
            """, unsafe_allow_html=True)


# ---------------- AI WORKSPACE ----------------

def show_workspace(task_type, title, placeholder):

    with st.container(border=True):

        st.subheader(title)

        tone = st.radio(

            "Writing tone",

            ["Professional", "Concise", "Friendly"],

            horizontal=True,

            key=f"tone_{task_type}"
        )

        user_input = st.text_area(

            "Enter your instructions or content",

            placeholder=placeholder,

            height=180,

            max_chars=20000,

            key=f"input_{task_type}"
        )

        if st.button(

            "✨ Generate Response",

            type="primary",

            use_container_width=True,

            key=f"generate_{task_type}"

        ):

            if len(user_input.strip()) < 3:

                st.warning("Please enter valid content.")

            else:

                try:

                    with st.spinner(
                        "IntelliDesk is processing..."
                    ):

                        result = generate_response(
                            task_type,
                            user_input,
                            tone
                        )

                    st.session_state.last_output[
                        task_type
                    ] = result["output"]

                    st.rerun()

                except requests.RequestException:

                    st.error(
                        "Generation failed. Check the "
                        "backend and API connection."
                    )

        output = st.session_state.last_output.get(
            task_type
        )

        if output:

            st.markdown("""
                <div class="output-heading">
                    ✓ Generated Output
                </div>
            """, unsafe_allow_html=True)

            st.markdown(output)

            st.download_button(

                "Download Result",

                data=output,

                file_name=f"{task_type}_result.txt",

                mime="text/plain",

                key=f"download_{task_type}"
            )


# ---------------- PAGE ROUTING ----------------

if page == "Dashboard":

    st.title("AI Workspace")

    show_metrics()

    st.write("")

    show_workspace(

        "email",

        "✉️ Email Generator",

        "Write an email requesting a project "
        "deadline extension..."
    )


elif page == "Email Generator":

    show_workspace(

        "email",

        "✉️ Email Generator",

        "Enter the purpose and details of your email..."
    )


elif page == "Summarizer":

    show_workspace(

        "summary",

        "📄 Text Summarizer",

        "Paste a report, article or business document..."
    )


elif page == "Action Extractor":

    show_workspace(

        "actions",

        "📋 Action Item Extractor",

        "Paste meeting notes containing tasks, "
        "responsibilities and deadlines..."
    )


elif page == "Task History":

    st.title("Task History")

    history = api_get("/history")

    if history is None:

        st.error("Unable to retrieve task history.")

    elif not history:

        st.info("No tasks generated yet.")

    else:

        search = st.text_input(
            "Search task history",
            placeholder="Search previous tasks..."
        )

        filtered_history = [

            task for task in history

            if search.lower() in (
                task["user_input"] + " " +
                task["output"] + " " +
                task["task_type"]
            ).lower()
        ]

        if not filtered_history:

            st.info("No matching tasks found.")

        for task in filtered_history:

            task_id = task["id"]

            label = (
                f"#{task_id} — "
                f"{task['task_type'].title()} | "
                f"{task['created_at']} UTC"
            )

            with st.expander(label):

                st.markdown("**Original Input**")

                st.write(task["user_input"])

                st.markdown("**Tone**")

                st.write(task["tone"])

                st.markdown("**Generated Output**")

                st.markdown(task["output"])

                col1, col2 = st.columns(2)

                with col1:

                    st.download_button(

                        "Download",

                        data=task["output"],

                        file_name=f"task_{task_id}.txt",

                        mime="text/plain",

                        key=f"download_history_{task_id}"
                    )

                with col2:

                    if st.button(

                        "Delete Task",

                        key=f"delete_{task_id}"

                    ):

                        try:

                            response = requests.delete(

                                f"{API_URL}/history/{task_id}",

                                timeout=10
                            )

                            response.raise_for_status()

                            st.rerun()

                        except requests.RequestException:

                            st.error("Unable to delete task.")


st.divider()

st.caption(
    "IntelliDesk AI | AI-generated content "
    "should be reviewed before use."
)