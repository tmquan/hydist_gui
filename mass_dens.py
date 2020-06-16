import streamlit as st

# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False

def write():
    st.title("2D Parameter page")
    mass_dens = st.text_input('8. Mass density of water : ', 'Add a value')
    st.latex(r'''kg/m^3''')
    if is_number(mass_dens):
        st.write('*The current Mass density of water is* ', mass_dens, '*kg/m^3*')
    else:
        st.write('*Not a number !!! try again !!*')