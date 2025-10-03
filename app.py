import streamlit as st
import pandas as pd

# --- Page Configuration ---
st.set_page_config(
    page_title="TravelSafe Simple",
    page_icon="🌍",
    layout="centered"
)

# --- Load Data ---
# This function loads the data from our CSV file.
@st.cache_data # Cache the data to avoid reloading on every interaction
def load_data():
    df = pd.read_csv("travel_data.csv")
    return df

df = load_data()

# --- User Interface ---
st.title("TravelSafe - Country Risk Checker")
st.markdown("Select a country from the dropdown to see its current travel risk assessment.")

# Get a sorted, unique list of countries from our dataframe
country_list = sorted(df['country'].unique())

# Create the dropdown menu (selectbox)
selected_country = st.selectbox(
    'Select a country:',
    country_list
)

# --- Display Results ---
# When a country is selected, find its data and display it.
if selected_country:
    # Get the row of data for the selected country
    risk_info = df[df['country'] == selected_country].iloc[0]
    risk_level = risk_info['risk_level']
    details = risk_info['details']
    
    st.subheader(f"Risk Assessment for {selected_country}")

    # Display a colored box based on the risk level
    if risk_level == "Low":
        st.success(f"**Risk Level: {risk_level}**")
    elif risk_level == "Medium":
        st.warning(f"**Risk Level: {risk_level}**")
    elif risk_level == "High":
        st.error(f"**Risk Level: {risk_level}**")

    # Display the details
    st.info(details)