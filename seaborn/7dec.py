import  pandas as pd  
import matplotlib.pyplot as plt
import seaborn as sns

# box plot  : 
"""data = {
    'Department': [
        'IT', 'IT', 'IT', 'IT', 'IT',
        'HR', 'HR', 'HR', 'HR', 'HR',
        'Sales', 'Sales', 'Sales', 'Sales', 'Sales'
    ],
    'Salary': [
        25000, 30000, 35000, 40000, 50000,
        20000, 25000, 28000, 32000, 45000,
        22000, 27000, 30000, 38000, 60000
    ]
}
df = pd.DataFrame(data)
print(df)
"""
# box plot  -----> outlier  detected  
"""
IQR : Inter Quartile Range 

IQR = Q3 - Q1

Q1 = 25th percentile  ------> sales *0.25  
Q3 = 75th percentile  ------> sales *0.75
IQR = Q3 - Q1

lower_bound =Q1 - 1.5 * IQR
upper_bound =Q3 + 1.5 * IQR

outlier  ------> clip ----> lower ,  upper  
"""
"""sns.boxplot(x='Department',
            y='Salary', 
            data=df,
            showmeans=True,
            meanprops={"marker":"*"},
            hue='Department'
                       
            )
plt.title("Box plot")
plt.show()
"""

# violin plot  :

"""sns.violinplot(x='Department',
            y='Salary', 
            data=df,
            hue='Department'

            )
plt.title("violin plot")
plt.show()
"""

# heat map  : to know the  coorelation  of the data. 
"""
sales vs  profit  -------> 0.70 -----> positive  coorelation 

"""

df=pd.read_csv("matplotlib/sample_superstore.csv")  # df.corr 

result = df.corr(numeric_only=True) 

sns.heatmap(result, 
            annot=True, 
            cmap='coolwarm')    
plt.title("heatmap")
plt.show()
"""
coorealtion  value  :  1 -----> positive  coorelation
                       >.80  -----> positive  
                       >0.5  - 0.80  ----> moderate  positive  corr 
                       > 0.5   ----> neagative  

"""


