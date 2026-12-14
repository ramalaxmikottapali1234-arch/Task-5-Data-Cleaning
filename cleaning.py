import pandas as pd

# 1. Load dirty data
df = pd.read_csv('dirty_data.csv')
print(f"Original rows: {len(df)}")

# 2. Remove duplicates - Swati Rule: No duplicate rows
df = df.drop_duplicates()
print(f"After removing duplicates: {len(df)}")

# 3. Set aside missing Purchase_Date - Do NOT guess - Swati Rule
missing_date = df[df['Purchase_Date'].isna()]
df_clean = df[df['Purchase_Date'].notna()].copy()
print(f"Set aside missing date: {len(missing_date)}")

# 4. Set aside missing APMC Price - Do NOT guess price
missing_apmc = df_clean[df_clean['APMC_Price'].isna()]
df_clean = df_clean[df_clean['APMC_Price'].notna()].copy()
print(f"Set aside missing APMC price: {len(missing_apmc)}")

# 5. Missing Farmer_Code - Match by Mobile, Never by Name Only
# Here we just list them - do not fill by guessing
missing_code = df_clean[df_clean['Farmer_Code'].isna()]
print(f"Missing Farmer Code rows: {len(missing_code)}")
print("Match these by Mobile Number only:")

# 6. Calculate Price Difference - Amount + Percentage - Swati Rule
df_clean['Price_Diff_Amount'] = df_clean['APMC_Price'] - df_clean['Price_Paid']
df_clean['Price_Diff_Percent'] = (df_clean['Price_Diff_Amount'] / df_clean['APMC_Price'] * 100).round(2)

# 7. Calculate Payment Delay - Payment_Date - Purchase_Date
df_clean['Purchase_Date'] = pd.to_datetime(df_clean['Purchase_Date'])
df_clean['Payment_Date'] = pd.to_datetime(df_clean['Payment_Date'], errors='coerce')
df_clean['Payment_Delay_Days'] = (df_clean['Payment_Date'] - df_clean['Purchase_Date']).dt.days

# 8. Save cleaned data
df_clean.to_csv('clean_data.csv', index=False)
missing_date.to_csv('set_aside_missing_date.csv', index=False)
missing_apmc.to_csv('set_aside_missing_apmc.csv', index=False)

print(f"Clean rows saved: {len(df_clean)}")
print("Done! Files created: clean_data.csv")
print("Decision Log Rules Applied - Swati Madam Approved")
