import pandas as pd

# Load dataset
df = pd.read_csv("data/Dataset.csv")

# Remove rows with missing cuisine values
df = df.dropna(subset=["Cuisines"])

# Split multiple cuisines into individual rows
cuisine_series = df["Cuisines"].str.split(", ").explode()

# Total number of restaurants
total_restaurants = len(df)

# Count each cuisine
cuisine_counts = cuisine_series.value_counts()

# Get top 3 cuisines
top_3 = cuisine_counts.head(3)

# Calculate percentage
percentage = (top_3 / total_restaurants) * 100

# Save results to output file
with open("output/results.txt", "w") as file:
    file.write("Top 3 Most Common Cuisines\n")
    file.write("--------------------------\n")
    for cuisine in top_3.index:
        file.write(
            f"{cuisine}: {top_3[cuisine]} restaurants "
            f"({percentage[cuisine]:.2f}%)\n"
        )

# Print results
print("Top 3 Most Common Cuisines:")
for cuisine in top_3.index:
    print(
        f"{cuisine}: {top_3[cuisine]} restaurants "
        f"({percentage[cuisine]:.2f}%)"
    )
print("\nAnalysis Completed Successfully ✔")
