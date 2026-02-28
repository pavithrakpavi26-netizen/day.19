import pandas as pd
data={
    "Name": ["sneha", "preeti", "pavithra", "sanjana", "Darshini"],
    "Marks":["50","80","79","90","89"]
}
df = pd. DataFrame(data)
print(df.dtypes)

df["Marks"] = df["Marks"].astype(int)
print(df.dtypes)
print(df["Marks"].mean())

data = { 
    "joining_Date":["2024-06-10","2024-06-11","2024-06-12","2024-06-13","2024-06-14"],
}

df = pd.DataFrame(data)
print(df.dtypes)

df["joining_Date"] = pd.to_datetime(df["joining_Date"])
print(df.dtypes)
print(df["joining_Date"].dt.year
      )
data = {
    "salary":["50000","60000","55000","70000","65000"]

}
df = pd.DataFrame(data)
print(df.dtypes)
df["salary"] = pd.to_numeric(df["salary"], errors='coerce')