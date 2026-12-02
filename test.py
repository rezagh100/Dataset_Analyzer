import pandas as pd
df = pd.read_csv('data.csv')


x = df["Calories"].mean()

df = df.fillna(x,inplace=True)

print(df.info())