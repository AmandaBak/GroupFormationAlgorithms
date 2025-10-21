import pandas as pd

# We start by loading the data
df_a = pd.read_excel("scr\Themegroup_wishes_a.xlsx")
print(df_a.columns)
print(df_a.iloc[0])
# len(df_a.columns)-1
print(df_a.info)