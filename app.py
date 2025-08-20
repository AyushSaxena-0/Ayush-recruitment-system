# app.py
# Author: Ayush
# Description: This is the main file for the Streamlit web app. It's the front-end
# and the orchestrator that calls all the different AI agents and displays the results.

import streamlit as st
import json
import os
from config import CANDIDATE_DATA_DIR, CONVERSATIONAL_DATA_DIR, MARKET_DATA_PATH, JOB_ROLES

# Importing the functions from my agent files.
from agents.market_agent import get_market_insights
from agents.profiler_agent import create_talent_report
from agents.assessment_agent import create_assessment_package
from agents.behavioral_agent import analyze_behavioral_data


# --- Helper Functions ---
# Just a couple of small utility functions to keep the main code cleaner.

def load_json(filepath):
    """Simple helper to load and parse a JSON file."""
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return None


def load_text(filepath):
    """Helper to load a plain text file."""
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return f.read()
    return None


def get_candidate_files():
    """Gets the list of candidate JSON files from the data directory."""
    if not os.path.exists(CANDIDATE_DATA_DIR):
        return []
    # Just list the files that end with .json
    return [f for f in os.listdir(CANDIDATE_DATA_DIR) if f.endswith('.json')]


# --- Streamlit UI ---
# Setting up the main page layout and title.
st.set_page_config(layout="wide", page_title="Ayush's Recruitment System")

st.title("🤖 Multi-Agent Intelligent Recruitment System")
st.markdown("Built by **Ayush**. This system uses a team of AI agents to streamline the recruitment process.")

# --- Main Application Logic ---

# It's more efficient to load the market data just once when the app starts.
market_data = load_json(MARKET_DATA_PATH)
if not market_data:
    st.error(f"Market data not found. I need to run `data_generator.py` first.")
    st.stop()

# --- UI Components ---
# I'm putting all the user controls in the sidebar to keep the main view clean.
st.sidebar.header("⚙️ Controls")
selected_job_role = st.sidebar.selectbox("1. Select Job Role", options=JOB_ROLES)
candidate_files = get_candidate_files()

if not candidate_files:
    st.warning(f"No candidate profiles found. I should run the `data_generator.py` script.")
    st.stop()

selected_candidate_file = st.sidebar.selectbox("2. Select Candidate Profile", options=candidate_files)

# A text area for the job description, pre-filled with the selected role.
st.sidebar.subheader("3. Enter Job Description")
job_description = st.sidebar.text_area("Paste the job description here:", height=200,
                                       value=f"We are hiring a {selected_job_role}...")

# This is the main button that kicks everything off.
if st.sidebar.button("🚀 Run Full Analysis", use_container_width=True):

    # First, load the data for the selected candidate.
    candidate_filepath = os.path.join(CANDIDATE_DATA_DIR, selected_candidate_file)
    candidate_data = load_json(candidate_filepath)

    # Also need to grab the matching conversational text file.
    convo_filename = selected_candidate_file.replace(".json", "_convo.txt")
    convo_filepath = os.path.join(CONVERSATIONAL_DATA_DIR, convo_filename)
    conversational_text = load_text(convo_filepath)

    if not candidate_data:
        st.error(f"Something went wrong, couldn't load data for {selected_candidate_file}")
        st.stop()

    # --- Agent Execution ---
    # This is where the magic happens. I'll call each agent in sequence.

    st.header(f"Analysis for: {candidate_data.get('name', 'N/A')}")

    # Using columns to organize the output nicely.
    col1, col2 = st.columns(2)

    with st.spinner("My AI agents are on the case... Please wait."):

        # --- Column 1 will have the initial analysis ---
        with col1:
            st.subheader("📈 Market Intelligence")
            with st.container(border=True):
                market_insights = get_market_insights(selected_job_role, market_data)
                st.write(market_insights or "Could not generate market insights.")

            st.subheader("📄 Talent Intelligence Report")
            with st.container(border=True):
                talent_report = create_talent_report(candidate_data)
                if talent_report:
                    st.json(talent_report)
                else:
                    st.error("Failed to generate Talent Intelligence Report.")

            st.subheader("🗣️ Behavioral Analysis")
            with st.container(border=True):
                if conversational_text:
                    behavioral_analysis = analyze_behavioral_data(conversational_text)
                    st.write(behavioral_analysis or "Could not generate behavioral analysis.")
                else:
                    st.warning(f"No conversational data found for this candidate.")

        # --- Column 2 is for the assessment, which depends on the talent report ---
        with col2:
            st.subheader("📝 Adaptive Assessment Package")
            with st.container(border=True):
                # I should only run this if the talent report was successfully generated.
                if talent_report:
                    assessment_package = create_assessment_package(talent_report, job_description)
                    if assessment_package:
                        st.json(assessment_package)
                    else:
                        st.error("Failed to generate Assessment Package.")
                else:
                    st.warning("Cannot generate assessment without a Talent Report.")

    st.success("Analysis complete!")

else:
    # This is the default message the user sees before clicking the button.
    st.info("Select a role and candidate, then click 'Run Full Analysis' to begin.")
