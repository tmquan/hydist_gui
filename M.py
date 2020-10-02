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
    # session = ss.get(M = None)
    st.title("2D Parameter page")
    M = st.text_input('6. Sediment size-depended coefficient : ', 'Add a value')
    #st.latex(r'''''')
    if is_number(M):
        st.write('*The current sediment size-depended coefficient is* ', M)
        session.M = M
    else:
        st.write('*Not a number !!! try again !!*')