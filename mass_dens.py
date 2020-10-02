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
    # session = ss.get(massDensity = None)
    st.title("2D Parameter page")
    mass_dens = st.text_input('8. Mass density of water : ', 'Add a value')
    st.latex(r'''kg/m^3''')
    if is_number(mass_dens):
        st.write('*The current Mass density of water is* ', mass_dens, '*kg/m^3*')
        session.massDensity = mass_dens
    else:
        st.write('*Not a number !!! try again !!*')