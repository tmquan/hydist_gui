import SessionState
import streamlit as st
import inspect
import pandas as pd
import os
					
def write(session):
	st.title("Dashboard Page")
	
		# st.write("--------------------Data_2D--------------------")
		# st.write("--------------------Parameters--------------------")
		# # st.write("Partical Density : ", session.particlesDensity)
	Name = {"critTod" : "Critical bed shear stress for erosion at bottom",
			"critToe" : "Critical bed shear stress for deposition at bottom",
			"critFS" : "Critical Factor of Safty Value",
			"dm" : "Mean diameter of particle",
			"epsilon" : "Void ratio of sediment",
			"M" : "Sediment size-depended coefficient",
			"massDensity" : "Mass density of water",
			"particlesDensity" : "Mean mass density of particles",
			"Nuy" : "Kinematic viscosity coefficient" 
	}
	count = 0
	for ses in session.__dict__.keys():
		count+=1
		st.write(str(count), ".", Name[ses], " : ", session.__dict__[ses])
	# st.write(session.__dict__)


	# for att in session.__dict__.keys():
	# 	session[att]


			
	if st.button("Clear Current State"):
		pid = os.fork()
		if pid:	
			os.kill(pid, signal.SIGSTOP) 
			info = os.waitpid(pid, os.WSTOPPED)
			stopSignal = os.WSTOPSIG(info[1])
			os.kill(pid, signal.SIGCONT)
		else:
			os.kill(os.getpid())

			


		
	