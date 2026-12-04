import matplotlib.pyplot as plt
import  seaborn as sns 
import  pandas as pd 

"""
matplotlib  : basic  chart  use , more coding 
seaborn   : statstical  graph  use  , less coding 

2 type   : 
    1. figure level : 
Figure-Level Functions:
Definition: Figure-level functions create and manage the entire figure. They provide additional features such as automatic subplot creation, multiple charts, and grouping data into different categories.

Common functions:
- sns.relplot()
- sns.catplot()
- sns.displot()
- sns.jointplot()
- sns.pairplot()
    
2. axes level :
Axes-Level Functions:
Definition: Axes-level functions create a chart on a single Matplotlib Axes object. They allow you to draw one plot at a time and provide more control over individual charts.

Common functions:
- sns.scatterplot()
- sns.lineplot()
- sns.barplot()
- sns.countplot()
- sns.boxplot()
- sns.histplot()
- sns.heatmap()

"""

# line  plot  : 

"""data = {
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Sales': [12000, 15000, 14000, 18000, 22000, 25000]
}
df = pd.DataFrame(data)
sns.lineplot(x='Month', 
             y='Sales', 
             data=df,
             marker='o',
             color='red',
             linewidth=2
             )
plt.title("monthly_sales")
plt.grid(True) 
plt.legend(['Sales'])
plt.show() 
"""
# bar plot  : 
"""data = {
    'Department': ['HR', 'IT', 'Sales', 'Marketing', 'Finance'],
    'Employees': [20, 45, 35, 25, 30]
}
df = pd.DataFrame(data)
sns.barplot(x='Department', 
            y='Employees',
            data=df,
            palette='viridis'
            
            )
plt.title("Employees in each department")
plt.grid(True)
plt.show()
"""

#line plot using csv  file   :  
"""
yr  wise  sales   ------> line  plot   

2014    200000
2015    150000
2016    180000
2017    250000

"""

df=pd.read_csv("matplotlib/sample_superstore.csv")
print(df.head())
sns.lineplot(x='Order Date',
             y='Sales',
             data=df,
             marker='o',
             color='red',
             linewidth=2
             
             )
plt.show()