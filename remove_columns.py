import pandas as pd

# File load karna
df = pd.read_csv("wjp_rule_of_law_2021_historical.csv")

# Pehle 8 columns delete karna
df = df.drop(df.columns[:8], axis=1)

# Cleaned file save karna
df.to_csv("wjp_rule_of_law_cleaned.csv", index=False)

print("✅ First 8 empty columns removed successfully!")
