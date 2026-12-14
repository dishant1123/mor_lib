import matplotlib.pyplot as plt 
import pandas as pd  
import seaborn as sns

# join plot  : 
"""
df =sns.load_dataset('tips')  # already  data set upload in seaborn  library 
print(df.head())

sns.jointplot(
    x="total_bill",
    y="tip",
    data=df,
    kind="hist",
    color="g",
    hue="sex"    
)
plt.title("joint plot")
plt.show()
"""

# pair plot :

df =sns.load_dataset('tips')  # already  data set upload in seaborn  library 
print(df.head())

sns.pairplot(
    data=df,
    hue="sex",
    palette="husl",
    diag_kind="hist",
    kind="scatter"
    
)
plt.title("pair plot")
plt.show()