import pandas as pd

# File load karna
df = pd.read_csv("wjp_rule_of_law_2021_historical.csv")

# Step 1: Pehle 8 columns remove karna
df = df.drop(df.columns[:8], axis=1)

# Step 2: Empty rows remove karna (jinmein 1 ya usse kam non-empty values hain)
df = df.dropna(thresh=2)

# Step 3: Index reset karna (optional)
df = df.reset_index(drop=True)

# Step 4: Cleaned file save karna
df.to_csv("wjp_rule_of_law_cleaned.csv", index=False)

print("✅ Removed first 8 empty columns and all mostly empty rows successfully!")
