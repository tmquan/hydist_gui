import SessionState
import streamlit as st
import inspect

	

			

	

def dashboard(state):
	st.title("Dashboard page")
	for att in dir(state):
		value = getattr(state, att)
		if (not att[0].startswith('_')  and (value is not None)) and (not inspect.ismethod(att)):	
			st.header(att)
			valueDict = value.__dict__
			for key in valueDict.keys():
				st.write(key,valueDict[key])


	# for att in session.__dict__.keys():
	# 	session[att]


			
	if st.button("Clear Current SessionState"):
		del state				


		
	