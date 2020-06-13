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
    # st.image("website/assets/logo.png", use_column_width=True)

    st.header(' Adding properties parameters ')

    
    part_dens = st.text_input('1. Mean mass density of particles : ', 'Add a value')
    st.latex(r'''kg/m^3''')
    if is_number(part_dens):
        st.write('*The current mean mass density of particals is *', part_dens, '*kg/m3*')
    else:
        st.write('*Not a number !!! try again !!*')
    

    
    
    epsilon = st.text_input('2. Void ratio of sediment : ', 'Add a value')
    if is_number(epsilon):
        st.write('*The current void ratio of sediment is* ', epsilon)
    else:
        st.write('*Not a number !!! try again !!*')


    dm = st.text_input('3. Mean diameter of particle : ', 'Add a value')
    st.latex(r'''m''')
    if is_number(dm):
        st.write('*The current mean diameter of particle is *', dm, '*m*')
    else:
        st.write('*Not a number !!! try again !!*') 

    crit_toe = st.text_input('4. Critical bed shear stress for deposition at bottom : ', 'Add a value')
    st.latex(r'''Pa''')
    if is_number(crit_toe):
       st.write('*The current critical bed shear stress for deposition at bottom is* ', crit_toe, '*Pa*')
    else:
        st.write('*Not a number !!! try again !!*')

    
    crit_tod = st.text_input('5. Critical bed shear stress for erosion at bottom : ', 'Add a value')
    st.latex(r'''Pa''')
    if is_number(crit_tod):
        st.write('*The current critical bed shear stress for erosion at bottom is *', crit_tod , '*Pa*')
    else:
        st.write('*Not a number !!! try again !!*')
    
    
    M = st.text_input('6. Sediment size-depended coefficient : ', 'Add a value')
    #st.latex(r'''''')
    if is_number(M):
        st.write('*The current sediment size-depended coefficient is* ', M)
    else:
        st.write('*Not a number !!! try again !!*')


    v = st.text_input('7. Kinematic viscosity coefficient : ', 'Add a value')
    st.latex(r'''m^2/s''')
    if is_number(v):
        st.write('*The current Kinematic viscosity coefficient is *', v)
    else:
        st.write('*Not a number !!! try again !!*')

    
    mass_dens = st.text_input('8. Mass density of water : ', 'Add a value')
    st.latex(r'''kg/m^3''')
    if is_number(mass_dens):
        st.write('*The current Mass density of water is* ', mass_dens, '*kg/m^3*')
    else:
        st.write('*Not a number !!! try again !!*')

 
    crit_FS = st.text_input('9. Critical Factor of Safty Value : ','Add a value')
    #st.latex(r'''kg/m^3''')
    if is_number(crit_FS):
        st.write('*The current Critical Factor of Safty Value is *', crit_FS)
    else:    
        st.write('*Not a number !!! try again !!*')