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
- sns.relplot() ----> done 
- sns.catplot() ----> done 
- sns.displot() -----> done
- sns.jointplot()
- sns.pairplot()
    
2. axes level :
Axes-Level Functions:
Definition: Axes-level functions create a chart on a single Matplotlib Axes object. They allow you to draw one plot at a time and provide more control over individual charts.

Common functions:
- sns.scatterplot()
- sns.lineplot()  ----> done 
- sns.barplot()  -----> done 
- sns.countplot() -----> done 
- sns.boxplot()   ------> done  
- sns.histplot() -----> done 
- sns.heatmap()  ------> done 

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

"""
df=pd.read_csv("matplotlib/sample_superstore.csv")
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Year']= df['Order Date'].dt.year
yr_wise_sales = df.groupby('Year')['Sales'].sum().reset_index()
sns.lineplot(
            x='Year',
            y='Sales',
            data=yr_wise_sales,
            marker='o',
            color='red',
            linewidth=2
             
             )
plt.title("yr wise sales")
plt.grid(True)
plt.legend(['Sales'])
plt.show()

"""

# bar plot  using sample superstore  ------> sub category wise sales

"""
df=pd.read_csv("matplotlib/sample_superstore.csv")

subcat_sales =df.groupby('Sub-Category')['Sales'].sum().reset_index()
subcat_sales = subcat_sales.sort_values(by='Sales', ascending=False)

plt.figure(figsize=(14,10)) 
ax =sns.barplot(
            data=subcat_sales,
            x='Sub-Category',
            y='Sales',
            palette='viridis'
            
)
ax.bar_label(container=ax.containers[0],fmt='{:.2f}',padding=3) 
plt.xticks(rotation=45 )
plt.title("sub cat wise sales")
plt.legend(['Sales'])
plt.show()
"""
# count  plot :  cat vs  order 

"""df=pd.read_csv("matplotlib/sample_superstore.csv")

ax =sns.countplot(
    data=df,
    x='Sub-Category',
    order=df['Sub-Category'].value_counts().index,
    palette='viridis'
)
ax.bar_label(container=ax.containers[0],fmt='{:.2f}',padding=2) 
plt.xticks(rotation=45 )
plt.title("sub cat wise count")
plt.show()
"""

#dataset movies  use  : line plot  , bar plot  ,cout plot  


