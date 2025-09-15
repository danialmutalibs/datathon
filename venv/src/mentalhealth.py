#import important libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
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
import plotly.graph_objects as go
import warnings
warnings.filterwarnings("ignore")

init(autoreset=True)

Data1 = pd.read_csv(r"C:\Users\user\Desktop\Datathon\Mental-Health-EDA-Prediction\src\dataset\1-mental-illnesses-prevalence.csv")
Data2 = pd.read_csv(r"C:\Users\user\Desktop\Datathon\Mental-Health-EDA-Prediction\src\dataset\3-adult-population-covered-in-primary-data-on-the-prevalence-of-major-depression.csv")
df1 = pd.DataFrame(Data1)

# Load the CSV file
file_path = r"C:\Users\user\Desktop\Datathon\Mental-Health-EDA-Prediction\src\dataset\3-adult-population-covered-in-primary-data-on-the-prevalence-of-major-depression.csv"
data = pd.read_csv(file_path)

# Create a bar plot for Major depression by Entity
fig = go.Figure(data=go.Bar(
    x=data['Entity'], 
    y=data['Major depression']
))

# Show the plot in the browser
fig.show()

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