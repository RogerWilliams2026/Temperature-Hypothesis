import streamlit as st
import pandas as pd
import seaborn as sns
import plotly as plt
#for sending dtTemp.info to variable
import io
import sys
import pathlib 

#Created 26/07/2026 By Rogeer Williams
# 
# shows each type of streamlit widget
# 
# - button
# - text input
# - text input multi line
# - number input
# - slider
# - columns
# - sidebar
# - radio 
# - checkbox
# - container
#
# - file uploader!
#
#
# file uploader parameters:
# label	- Text shown above the uploader (can include markdown)
# type	- Restricts allowed file extensions can be single or list []
# accept_multiple_files	- Accepts one file, many files, or a directory upload
# key	- Stable widget identity
# help	- Tooltip for extra guidance
# on_change	- Callback that runs when the selection changes
# disabled	- Prevents interaction
# label_visibility	- Shows or hides the label
# max_upload_size	- Limits file size for this widget
# width	- Controls layout width
# 
#
#
#
#
#



#VARS

objFile = None

#controls
btnButton1 = None
btnButton2 = None
txtText1 = None
txtText2 = None
txtTextMulti = None
nbrNumber = None
sldSlider = None
cmbOptions = None
radRadioButtons1 = None
radRadioButtons2 = None
chkCheckBox1 = None
chkCheckBox2 = None
conContainer = None
tabTab1 = None
tabTab2 = None
tabTab3 = None
objTab1Select = None

#for filtering
lstColumns = list()

#streamlit columns
colA = None
colB = None
colC = None

#for control selection 
objSelectedColumn = None
objUniqueValues = None
objSelectedValue = None
#chart X/Y values
objX = None
objY = None

#dataframes
dfTemp = None
dfFiltered = None

#for expander sections
lstItems = ["Section 1", "Section 2", "Section 3"]
intNum = 0

#for sending .info() to variable
stdOriginal = None
stdNew = None




#functions
def funcButton1Click():
    st.info("Button Clicked!")


def funcButton2Click():
    st.info("Sidebar Button Clicked!")

# Function to load custom CSS
def funcLoadCSS(fileName):
    with open(fileName) as fileCSS:
        st.markdown(f"<style>{fileCSS.read()}</style>", unsafe_allow_html=True)


#******** main code ********

# Load the CSS file
funcLoadCSS( pathlib.Path("assets/style.css") )


#create button
btnButton1 = st.button("Click Me!",on_click= funcButton1Click)


#init streamlit dashboard 
st.title("Lets See All The Widgets!")


#lets get the user to pick a csv file then show the contents in a pandas dataframe!

objFile = st.file_uploader("Choose A CSV File", type="csv", width=400)

#did user pick a file?
if objFile is not None:
   #load into pandas
   #Note: the object has the full path
   dfTemp = pd.read_csv(objFile)
   
   #add sub title
   st.subheader("DataFrame Structure:")
   # save the original stdout
   stdOriginal = sys.stdout

   # create a StringIO object to capture output
   stdNew = io.StringIO()
   sys.stdout = stdNew # Redirect stdout to StringIO

   # pandas prints schema info to stdout
   dfTemp.info()

   # restore original stdout
   sys.stdout = stdOriginal

   # retrieve the captured output as a string
   captured_output = stdNew.getvalue()
   st.text(captured_output)
   
   #add sub title
   st.subheader("Contents Of DataFrame:")
   #show dataframe
   st.dataframe(dfTemp)

   st.subheader("Filter Data")
   #get columns   
   lstColumns = dfTemp.columns.tolist()

   #create combobox
   objSelectedColumn = st.selectbox("Choose Data Column:",lstColumns)
   
   if objSelectedColumn is not None:
      #get unique values for column
      objUnique = dfTemp[objSelectedColumn].unique()

      #show combobox for values
      objSelectedValue = st.selectbox("Select Value", objUnique)
  
      #create all values checkbox
      chkCheckBox2 = st.checkbox("All Values", value=False)
    
      #filter dataframe  
#      dfFiltered = dfTemp[ dfTemp[objSelectedColumn] == objSelectedValue]
      
      #show filtered dataframe
      st.write(dfFiltered)

      #plot data
      st.subheader("Plot Of Data:")
      
      #configure plot
      objX = st.selectbox("Select Column To Use For X Axis:", lstColumns)
      objY = st.selectbox("Select Column To Use For Y Axis:", lstColumns)
  
      #filter dataframe  
      if chkCheckBox2 is not None:
         if chkCheckBox2:
            dfFiltered = dfTemp[ dfTemp[objX][objY]]            
         else:
            dfFiltered = dfTemp[ dfTemp[objSelectedColumn] == objSelectedValue]   
        
      #show button for chart creation
      if st.button("Plot Data!"):
         st.line_chart(dfFiltered.set_index(objX)[objY])       
            
   #create text input box
   txtText1 = st.text_input("Enter Text","",80)        
            
   #show text typed
   #Note: nedd TWO blank spaces BEFORE \n in order to move text to new line!         
   st.info("You Typed:  \n" + txtText1)         
   
   txtTextMulti = st.text_area("Enter A Lot Of Text!",height=200, width=800, max_chars=1000)
   
   #show entered text
   st.info("You Entered:  \n" + txtTextMulti)

   nbrNumber = st.number_input("Enter A Number Between 1 and 10:",min_value=1, max_value=10)

   #show entered number
   st.info("You Entered:  \n" + str(nbrNumber) )

   #create slider
   sldSlider = st.slider("Pick A Value!", min_value=1, max_value=100)

   #show selected number
   st.info("You Selected:  \n" + str(sldSlider) )   
    
   #show radio button group 
   radRadioButtons1 = st.radio("Click To Select!", ["One", "Two", "Three"])

   #show selected option
   st.info("You Selected:  \n" + str(radRadioButtons1) )     
   
   #show radio button group 
   radRadioButtons2 = st.radio("Click To Select!", ["One", "Two", "Three"], captions=["Number One", "Number Two", "Number Three"])

   #show selected option
   st.info("You Selected:  \n" + str(radRadioButtons2) )     

   #show checkbox
   chkCheckBox1 = st.checkbox("Click!", value=False)
   
   if chkCheckBox1 is not None:
      if chkCheckBox1:
         st.info("You Checked!") 
      else:
         st.info("You Unchecked!")      

   st.sidebar.title("Sidebar!")
   txtText2 = st.sidebar.text_input("Enter Text:", "",max_chars=20)
   btnButton2 = st.sidebar.button("Sidebar Button",on_click=funcButton2Click)
   cmbOptions = st.sidebar.selectbox("Pick An Option",["None","A", "B", "C"],index=0)
  
  
   #create Container
   conContainer = st.container(key="conContainer",border=True,height=400, width=800)

   for intNum, strItem in enumerate(lstItems):
      with conContainer.expander(f"{strItem}", expanded=False):
         st.write(f"This is the content for {strItem}")
         st.text_input("Enter something:", key=f"input_{intNum}")

   #create 3 columns 
   colA, colB, colC = conContainer.columns(3,gap="xxsmall",vertical_alignment="bottom")


   #check if combobox changed
   if cmbOptions is not None:
      
      if cmbOptions == "A":
         #add a title to each column
         colA.title = "Column A"
         #add button
         colA.button("Test A")
    
      if cmbOptions == "B":
         #add a title to each column
         colB.title = "Column B"
         #add button
         colB.button("Test B")
         
      if cmbOptions == "C":
         #add a title to each column
         colC.title = "Column C"
         #add button
         colC.button("Test C")         
                  


tabTab1, tabTab2, tabTab3 = st.tabs(["One","Two","Three"])
 
tabTab1.header = "First Tab"
tabTab1.subheader = "Contents:"
objTab1Select = tabTab1.selectbox("Pick Something:",options=["None","Item1", "item2"]) 

if objTab1Select != "None": 
   tabTab1.info( f"You chose: {objTab1Select}") 
