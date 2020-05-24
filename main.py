import streamlit as st

import data_2D
import data
import params
import run
import tools
import data_1D
from ordereddict import OrderedDict
PAGES = OrderedDict({
    "Data_2D": data_2D,
    "Data_1D": data_1D,
    "Parameters": params,
    "Run": run,
    "Tools": tools,
    "Data": data
})


def main():
    st.sidebar.title("Navigation")
    selection = st.sidebar.radio("Go to", list(PAGES.keys()))
    page = PAGES[selection]

    with st.spinner("Loading Page ..."):
        page.write()  # each page has a write function


if __name__ == "__main__":
    main()