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
    # session = ss.get(critFS = None)
    st.title("2D Parameter page")
    crit_FS = st.text_input('9. Critical Factor of Safty Value : ','Add a value')
    #st.latex(r'''kg/m^3''')
    if is_number(crit_FS):
        st.write('*The current Critical Factor of Safty Value is *', crit_FS)
        session.critFS = crit_FS
    else:    
        st.write('*Not a number !!! try again !!*')