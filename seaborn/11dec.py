import  pandas as pd 
import  matplotlib.pyplot as plt 
import  seaborn as sns 

#relplot , catpot   : 
"""
In Seaborn, relplot() (relational plot) is a figure-level function used to visualize statistical relationships between two variables using either scatter plots or line plots

"""

"""df =sns.load_dataset("tips") 
print(df.head())

sns.relplot(x="total_bill",
            y="tip",
            data=df, 
            hue ='sex' ,
            kind ="line"
            )
plt.show()
"""

# catplot  : 
"""
seaborn.catplot() is a figure-level function in Python Seaborn library used to visualize the relationship between a numerical variable and one or more categorical variables.
"""
"""
df =sns.load_dataset("tips") 
print(df.head())

sns.catplot(
    data=df,
    x='day',
    y='total_bill',
    kind ='bar',
    errorbar=None,
    hue='sex'
)
plt.show() 
"""

# displot  : frequency distribution ,data  distribution . sknewness 
"""
seaborn.displot() is a figure-level function in Python's Seaborn library used to visualize univariate or bivariate data distributions across a FacetGrid.
"""

df =sns.load_dataset("tips") 
print(df.head())

sns.displot(
    data=df,
    x='total_bill',
    kind='hist'  #   ----> freq distribution 
)
plt.show()