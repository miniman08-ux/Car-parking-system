
import streamlit as st
import pandas as pd

from database import (
    create_database,
    get_occupied_spaces,
    get_parking_history
)

from parking import (
    TOTAL_SPACES,
    get_available_spaces,
    register_vehicle,
    exit_vehicle
)


# ---------------------------
# APPLICATION SETUP
# ---------------------------

create_database()

st.set_page_config(
    page_title="Parking Management System",
    page_icon="🚗",
    layout="wide"
)

st.title("--Parking Management System--")
st.write("Manage vehicle entry, exit, parking fees and available spaces.")

st.divider()


# ---------------------------
# DASHBOARD
# ---------------------------

occupied = get_occupied_spaces()
available = get_available_spaces()

col1, col2, col3 = st.columns(3)

col1.metric("Total Spaces", TOTAL_SPACES)
col2.metric("Occupied Spaces", occupied)
col3.metric("Available Spaces", available)

st.divider()


# ---------------------------
# NAVIGATION
# ---------------------------

tab1, tab2, tab3 = st.tabs([
    "Vehicle Entry",
    "Vehicle Exit",
    "Parking History"
])


# ---------------------------
# VEHICLE ENTRY
# ---------------------------

with tab1:
    st.header("Register Vehicle Entry")

    registration = st.text_input(
        "Vehicle Registration",
        placeholder="Example: AB12CDE",
        key="entry_registration"
    )

    if st.button("Register Vehicle", type="primary"):
        success, message = register_vehicle(registration)

        if success:
            st.success(message)
            st.rerun()
        else:
            st.error(message)


# ---------------------------
# VEHICLE EXIT
# ---------------------------

with tab2:
    st.header("Register Vehicle Exit")

    exit_registration = st.text_input(
        "Vehicle Registration",
        placeholder="Example: AB12CDE",
        key="exit_registration"
    )

    if st.button("Process Vehicle Exit", type="primary"):
        success, message = exit_vehicle(exit_registration)

        if success:
            st.success(message)
            st.rerun()
        else:
            st.error(message)


# ---------------------------
# PARKING HISTORY
# ---------------------------

with tab3:
    st.header("Parking History")

    records = get_parking_history()

    if records:
        df = pd.DataFrame(
            records,
            columns=[
                "Record ID",
                "Registration",
                "Entry Time",
                "Exit Time",
                "Parking Fee (£)",
                "Status"
            ]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No parking records available yet.")


# ---------------------------
# FOOTER
# ---------------------------

st.divider()

st.caption(
    "Parking Management System | Python, Streamlit and SQLite"
)

