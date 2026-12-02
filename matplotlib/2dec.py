import  matplotlib.pyplot as plt 
import pandas as pd 
import numpy as np 
import seaborn as sns

df =pd.read_csv("matplotlib/sample_superstore.csv")

df['Order Date']=pd.to_datetime(df['Order Date']) # 
df['Month']=df['Order Date'].dt.to_period('M') # 

monthly_wise =df.groupby("Month")['Sales'].sum()  # nov ----->sales  ---->56000
print(monthly_wise)

X=np.arange(len(monthly_wise))  # [0 1 ....47]  
slope,intercept =np.polyfit(X,monthly_wise.values,1)
trend = slope*X +intercept   # y  = mx +c 
"""
# regression  line  :  y = mx +c    -----> slope   ,  intercept  
"""
plt.figure(figsize=(10,6))
plt.style.use("ggplot")
# plt.style.use("dark_background")
plt.plot(
    monthly_wise.index.astype(str),
    monthly_wise.values,
    color="red",
    label="monthly sales",
    marker="o",
    linewidth=2
)

plt.plot(
    monthly_wise.index.astype(str),
    trend,
    color="blue",
    label="trend line",
    marker="o",
    linewidth=2,
    linestyle="--"
)
plt.annotate(
    "highest values",
    xy=(17, 56000),  # calculate the  highest  month  index and  sales value 
    xytext=(20, 60000),
    arrowprops=dict(arrowstyle='->', color='black'),
    fontsize=12,
    color='red'
)

plt.title("monthly sales trend line")
plt.xlabel("month")
plt.xticks(rotation=45)
plt.ylabel("sales")
plt.legend()
# plt.grid()
plt.savefig("trend_line.png",dpi=300)
plt.show()


"""
monthwise  sales   -----> regession  line  : y =mx +c   -----> annotate : 
1. higest sales month : 17-jan ----> 56000 
2. -------> 

month_wise  

1-14     450000 
2-14     470000 



highest_index : 2017-11
higest _value : 1125000  
"""

