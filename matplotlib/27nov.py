import  pandas as pd 
import  matplotlib.pyplot as plt
import  numpy as np

# sub  plot  : line plot  , barplot , pie ,barh 

df=pd.read_csv("matplotlib/sample_superstore.csv")

"""plt.figure(figsize=(10,10)) 

plt.subplot(2,2,1)  # 2,2 ,0   2,2,1  2,2,2 2,2,3  
plt.plot(
    df['Sales'],
    df['Quantity'],
    marker='o',
    color='red',
    linestyle='--'
    
)
plt.title("sales vs profit")

plt.subplot(2,2,2)
plt.bar(
    df['Region'],
    df['Sales'],
    color='green',
    width=0.5
)
plt.title("region vs profit")

plt.subplot(2,2,3)
plt.pie(
    df['Sales'],
    labels=df['Region'],
    autopct='%1.1f%%'
)
plt.title("region vs profit  pie")

plt.subplot(2,2,4)
plt.barh(
    df['Category'],
    df['Sales'],
    color='blue',
    height=0.5
)
plt.title("category vs profit  barh") 
plt.tight_layout()
plt.suptitle("SALES DASHBOARD")
plt.show()
"""

# scatter plot  : 
"""
plt.figure(figsize=(10,10))

plt.scatter(
    df['Sales'],
    df['Profit'],
    s=100,
    alpha=0.5    
)
plt.xlabel("sales")
plt.ylabel("profit")
plt.title("sales vs profit")
plt.show()
"""

"""
fig,ax =plt.subplots(2,2,figsize=(12,8))

ax[0,0].plot(df['Month'],df['Sales'],color="red")
ax[0,0].set_title("sales vs month")
ax[0,0].set_xlabel("Month")
ax[0,0].set_ylabel("Sales")

ax[0,1].bar(df['Category'],df['Sales'],color="pink")
ax[0,1].set_title("cat vs sales")
ax[0,1].set_xlabel("cat")
ax[0,1].set_ylabel("sales")

ax[1,0].pie(df['Profit'],labels=df['Category'],autopct="%1.1f%%")
ax[1,0].set_title("Profit vs category pie chart")

ax[1,1].scatter(df['Sales'],df['Profit'],color="blue",s=50,alpha=0.5)
ax[1,1].set_title("Profit vs sales scatter chart")
ax[1,1].set_xlabel("Sales")
ax[1,1].set_ylabel("Profit")

plt.tight_layout()
plt.show()
"""



