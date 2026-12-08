
# ==========================================================
# PROJECT: AI LOG ANALYZER
# FILE: streamlit_app.py
#
# PURPOSE:
# Build the frontend dashboard using Streamlit.
#
# CONCEPTS:
# 1. Streamlit
# 2. Page configuration
# 3. UI components
# 4. File uploads
# 5. Dashboard metrics
# 6. Conditional statements
# 7. Report generation
# ==========================================================

# Import Streamlit to build our web application
import streamlit as st

# Import our compiled LangGraph workflow
from agent_workflow import app


# STEP 1: Configure the browser page
st.set_page_config(
    page_title="AI Log Analyzer",
    page_icon="🔍",
    layout="wide"
)


# STEP 2: Display application heading
st.title("🔍 AI-Powered Log Analyzer")

# STEP 3: Display application description
st.write(
    "An intelligent application monitoring tool "
    "that detects errors, retrieves historical incidents "
    "and generates AI-powered investigations."
)


# STEP 4: Create the file uploader
uploaded_file = st.file_uploader(
    "Upload your application log file",
    type=["txt", "log"]
)



# STEP 5: Validate the uploaded file

if uploaded_file is not None:

    # Read uploaded file contents as bytes
    file_content = uploaded_file.getvalue()

    # VALIDATION 1: Check file size
    # Limit uploads to 5 MB to avoid excessive memory usage
    max_file_size = 5 * 1024 * 1024

    if len(file_content) > max_file_size:
        st.error("File is too large! Maximum allowed size is 5 MB.")
        st.stop()

    # VALIDATION 2: Check whether the file is empty
    if not file_content:
        st.warning("The uploaded file is empty. Please upload valid logs.")
        st.stop()

    # VALIDATION 3: Check text encoding
    try:
        log_content = file_content.decode("utf-8")

    except UnicodeDecodeError:
        st.error("Invalid file encoding. Please upload a UTF-8 text file.")
        st.stop()

    # Split the file into individual log entries
    # Ignore blank lines
    logs = [
        line for line in log_content.splitlines()
        if line.strip()
    ]

    # VALIDATION 4: Check whether actual log entries exist
    if not logs:
        st.warning("No valid log entries found in the uploaded file.")
        st.stop()

    # Display upload confirmation
    st.success(
        f"Successfully uploaded {len(logs)} log entries!"
    )


    # STEP 6: Create the Analyze Logs button
    if st.button("Analyze Logs", type="primary"):

        # Prepare the initial state for LangGraph
        initial_state = {
            "logs": logs,
            "errors": [],
            "warnings": [],
            "historical_incidents": [],
            "ai_analysis": "",
            "recommendations": []
        }

        try:
            # Display a loading message while AI analysis runs
            with st.spinner("Analyzing your application logs..."):

                # Execute our LangGraph workflow
                result = app.invoke(initial_state)


            # ==================================================
            # INCIDENT OVERVIEW DASHBOARD
            # ==================================================

            st.subheader("📊 Incident Overview")

            # Create four columns for dashboard metrics
            col1, col2, col3, col4 = st.columns(4)

            # Display total log entries
            with col1:
                st.metric(
                    label="Total Logs",
                    value=len(logs)
                )

            # Display detected errors
            with col2:
                st.metric(
                    label="Errors",
                    value=len(result["errors"])
                )

            # Display detected warnings
            with col3:
                st.metric(
                    label="Warnings",
                    value=len(result["warnings"])
                )

            # Display retrieved historical incidents
            with col4:
                st.metric(
                    label="Historical Matches",
                    value=len(result["historical_incidents"])
                )

            st.divider()


            # ==================================================
            # DETECTED ERRORS
            # ==================================================

            st.subheader("🚨 Detected Errors")
            st.write(f"Total errors: {len(result['errors'])}")

            for error in result["errors"]:
                st.error(error)


            # ==================================================
            # DETECTED WARNINGS
            # ==================================================

            st.subheader("⚠️ Detected Warnings")
            st.write(f"Total warnings: {len(result['warnings'])}")

            for warning in result["warnings"]:
                st.warning(warning)


            # ==================================================
            # HISTORICAL INCIDENT MATCHES
            # ==================================================

            st.subheader("📚 Historical Incident Matches")

            for index, incident in enumerate(
                result["historical_incidents"], start=1
            ):
                with st.expander(f"Historical Match {index}"):
                    st.write(incident)


            # ==================================================
            # INCIDENT SEVERITY
            # ==================================================

            # Convert AI investigation to lowercase
            # so severity matching is case-insensitive
            analysis_text = result["ai_analysis"].lower()

            st.subheader("🚦 Incident Severity")

            # Identify severity from Gemini's investigation
            if "severity: high" in analysis_text:
                st.error("HIGH — Significant impact indicated")

            elif "severity: medium" in analysis_text:
                st.warning("MEDIUM — Functional issue identified")

            elif "severity: low" in analysis_text:
                st.success("LOW — Limited impact indicated")

            else:
                st.info(
                    "PROVISIONAL / UNDETERMINED — "
                    "Review the AI investigation"
                )


            # ==================================================
            # AI INVESTIGATION
            # ==================================================

            st.subheader("🤖 AI Investigation")
            st.markdown(result["ai_analysis"])


            # ==================================================
            # DOWNLOAD INCIDENT REPORT
            # ==================================================

            st.subheader("📄 Export Incident Report")

            # Build the report using the workflow results
            report = f"""
AI-POWERED INCIDENT INVESTIGATION REPORT
=========================================

INCIDENT OVERVIEW
-----------------
Total Logs: {len(logs)}
Total Errors: {len(result["errors"])}
Total Warnings: {len(result["warnings"])}
Historical Matches: {len(result["historical_incidents"])}


DETECTED ERRORS
---------------
{chr(10).join(result["errors"])}


DETECTED WARNINGS
-----------------
{chr(10).join(result["warnings"])}


HISTORICAL INCIDENTS
--------------------
{chr(10).join(result["historical_incidents"])}


AI INVESTIGATION
----------------
{result["ai_analysis"]}


=========================================
Generated by AI Log Analyzer
"""

            # Provide a download button for the report
            st.download_button(
                label="⬇️ Download Incident Report",
                data=report,
                file_name="incident_report.txt",
                mime="text/plain"
            )


        except Exception as error:
            # Display errors if workflow execution fails
            st.error(f"Analysis failed: {error}")
