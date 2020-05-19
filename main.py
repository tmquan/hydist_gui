import streamlit as st

import data
import params
import run
import tools

PAGES = {
    "Data": data,
    "Parameters": params,
    "Run": run,
    "Tools": tools,
}


def main():
    st.sidebar.title("Navigation")
    selection = st.sidebar.radio("Go to", list(PAGES.keys()))
    page = PAGES[selection]

    with st.spinner(f"Loading Page ..."):
        page.write()  # each page has a write function


if __name__ == "__main__":
    main()