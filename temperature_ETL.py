import streamlit as st
import pandas as pd
import seaborn as sns
import plotly as plt
#for sending dtTemp.info to variable
import io
import sys
import pathlib
#ETL library
import modETL_Library as modETL
import modGlobal

"""
  Created 28/07/2026 By Roger Williams
  
  ETL for temperature hypothesis
  
  uses global var dfTemperature for trnasformed/cleaned DataFrame
  
  DataFrame has these columns:
  
  date - day readings taken using fixed date range 16th June - 31st July for 2025 and 2026 
  tavg - average temperature
  tmin - minimum temperature
  tmax - maximum temperature
  prcp - precipitation (might be pointless)
  pres - atmospheric pressure 

  tmin/tmax will be transformed into int
  date will be transformed into datetime (pandas)
  tavg, prcp, pres will be transformed into float
  
  
  uses: modETL_Library for all transformations etc
  Note: modETL_Library is designed for the user to PASS a DataFrame to it this project has one in modGlobal which
        is used. Hence no dedicated DataFrame variable in this file!
  
"""

#VARS
dictWhat = dict()


#load data into global DataFrame.  
#modGlobal.dfTemperature = modETL.funcReadFileReturnDataFrame("birminghamtemperature_2022to2026_JuneToAugust.csv")
modGlobal.dfTemperature = modETL.funcReadFileReturnDataFrame("birminghamtemperature_01012000_15082026_edited.csv")
#save as working csv file
modETL.funcSaveDataFrameToWorkingFile(modGlobal.dfTemperature)

#remove 00:00 from date string as looking at the data there are no time values against the date value
modGlobal.dfTemperature = modETL.funcRemoveTimeFromDateString(modGlobal.dfTemperature, "date")

#transform columns - first define new datatypes
dictWhat["date"] = "pandasdatetime"
dictWhat["tavg"] = "float64"
dictWhat["pres"] = "float64"
dictWhat["tmax"] = "int64"
dictWhat["tmin"] = "int64"

#transform!
modGlobal.dfTemperature = modETL.funcTransformValues(modGlobal.dfTemperature,dictWhat)


modETL.funcSaveDataFrameToCleanedFile(modGlobal.dfTemperature)

