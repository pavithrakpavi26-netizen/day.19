import pandas as pd
data={
    "customer_ID": ["101", "102", "103", "104", "105"],
    "Name": ["sneha", "preeti", "pavithra", "sanjana", "Darshini"],
    "purchase":[5000,2000,3000,4000,2500]
}
df = pd.DataFrame(data)
print(df)
print(df.duplicated())
print(df[df.duplicated()])
df_clean =  df.drop_duplicates()
print(df_clean)
print(df.duplicated(subset="customer_ID"))
print(df.drop_duplicates())
print(df.drop_duplicates(keep="last"))
print(df.drop_duplicates(keep=False))