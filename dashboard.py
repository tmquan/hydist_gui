from genericpath import exists
import SessionState
import streamlit as st
import inspect
import pandas as pd
import os
import shutil

			
def write(session):
	st.title("Dashboard Page")
	
		# st.write("--------------------Data_2D--------------------")
		# st.write("--------------------Parameters--------------------")
		# # st.write("Partical Density : ", session.particlesDensity)
	Name_params = {
			## 	Params
     		"critTod" : "Critical bed shear stress for erosion at bottom",
			"critToe" : "Critical bed shear stress for deposition at bottom",
			"critFS" : "Critical Factor of Safty Value",
			"dm" : "Mean diameter of particle",
			"epsilon" : "Void ratio of sediment",
			"M" : "Sediment size-depended coefficient",
			"massDensity" : "Mass density of water",
			"particlesDensity" : "Mean mass density of particles",
			"Nuy" : "Kinematic viscosity coefficient",
	}
	
	Name_zip = {
		##	zip file
			"uploadFile": "Upload by a zip file for initial data ",
			# "listUploadedFiles"
	}
	
	Name_2D = {
			##	Initial map 2d
			"isTopoMap" : "Re-define Topography Map for 2D",
			"topoScalar": "Scalar of Topo Map was chosen",
			"topoData": "Data of Re-defined Topo Map",
			"isRoughMap": "Re-define Roughness Map for 2D",
			"roughScalar": "Scalar of Roughness Map was chosen",
			"roughData": "Data of Re-defined Roughness Map",
			"isViscoMap": "Re-define Viscosity Map for 2D",
			"viscoScalar": "Scalar of Viscosity Map was chosen",
			"viscoData": "Data of Re-defined Viscosity Map",
			"isFwMap": "Re-define Fw Map for 2D",
			"fwScalar": "Scalar of Fw Map was chosen",
			"fwData": "Data of Re-defined Fw Map",
			##	Boundaries 2D
			"isUpBndry": "Re-define Upper Boundary for 2D",
			"upBndryData": "Data of Re-defined Upper Boundary",
			"isBotBndry": "Re-define Bottom Boundary for 2D",
			"botBndryData": "Data of Re-defined Bottom Boundary",
			"isLeftBndry": "Re-define Left Boundary for 2D",
			"leftBndryData": "Data of Re-defined Left Boundary",
			"isRightBndry": "Re-define Right Boundary for 2D",
			"rightBndryData": "Data of Re-defined Right Boundary",
			##	sediment Boundaries
			"isFSUpBndry": "Re-define Upper Sediment Boundary for 2D",
			"fsUpBndryData": "Data of Re-defined SedimentUpper Boundary",
			"isFSBotBndry": "Data of Re-defined Sediment Upper Boundary",
			"fsBotBndryData": "Data of Re-defined Sediment Bottom Boundary",
			"isFSLeftBndry": "Re-define Left Sediment Boundary for 2D",
			"fsLeftBndryData": "Data of Re-defined Sediment Left Boundary",
			"isFSRightBndry": "Re-define Right Sediment Boundary for 2D",
			"fsRightBndryData": "Data of Re-defined Sediment Right Boundary"
	}
	
	st.header("I. "+ Name_zip["uploadFile"] + ": " + str(session.__dict__["uploadFile"]))
 	if session.__dict__["uploadFile"]:
		count = 0
		for i in session.__dict__["listUploadedFiles"]:
			count += 1
			st.write(str(count), ".", " : ", i)
   
  	st.header("II. Parameters of Calculating :")
	count = 0
	for i in Name_params.keys():
		if i in session.__dict__.keys():
  			count += 1
			st.write(str(count), ".", Name_params[i], " : ", session.__dict__[i])
	if count == 0:
		st.write("Nothing was re-defined !!!")
	
	# count = 0
	# for ses in session.__dict__.keys():
	# 	count+=1
	# 	st.write(str(count), ".", Name_params[ses], " : ", session.__dict__[ses])
	
	st.header("III. Maps of Calculating 2D:")
	count = 0
	for ses in Name_2D.keys():
		if ses in session.__dict__.keys():
			count+=1
			st.write(str(count), ".", Name_2D[ses], " : ", session.__dict__[ses])
	if count == 0:
		st.write("Nothing was re-defined !!!")

			
	if st.button("Clear Current State"):
		# pid = os.fork()
		# if pid:	
		# 	os.kill(pid, signal.SIGSTOP) 
		# 	info = os.waitpid(pid, os.WSTOPPED)
		# 	stopSignal = os.WSTOPSIG(info[1])
		# 	os.kill(pid, signal.SIGCONT)
		# else:
		# 	os.kill(os.getpid())
		for ses in session.__dict__.keys():
			session.__dict__[ses] = None
		
		dire = 'data/cache/'
		for f in os.listdir(dire):
			os.remove(os.path.join(dire, f))
	

			


		
	