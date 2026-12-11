"""AI Bug Detective: Streamlit front end (step 1: inputs and trace parsing)."""

import streamlit as st

from bug_detective.trace_parser import parse_traceback

st.set_page_config(page_title="AI Bug Detective", layout="wide")
st.title("AI Bug Detective")
st.caption("Upload code, paste the error log and describe the bug.")

left, right = st.columns([1, 1.3])

with left:
    st.subheader("Inputs")
    files = st.file_uploader(
        "Code files", type=["py"], accept_multiple_files=True
    )
    repo_url = st.text_input("GitHub repo URL (optional)", placeholder="https://github.com/owner/repo")
    error_log = st.text_area("Error log", height=180, placeholder="Paste the full traceback here")
    description = st.text_area(
        "Bug description", height=90, placeholder="Login fails only for users with an empty profile"
    )
    run = st.button("Run diagnosis", type="primary")

with right:
    st.subheader("Diagnosis")
    if not run:
        st.info("Fill in the inputs and click Run diagnosis.")
    elif not error_log.strip():
        st.warning("Paste an error log first.")
    else:
        trace = parse_traceback(error_log)
        if not trace.frames:
            st.warning("No Python stack frames found in the log.")
        else:
            crash = trace.crash_frame
            st.markdown(f"**Exception:** `{trace.exception_type}`")
            st.markdown(f"**Message:** {trace.message or 'none'}")
            st.markdown(f"**Crashed in:** `{crash.file}` line {crash.line}, in `{crash.function}`")

            st.markdown("**Call path**")
            st.dataframe(
                [
                    {"file": f.file, "line": f.line, "function": f.function, "code": f.code}
                    for f in trace.frames
                ],
                width="stretch",
                hide_index=True,
            )

            uploaded = {f.name: f for f in files or []}
            names = {f.file.split("/")[-1] for f in trace.frames}
            missing = sorted(n for n in names if n not in uploaded)
            if files and missing:
                st.warning("Files in the trace that were not uploaded: " + ", ".join(missing))

            if description.strip():
                st.markdown(f"**Your description:** {description.strip()}")
            if repo_url.strip():
                st.caption(f"Repo to inspect later: {repo_url.strip()}")

            st.info("Next steps: GitHub context, LLM analysis, test generation and sandbox verification.")
            
            
            
            
            