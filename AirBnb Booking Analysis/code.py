# -----------------------------------------
# Airbnb Booking Analysis (Fixed for your dataset)
# -----------------------------------------

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load dataset
df = pd.read_csv("data.csv", low_memory=False)

# Preview columns
print(df.columns)

# Clean up column names (remove spaces, lowercase, underscores)
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# Check again after renaming
print(df.columns)

# Fill missing values
if "reviews_per_month" in df.columns:
    df["reviews_per_month"].fillna(0, inplace=True)

# Clean price and service_fee columns (they have "$")
df["price"] = df["price"].astype(str).str.replace("$", "").str.replace(",", "").astype(float)
df["service_fee"] = df["service_fee"].astype(str).str.replace("$", "").str.replace(",", "").astype(float)

# Remove unrealistic prices (e.g., > $2000)
df = df[df["price"] < 2000]

# -----------------------------------------
# Exploratory Data Analysis
# -----------------------------------------

# Room type distribution
if "room_type" in df.columns:
    sns.countplot(data=df, x="room_type", palette="viridis")
    plt.title("Room Type Distribution")
    plt.show()
else:
    print("⚠️ 'room_type' column not found in this dataset.")

# Average price by neighbourhood group
if "neighbourhood_group" in df.columns:
    avg_price = df.groupby("neighbourhood_group")["price"].mean().sort_values()
    avg_price.plot(kind="bar", color="orange")
    plt.title("Average Price by Neighbourhood Group")
    plt.ylabel("Price ($)")
    plt.show()

# Top 10 neighbourhoods by listings
if "neighbourhood" in df.columns:
    top_neigh = df["neighbourhood"].value_counts().head(10)
    sns.barplot(x=top_neigh.values, y=top_neigh.index, palette="coolwarm")
    plt.title("Top 10 Neighbourhoods by Listings")
    plt.xlabel("Number of Listings")
    plt.show()

# Price distribution
sns.histplot(df["price"], bins=50, kde=True)
plt.title("Price Distribution")
plt.xlabel("Price ($)")
plt.show()

# -----------------------------------------
# Geographical Visualization
# -----------------------------------------
if "lat" in df.columns and "long" in df.columns:
    fig = px.scatter_mapbox(df.head(5000),
                            lat="lat", lon="long",
                            color="price", size="availability_365" if "availability_365" in df.columns else None,
                            hover_name="neighbourhood" if "neighbourhood" in df.columns else None,
                            mapbox_style="carto-positron",
                            zoom=9, height=600,
                            title="Airbnb Listings Map")
    fig.show()
