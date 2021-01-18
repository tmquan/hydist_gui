import streamlit as st
import SessionState as ss
# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def write(session):
    # session = ss.get(epsilon = None )
    st.title("River-bank Failure Page (RF Page)")
    interval = st.text_input('1. Interval of time calculating RF : ', 'Add a value')
    if is_number(interval):
        st.write('*The current interval of time calculating River-bank Failure: * ', interval)
        session.interval = interval
    else:
        st.write('*Not a number !!! try again !!*')