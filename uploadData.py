import SessionState as ss
import streamlit as st
import zipfile

def write(session):
	upload_file = st.file_uploader("Upload zip file of initial data")
	if upload_file is not None:
		st.write(upload_file)
		session.uploadFile = upload_file

		# 	parsing zip file
		newzip = zipfile.ZipFile(uploadFile, 'r')
			#TopoMap
		dataMapTopo = newzip.read('bandodosau.txt')
		fig_map_topo = px.imshow(np.transpose(dataMapTopo),
                                     labels=dict(color=" [m]"),
                                     origin='lower',
                                     width=500)
        st.plotly_chart(fig_map_topo)
		 

