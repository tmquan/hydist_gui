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
    st.title("2D Parameter page")
    epsilon = st.text_input('2. Void ratio of sediment : ', 'Add a value')
    if is_number(epsilon):
        st.write('*The current void ratio of sediment is* ', epsilon)
        session.epsilon = epsilon
    else:
        st.write('*Not a number !!! try again !!*')