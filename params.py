import streamlit as st

# not used as originally intended to be render on the page itself, but not able to do so.
# with open("website/assets/overall_100_topics_enhanced.html", 'r') as f:
#     html_string = f.read()


def write():
    st.title("Parameter page")
    # st.image("website/assets/logo.png", use_column_width=True)

    st.header(' Adding properties parameters ')

    try:
        part_dens = st.text_input('1. Mean mass density of particles : ', 'Add a value')
        st.latex(r'''kg/m^3''')
        if not part_dens.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current mean mass density of particals is *', part_dens, '*kg/m3*')
    except:
        st.write('*Not a number !!! try again !!*')
      

    
    try:
        epsilon = st.text_input('2. Void ratio of sediment : ', 'Add a value')
        #st.latex(r'''kg/m^3''')
        if not epsilon.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current void ratio of sediment is* ', epsilon)
    except:
        st.write('*Not a number !!! try again !!*')

    try:
        dm = st.text_input('3. Mean diameter of particle : ', 'Add a value')
        st.latex(r'''m''')
        if not dm.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current mean diameter of particle is *', dm, '*m*')
    except:
        st.write('*Not a number !!! try again !!*') 

    try:
        crit_toe = st.text_input('4. Critical bed shear stress for deposition at bottom : ', 'Add a value')
        st.latex(r'''Pa''')
        if not crit_toe.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current critical bed shear stress for deposition at bottom is* ', crit_toe, '*Pa*')
    except:
        st.write('*Not a number !!! try again !!*')

    try:
        crit_tod = st.text_input('5. Critical bed shear stress for erosion at bottom : ', 'Add a value')
        st.latex(r'''Pa''')
        if not crit_tod.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current critical bed shear stress for erosion at bottom is *', crit_tod , '*Pa*')
    except:
        st.write('*Not a number !!! try again !!*')
     
    try:
        M = st.text_input('6. Sediment size-depended coefficient : ', 'Add a value')
        #st.latex(r'''''')
        if not M.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current sediment size-depended coefficient is* ', M)
    except:
        st.write('*Not a number !!! try again !!*')
    
    try:
        v = st.text_input('7. Kinematic viscosity coefficient : ', 'Add a value')
        st.latex(r'''m^2/s''')
        if not v.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current Kinematic viscosity coefficient is *', v)
    except:
        st.write('*Not a number !!! try again !!*')
    
    try:
        mass_dens = st.text_input('8. Mass density of water : ', 'Add a value')
        st.latex(r'''kg/m^3''')
        if not mass_dens.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current Mass density of water is* ', mass_dens, '*kg/m^3*')
    except:
        st.write('*Not a number !!! try again !!*')

    try:
        crit_FS = st.text_input('9. Critical Factor of Safty Value : ','Add a value')
        #st.latex(r'''kg/m^3''')
        if not crit_FS.isnumeric():
            raise Exception('Your value is not number type !!! Please try again !')
        st.write('*The current Critical Factor of Safty Value is *', crit_FS)
    except:
        st.write('*Not a number !!! try again !!*')