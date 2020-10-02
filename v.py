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
    # session = ss.get(Nuy = None)
    st.title("2D Parameter page")
    v = st.text_input('7. Kinematic viscosity coefficient : ', 'Add a value')
    st.latex(r'''m^2/s''')
    if is_number(v):
        st.write('*The current Kinematic viscosity coefficient is *', v)
        session.Nuy = v
    else:
        st.write('*Not a number !!! try again !!*')