import pandas as pd

df = pd.read_csv('test.csv')
column_count = len(df.columns)
row_count = len(df.index)
mean_score = pd['score'].mean()

print(column_count,row_count,mean_score)