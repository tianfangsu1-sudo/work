import pandas as pd

df = pd.read_excel("company_data.xlsx")


print(df)


print(df.head())
print(df.info())
print(df.describe())



#2. 索引和选择
print(df["廠商名稱"])
print(type(df["廠商名稱"]))
print(df[["廠商名稱", "地址"]])
print(type(df[["廠商名稱", "地址"]]))
print(df.loc[1, "廠商名稱"])
print(df.iloc[2, 1])
print(df[df["score"] > 80])
