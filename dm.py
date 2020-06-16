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
    dm = st.text_input('3. Mean diameter of particle : ', 'Add a value')
    st.latex(r'''m''')
    if is_number(dm):
        st.write('*The current mean diameter of particle is *', dm, '*m*')
    else:
        st.write('*Not a number !!! try again !!*') 