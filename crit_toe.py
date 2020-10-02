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
    # session =ss.get(critToe = None)
    st.title("2D Parameter page")
    crit_toe = st.text_input('4. Critical bed shear stress for deposition at bottom : ', 'Add a value')
    st.latex(r'''Pa''')
    if is_number(crit_toe):
       st.write('*The current critical bed shear stress for deposition at bottom is* ', crit_toe, '*Pa*')
       session.critToe = crit_toe
    else:
        st.write('*Not a number !!! try again !!*')