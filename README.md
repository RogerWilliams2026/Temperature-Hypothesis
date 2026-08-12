# ETL library For Handling Data Read From csv Files Into Pandas

## Created 15/07/2026 By Roger Williams

Automates most common ETL tasks.

Creates a folder structure in the project it is in when a ZIP file is extracted or a csv file is read

**Folder Structure:**

Data
\ExtractedFiles - extracted files from ZIP file  
 \OriginalFiles - original ZIP file  
 \CleanedFiles - ETL cleansed and prepared files copied into WorkingFiles  
 \WorkingFiles - csv files ready for use in analysis  
 \VisualisationFiles - user created files to visualisations

## Public Functions:

- funcCreateDirectories - creates the folder structure for the ETL library to use
- funcExtractZIPFile - extracts a ZIP file containing csv files use for analysis also runs:  
                                     funcCreateDirectories to make sure there are folders to use!
- funcReadExtractedFilesReturnDictionary - reads csv file(s) from ExtractedFiles and returns a dictionary  
                                     of dataframes with the KEY as the filename and the VALUE as the dataframe
- funcReadFileReturnDataFrame - reads a specific csv file and returns a DataFrame of the data also runs:  
                                                         funcCreateDirectories
- funcReadExtractedFileReturnDataFrame - reads a specific csv file from the ExtractedFiles folder and
  returns a DataFrame of the data
- funcGetStructure - displays the schema structure of passed DataFrame
- funcGetStatistics - displays basic statistics for the passed DataFrame
- funcGetUniqueValues - displays total unique values for each column in the passed DataFrame
- funcTransformValues - transform passed column(s) to another datatype returns transformed DataFrame
- funcFillMissingValues - fills missing values in passed column(s) with passed value(s) returns modified
  DataFrame
- funcFindRelatedColumns - finds related columns in passed DataFrame and returns a list of related columns

## Private functions:

funcGetSpaces - returns a string of spaces to make the column name length equal to the passed intLength

Order of Precedence:

funcExtractZIPFile - Extracts ZIP file into Data folder and keeps original in OriginalFiles Folder

or

funcReadFileReturnDataFrame - Reads a specific csv file and returns a DataFrame of the data
Note: this file is NOT already in the ExtractedFiled Folder
