"""
plt. style ():

"""
import  matplotlib.pyplot as plt
import pandas as pd
import  numpy as np 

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
plt.title("monthly sales trend line")
plt.xlabel("month")
plt.xticks(rotation=45)
plt.ylabel("sales")
plt.legend()
# plt.grid()
plt.savefig("trend_line.png",dpi=300)
plt.show()


# 
"""
linear reg  : y = mx + c

yrs_exp    salary 
0            25000 
1            30000 
2            35000
3            40000
4            45000
"""
