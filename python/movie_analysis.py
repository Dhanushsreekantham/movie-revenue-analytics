import pandas as pd
import matplotlib.pyplot as plt

# Load data from CSV (safe & simple)
df = pd.read_csv("data/telugu_movies.csv")
df.columns = df.columns.str.strip().str.lower()



# Create profit column
df["profit"] = df["collection"] - df["budget"]

# 1. Budget vs Collection (Scatter)
plt.figure()
plt.scatter(df["budget"], df["collection"])
plt.xlabel("Budget (Crores)")
plt.ylabel("Collection (Crores)")
plt.title("Budget vs Collection")
plt.savefig("visuals/budget_vs_collection.png")
plt.close()

# 2. Hit vs Flop Distribution
df["verdict"].value_counts().plot(kind="bar")
plt.xlabel("Verdict")
plt.ylabel("Number of Movies")
plt.title("Hit vs Flop Distribution")
plt.savefig("visuals/hit_vs_flop.png")
plt.close()

# 3. Top 5 Profitable Movies
top_profit = df.sort_values(by="profit", ascending=False).head(5)
plt.figure()
plt.bar(top_profit["name"], top_profit["profit"])
plt.xticks(rotation=45, ha="right")
plt.ylabel("Profit (Crores)")
plt.title("Top 5 Profitable Movies")
plt.tight_layout()
plt.savefig("visuals/top_profitable_movies.png")
plt.close()

print("Python analysis completed successfully")
