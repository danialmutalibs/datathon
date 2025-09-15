#import important libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os
from colorama import Fore, Back, Style, init
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.model_selection import KFold
from sklearn.model_selection import cross_val_score
from sklearn import preprocessing
from sklearn import metrics
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from plotly.offline import init_notebook_mode
init_notebook_mode(connected=True)
import warnings
warnings.filterwarnings("ignore")

# This opens a new Command Prompt window and runs your script in that window
os.system('start cmd /k "python mentalhealth.py"')

init(autoreset=True)

Data1 = pd.read_csv(r"C:\Users\user\Desktop\Datathon\Mental-Health-EDA-Prediction\src\dataset\1-mental-illnesses-prevalence.csv")

df1 = pd.DataFrame(Data1)

def describe(df):
    
    
    variables = []
    dtypes = []
    count = []
    unique = []
    missing = []
    
    
    for item in df.columns:
        variables.append(item)
        dtypes.append(df[item].dtype)
        count.append(len(df[item]))
        unique.append(len(df[item].unique()))
        missing.append(df[item].isna().sum())
        
        output = pd.DataFrame({
        'variable': variables, 
        'dtype': dtypes,
        'count': count,
        'unique': unique,
        'missing value': missing
    })    
        
    return output

class color:
   BLUE = '\033[94m'
   BOLD = '\033[1m'
   END = '\033[0m'

   # Example print with bold, blue, and underlined text
print(Fore.BLUE + Style.BRIGHT + "\033[4m" + "The describe table of df1: Mental illness dataframe" + Style.RESET_ALL)
print(describe(df1))
print("\n")