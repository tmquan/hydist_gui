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
    # session = ss.get(particlesDensity = None)
    st.title("2D Parameter page")
    part_dens = st.text_input('1. Mean mass density of particles : ', 'Add a value')
    st.latex(r'''kg/m^3''')
    if is_number(part_dens):
        st.write('*The current mean mass density of particals is *', part_dens, '*kg/m3*')
        session.particlesDensity = part_dens
    else:
        st.write('*Not a number !!! try again !!*')