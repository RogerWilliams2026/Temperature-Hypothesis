import streamlit as st
import pandas as pd
import seaborn as sns
import plotly.express as px
import pathlib
import scipy.stats as stats
import matplotlib.pyplot as plt

#use custom module
import modGlobal
import modETL_Library as modETL
import nbformat
from matplotlib.ticker import MultipleLocator

#
#  Created 28/07/2026 By Roger Williams
#  
#  for temperature hypothesis
#  
#  uses global var dfTemperature for visualisations
#  
#

#VARS
radRadioButtons = None

conContainerMain = None
conContainerMainSub1 = None
conContainerMainSub2 = None
conContainerMainSub3 = None
conContainerMainSub4 = None
conContainerMainSub5 = None
conContainerMainSub6 = None
conContainerMainSub7 = None
conContainerMainSub8 = None
conContainerMainSub9 = None

expExpander1 = None
expExpander2 = None
expExpander3 = None
expExpander4 = None


col1Tab1 = None
col2Tab1 = None
col3Tab1 = None
col4Tab1 = None

col1Tab2 = None
col2Tab2 = None
col3Tab2 = None
col4Tab2 = None

col1Tab3 = None
col2Tab3 = None
col3Tab3 = None
col4Tab3 = None
col5Tab3 = None
col6Tab3 = None
col7Tab3 = None
col8Tab3 = None
col9Tab3 = None
col10Tab3 = None

col1Tab4 = None
col2Tab4 = None
col3Tab4 = None
col4Tab4 = None

col1Tab5 = None
col2Tab5 = None
col3Tab5 = None
col4Tab5 = None
col5Tab5 = None
col6Tab5 = None
col7Tab5 = None
col8Tab5 = None


tabTab1 = None
tabTab2 = None
tabTab3 = None
tabTab4 = None
tabTab5 = None
tabTab5 = None
tabHypothesis = None

txtText = None
figPlot = None
dictDataFrames = dict()
dictWhat = dict()
dictTransform = dict()
dfTemp = pd.DataFrame()
dfTemp2 = pd.DataFrame()
fltSkew = 0.0
fltKurtosis = 0.0
intYear = 0
intStartYear = 0
intEndYear = 0
intNum = 0

# Function to load custom CSS
def funcLoadCSS(fileName):
    with open(fileName) as fileCSS:
        st.markdown(f"<style>{fileCSS.read()}</style>", unsafe_allow_html=True)


#******** main code ********

#try and load csv from visualisation folder
dictWhat = modETL.funcReadVisualisationFilesReturnDictionary()

if dictWhat is None:
   quit;

modGlobal.dfTemperature = dictWhat["birminghamtemperature_2022to2026_JuneToAugust" + modGlobal.CNST_STR_FILENAME_APPEND_VISUALISATION + ".csv"] 
#transform date column to date
dictTransform["date"] = "pandasdatetime"
#transform!
modGlobal.dfTemperature = modETL.funcTransformValues(modGlobal.dfTemperature,dictTransform)
#sprinkle a little feature engineering to make better plots
modGlobal.dfTemperature["Year"] = modGlobal.dfTemperature["date"].dt.year
modGlobal.dfTemperature["month_label"] = modGlobal.dfTemperature["date"].dt.strftime("%d") + " " + modGlobal.dfTemperature["date"].dt.month_name()  

#get year min/max values
intStartYear = modGlobal.dfTemperature["Year"].min()
intEndYear = modGlobal.dfTemperature["Year"].max()

#init streamlit dashboard 
# Load the CSS file
funcLoadCSS(pathlib.Path("assets/css/style.css") )

#configure streamlit page
st.set_page_config(
   page_title = "Temperature Hypothesis",
   page_icon =":temperature:",
   layout = "wide",
   initial_sidebar_state = "expanded"
)
 
st.session_state.sidebar_state = 'expanded'
 
# if: @st.cache_data  - put before function means if run any results are reused i.e. on loading data

#key does NOT create a HTML id just a link to the current page session for reading current values e.g.
#st.session_state.<key name>
#useful if using mutiple widgets of the same type


st.title("Temperature Hypothesis Test")
st.subheader("Is It Summer Or A Heatwave?")

#create page controls container
conContainerMain = st.container(border=True, width="stretch", key="conMain", height="stretch" ) #height=780

#create sidebar
st.sidebar.title("Analysis Options",width="content",anchor="left")

#add radio button group for options
radRadioButtons = st.sidebar.radio("Select:", ["Overview", "Hypothesis"])

#populate container with page controls
if radRadioButtons == "Overview":
   conContainerMain.info("Overview")  
   # conContainerMain.markdown("<div style='background-color:#222; color:#00FF00; padding:10px; border-radius:5px;'>"
   #  "This is green text on a dark background"
   #  "</div>",
   #  unsafe_allow_html=True)
   conContainerMain.markdown("### What Validates This Test?")
   conContainerMain.write("This test came about after the Met office declared the first heatwave. Was it **really** a heatwave? The event lasted"
                          "for four days, then temperatures seemed to cool slightly (but not by much), then same happened again the next week.")
   conContainerMain.write("Hmmmm.. I thought is this a 'coincidence' that two heatwaves occur back-to-back or is it simply Summer?")
   conContainerMain.write(" ")
   conContainerMain.write("On the 'Hypothesis' page I dig deep into the data and attempt to answer this question!")
 
   
else:
   conContainerMain.info("Hypothesis")  
   
   #create tab control which houses containers for the tab data (split into columns!)
   
   tabTab1, tabTab2, tabTab3, tabTab4, tabTab5, tabTab6 = conContainerMain.tabs([
       f"Basic Plots {modGlobal.dfTemperature['Year'].min()}/{modGlobal.dfTemperature['Year'].max()}", 
       f"Deeper Plots {modGlobal.dfTemperature['Year'].min()}/{modGlobal.dfTemperature['Year'].max()}", 
       f"Tests {modGlobal.dfTemperature['Year'].min()}/{modGlobal.dfTemperature['Year'].max()}", 
       "6 Year Analysis Plot","6 Year Data Tables","Conclusion"    
   ])
          
      
   
#******tab 1*******  
   
   #create sub container for plots for col 2 tab 1
   conContainerMainSub1 = tabTab1.container(border=False,width="stretch",height=modGlobal.CNST_INT_CONTAINTER_HEIGHT, key="conTab1")
   conContainerMainSub2 = conContainerMainSub1.container(border=True,width="stretch",height=40, key="conTab1Title")
   conContainerMainSub3 = conContainerMainSub1.container(border=True,width="stretch",height=modGlobal.CNST_INT_INNER_CONTAINTER_HEIGHT)
   #create columns for charts
   col1Tab1, col2Tab1 = conContainerMainSub3.columns(2, gap="xsmall")   

   #conContainerMainSub2.error("Average Temperature Values June To August For 6 Years!")
    
   #configure column 1
   conContainerMainSub2.write("Average Temperature Values June To August For 6 Years!")
   #create plot
   dfTemp = modGlobal.dfTemperature.copy()
   intYear = 0
   intNum = 1

   #print first 3 dataframes in each column 
   for intYear in range(intStartYear,intEndYear +1):
       #show data tables for each year in the data
       dfTemp = modGlobal.dfTemperature.loc[ modGlobal.dfTemperature["date"].between(pd.Timestamp(f"{intYear}-06-01"), pd.Timestamp(f"{intYear} -08-31")) ,["date","tmin","tmax","tavg","Year"] ]            
       #filter for intYear
       dfTemp = dfTemp.loc[ dfTemp["date"].between(pd.Timestamp(f"{intYear}-06-01"), pd.Timestamp(f"{intYear}-08-31")) ,["date","tmin","tmax","tavg","Year"] ] 
      
       fig = px.area(
             dfTemp,
             x="date",
             y="tavg",
             markers=True,
             height=280,
             width=260,
             title=f"Average Temperature Values June To August For {intYear}"
          )      
 
       #set axis labels   
       fig.update_layout(xaxis_title="Date", yaxis_title="Average Temperature", template="plotly_dark")  
 
       #attempt to centre title    
       fig.update_layout(title_x = 0.13)  
       
       if intYear > intStartYear +2:
          col2Tab1.plotly_chart(fig, use_container_width=True)
          #create expander and populate with dataframe
          expExpander1 = col2Tab1.expander("Show Data Table",key=f"expTab1-{intNum}")
          expExpander1.dataframe(dfTemp[["date","tmin","tmax","tavg"] ])
       else:
          col1Tab1.plotly_chart(fig, use_container_width=True)
          #create expander and populate with dataframe
          expExpander1 = col1Tab1.expander("Show Data Table",key=f"expTab1-{intNum}")
          expExpander1.dataframe(dfTemp[["date","tmin","tmax","tavg"] ])          
          
       intNum += 1

   #configure column 2
   #col2Tab1.error("Average Temperature Values June To August  For 2025 and 2026")

   # #create combined plot for 2025 and 2026
 

   # fig = px.line(
   #    dfTemp2,
   #    x="month_label",
   #    y="tavg",
   #    color="Year",
   #    markers=True,
   #    height=280,
   #    title="Average Temperature Values June To August  For 2025 and 2026"
   # )

   # fig.update_xaxes(type="category")
   # fig.update_layout(xaxis_title="Day of Month", yaxis_title="Average Temperature")
   
   # col2Tab1.plotly_chart(fig, use_container_width=True)
  
  
   # #move down 2 lines so chart in line woth 2nd chart in col 1!
   # col2Tab1.write("  ")
   # col2Tab1.write("  ")
   # col2Tab1.write("  ")

  
  
   # fig = px.histogram(
   #    dfTemp2,
   #    x="month_label",
   #    y="tavg",
   #    color="Year",
   #    height=280,
   #    title="Average Temperature Values June To August  For 2025 and 2026", marginal="box"
   # )

   # fig.update_xaxes(type="category")
   # fig.update_layout(xaxis_title="Day of Month", yaxis_title="Average Temperature", template="plotly_dark") 
   # col2Tab1.plotly_chart(fig, use_container_width=True)

#******tab 2*******  

   #create sub container for plots for col 1 tab 2
   conContainerMainSub3 = tabTab2.container(border=False,width="stretch",height=modGlobal.CNST_INT_CONTAINTER_HEIGHT, key="conTab2")
   conContainerMainSub4 = conContainerMainSub3.container(border=True,width="stretch", height=40, key="conTab2Title")
   conContainerMainSub5 = conContainerMainSub3.container(border=True,width="stretch",height=modGlobal.CNST_INT_INNER_CONTAINTER_HEIGHT)
   #create columns for charts
   col1Tab2, col2Tab2 = conContainerMainSub5.columns(2, gap="xsmall")  
       
   conContainerMainSub4.write(f"Q-Q Plots June To August For{modGlobal.dfTemperature['Year'].min()}/{modGlobal.dfTemperature['Year'].max()}") 
   
   
   #print first 3 dataframes in each column 
   for intYear in range(intStartYear,intEndYear +1):   
       dfTemp = modGlobal.dfTemperature[ modGlobal.dfTemperature["Year"] == intYear ]
       #create Q-Q plot
       fig, axis = plt.subplots(figsize=(14,11))
       plt.style.use("dark_background")

       stats.probplot(dfTemp["tavg"], dist="norm", plot=axis)
       #set title and font size
       axis.set_title(f"Q-Q Plot For Average Temperature June To August For {intYear}")
       axis.title.set_fontsize(20)
       axis.set_xlabel(f"Q-Q Plot For Average Temperature {intYear}")
       axis.set_ylabel("Theoretical Quantiles")
       #set axis ticks seems to be a fixed fraction of maximum value e.g. trial and error!
       axis.yaxis.set_minor_locator(MultipleLocator(0.5))
       axis.tick_params(axis='y', which='minor', length=4, width=1.2)
       
       if intYear > intStartYear +2:
          #show plot
          col2Tab2.pyplot(fig, use_container_width=True)
          #create shapiro wilk test
          shapiro_stat, shapiro_probability = stats.shapiro(dfTemp["tavg"])
          col2Tab2.write(f"Shapiro Wilk Test Probability: {shapiro_probability:.2f}")
          col2Tab2.write("If < 0.05 (alpha) Hypothesis Zero NOT met")
          col2Tab2.write("If > 0.05 (alpha) Hypothesis Zero MET") 
       else:
          #show plot
          col1Tab2.pyplot(fig, use_container_width=True)
          #create shapiro wilk test
          shapiro_stat, shapiro_probability = stats.shapiro(dfTemp["tavg"])
          col1Tab2.write(f"Shapiro Wilk Test Probability: {shapiro_probability:.2f}")
          col1Tab2.write("If < 0.05 (alpha) Hypothesis Zero NOT met")
          col1Tab2.write("If > 0.05 (alpha) Hypothesis Zero MET")             
   
   
 #******tab 3*******    
            
   #create sub container in tab 3
   conContainerMainSub6 = tabTab3.container(border=False,width="stretch",height=modGlobal.CNST_INT_CONTAINTER_HEIGHT, key="conTab3")
   conContainerMainSub7 = conContainerMainSub6.container(border=True,width="stretch", height=40, key="conTab3Title")
   conContainerMainSub8 = conContainerMainSub6.container(border=True,width="stretch",height=modGlobal.CNST_INT_INNER_CONTAINTER_HEIGHT)
   #create columns for charts
   col1Tab3, col2Tab3 = conContainerMainSub8.columns(2, gap="xsmall")  
 
   conContainerMainSub7.write(f"Average Temperature Values June To August For{modGlobal.dfTemperature['Year'].min()}/{modGlobal.dfTemperature['Year'].max()}") 
    
   #configure column 1

   #print first 3 dataframes in each column 
   for intYear in range(intStartYear,intEndYear +1):  
       #compare inyear data with current year data
       dfTemp = modGlobal.dfTemperature.loc[ modGlobal.dfTemperature["date"].between(pd.Timestamp(f"{intYear}-06-01"), pd.Timestamp(f"{intYear}-08-31")) ,["tavg"] ] 
       dfTemp2 = modGlobal.dfTemperature.loc[ modGlobal.dfTemperature["date"].between(pd.Timestamp(f"{intEndYear}-06-01"), pd.Timestamp(f"{intEndYear}-08-31")) ,["tavg"] ] 
      
       statUValue, statPValue = stats.ttest_ind(dfTemp, dfTemp2, equal_var=False)  

       if intYear > intStartYear +2:  
          col2Tab3.write("  ")
          col2Tab3.markdown(f"### Parametric T-Test For June To August For {intYear}:")
          col2Tab3.write(f"Parametric Test P Value: {statPValue[0]:.2f}")
          col2Tab3.write(f"Parametric Test U P Value: {statUValue[0]:.2f}")
          
          col2Tab3.markdown(f"### Non Parametric T-Test For June To August For {intYear}:")
          statUValue, statPValue = stats.mannwhitneyu(dfTemp, dfTemp2, alternative="two-sided")
          col2Tab3.write(f"Non Parametric Test P Value: {statPValue[0]:.2f}")
          col2Tab3.write(f"Non Parametric Test U Value: {statUValue[0]:.2f}")

          #get skew
          fltSkew = dfTemp["tavg"].skew()
          #get kurtosis
          fltKurtosis = dfTemp["tavg"].kurtosis()
         
          col2Tab3.markdown("### Skew and Kurtosis:")
          
          if fltSkew > 1:
                col2Tab3.write(f"Skew: {fltSkew:.2f} - Highly Positively Skewed Kurtosis: {fltKurtosis:.2f}")
          elif fltSkew < 0:    
                col2Tab3.write(f"Skew: {fltSkew:.2f} - Highly Negatively Skewed Kurtosis: {fltKurtosis:.2f}")
          else:
                col2Tab3.write(f"Skew: {fltSkew:.2f} - Approximately Symmetrical Kurtosis: {fltKurtosis:.2f}")             
       else:
           col1Tab3.write("  ")
           col1Tab3.markdown(f"### Parametric T-Test For June To August For {intYear}:")
           col1Tab3.write(f"Parametric Test P Value: {statPValue[0]:.2f}")
           col1Tab3.write(f"Parametric Test U P Value: {statUValue[0]:.2f}")
           
           col1Tab3.markdown(f"### Non Parametric T-Test For June To August For {intYear}:")
    
           statUValue, statPValue = stats.mannwhitneyu(dfTemp, dfTemp2, alternative="two-sided")
           col1Tab3.write(f"Non Parametric Test P Value: {statPValue[0]:.2f}")
           col1Tab3.write(f"Non Parametric Test U Value: {statUValue[0]:.2f}")
        
           #get skew
           fltSkew = dfTemp["tavg"].skew()
           #get kurtosis
           fltKurtosis = dfTemp["tavg"].kurtosis()
           col1Tab3.markdown("### Skew and Kurtosis:")
         
           if fltSkew > 1:
                 col1Tab3.write(f"Skew: {fltSkew:.2f} - Highly Positively Skewed Kurtosis: {fltKurtosis:.2f}")
           elif fltSkew < 0:    
                 col1Tab3.write(f"Skew: {fltSkew:.2f} - Highly Negatively Skewed Kurtosis: {fltKurtosis:.2f}")
           else:
                 col1Tab3.write(f"Skew: {fltSkew:.2f} - Approximately Symmetrical Kurtosis: {fltKurtosis:.2f}")           
          
 #******tab 4*******  
 
   #create sub container for tab 4
   conContainerMainSub4 = tabTab4.container(border=False,width="stretch",height=modGlobal.CNST_INT_CONTAINTER_HEIGHT)
   # #create columns for charts
  # col1Tab4, col2Tab4 = conContainerMainSub6.columns(2, gap="xsmall")  
  
   dfTemp = modGlobal.dfTemperature.copy()
   #dfTemp2 = modGlobal.dfTemperature.copy()
       
   #sprinkle some feature engineering     
   dfTemp["Year"] = dfTemp["date"].dt.year.astype(int)
   dfTemp["month_label"] = dfTemp["date"].dt.strftime("%d") + " " + dfTemp["date"].dt.month_name() 

   #select columns for plot
   dfTemp = dfTemp[ ["tavg","month_label","Year","date"] ]
    
   #create slider so user can set year range manually
   sldSelectedYear = conContainerMainSub4.slider(
      f"Select Year Range (From {dfTemp['Year'].min()} To {dfTemp['Year'].max()})",
      min_value=dfTemp["Year"].min(),
      max_value=dfTemp["Year"].max(),
      value=dfTemp["Year"].max(),
      step=1
   )

   # Filter data based on slider
   dfTemp_FilteredByYear = dfTemp[ dfTemp["Year"].between(dfTemp["Year"].min(), sldSelectedYear) ]
 
   fig = px.scatter_3d(
      dfTemp_FilteredByYear,
      x="Year",
      y="tavg",
      z="month_label",
      color="Year",
     # markers=True,
      height=580,
      title=f"Average Temperature Values June and July For 2022 To {sldSelectedYear}" 
   )

   fig.update_xaxes(type="category")
   fig.update_layout(xaxis_title="Day of Month", yaxis_title="Average Temperature")


   conContainerMainSub4.plotly_chart(fig, use_container_width=True, width="stretch", height="stretch")
 
       
 #******tab 5*******   
 
   #create sub container for tab 5
   conContainerMainSub8 = tabTab5.container(border=False,width="stretch",height=modGlobal.CNST_INT_CONTAINTER_HEIGHT)
    # #create columns for datatables
   col1Tab5, col2Tab5 = conContainerMainSub8.columns(2, gap="xsmall")  
   
   #print first 3 dataframes in each column 
   for intYear in range(dfTemp["Year"].min(),dfTemp["Year"].max() + 1):
       #show data tables for each year in the data
       dfTemp2 = modGlobal.dfTemperature.loc[ modGlobal.dfTemperature["date"].between(pd.Timestamp(f"{intYear}-06-01"), pd.Timestamp(f"{intYear} -08-31")) ,["date","tmin","tmax","tavg"] ] 
       
       if intYear in range(dfTemp["Year"].min() +3, dfTemp["Year"].max() +1):
          col2Tab5.write(f"Data Tables For June To August For {intYear}")
          col2Tab5.dataframe(dfTemp2,height=300)
       else:
          col1Tab5.write(f"Data Tables For June To August For {intYear}")
          col1Tab5.dataframe(dfTemp2,height=300)
       #column 2

