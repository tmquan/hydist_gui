import streamlit as st
import SessionState as ss
# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()


def write(session):
	st.title("Tools page")
	session = ss.get(Tools = None)
	
    # st.image("website/assets/logo.png", use_column_width=True)