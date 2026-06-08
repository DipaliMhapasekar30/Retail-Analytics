import pandas as pd

# CHANGE THIS LINE: Remove the double dots and the extra slash
df = pd.read_csv('data/retail_sales_dataset.csv')

# The rest of your code stays exactly the same
clean_df = df.dropna()
clean_df.to_csv('data/clean_retail_sales.csv', index=False)

print("Data cleaning complete! File saved.")