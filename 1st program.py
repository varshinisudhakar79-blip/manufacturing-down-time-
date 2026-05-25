#Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
# Replace with your file name
df = pd.read_excel("Manufacturing_Line_productivity.xlsx")

# Show first 5 rows
print(df.head())

# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Rename columns properly
df.rename(columns={
    'Start Time': 'Start_Time',
    'End Time': 'End_Time'
}, inplace=True)

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Convert time columns to string first
df['Start_Time'] = df['Start_Time'].astype(str)
df['End_Time'] = df['End_Time'].astype(str)

# Combine Date + Time
df['Start_DateTime'] = pd.to_datetime(
    df['Date'].astype(str) + ' ' + df['Start_Time']
)

df['End_DateTime'] = pd.to_datetime(
    df['Date'].astype(str) + ' ' + df['End_Time'],
    errors='coerce'
)

# Handle next day timings
df.loc[df['End_DateTime'] < df['Start_DateTime'], 'End_DateTime'] += pd.Timedelta(days=1)

# Calculate duration in hours
df['Duration_Hours'] = (
    df['End_DateTime'] - df['Start_DateTime']
).dt.total_seconds() / 3600

# Remove missing values
df.dropna(inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Display cleaned data
print("\nCleaned Data:")
print(df.head())

# -----------------------------
# MATPLOTLIB VISUALIZATION#Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
# Replace with your file name
df = pd.read_excel("Manufacturing_Line_productivity.xlsx")

# Show first 5 rows
print(df.head())

# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Rename columns properly
df.rename(columns={
    'Start Time': 'Start_Time',
    'End Time': 'End_Time'
}, inplace=True)

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# Convert time columns to string first
df['Start_Time'] = df['Start_Time'].astype(str)
df['End_Time'] = df['End_Time'].astype(str)

# Combine Date + Time
df['Start_DateTime'] = pd.to_datetime(
    df['Date'].astype(str) + ' ' + df['Start_Time']
)

df['End_DateTime'] = pd.to_datetime(
    df['Date'].astype(str) + ' ' + df['End_Time'],
    errors='coerce'
)

# Handle next day timings
df.loc[df['End_DateTime'] < df['Start_DateTime'], 'End_DateTime'] += pd.Timedelta(days=1)

# Calculate duration in hours
df['Duration_Hours'] = (
    df['End_DateTime'] - df['Start_DateTime']
).dt.total_seconds() / 3600

# Remove missing values
df.dropna(inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Display cleaned data
print("\nCleaned Data:")
print(df.head())

# -----------------------------
# MATPLOTLIB VISUALIZATION:
# -----------------------------

# Product wise total duration
product_time = df.groupby('Product')['Duration_Hours'].sum()

# Create bar chart
plt.figure(figsize=(8,5))
plt.bar(product_time.index, product_time.values)

# Labels and title
plt.xlabel("Product")
plt.ylabel("Total Duration (Hours)")
plt.title("Product Wise Production Duration")

# Rotate x labels
plt.xticks(rotation=45)

# Show graph
plt.tight_layout()
plt.show()

# -----------------------------

# Import libraries
import pandas as pd
import matplotlib.pyplot as plt

# Load Excel file
df = pd.read_excel("Manufacturing_Line_productivity.xlsx")

# -----------------------------
# DATA CLEANING
# -----------------------------

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Rename columns
df.rename(columns={
    'Start Time': 'Start_Time',
    'End Time': 'End_Time'
}, inplace=True)

# Convert Date column
df['Date'] = pd.to_datetime(df['Date'])

# Convert time columns to string
df['Start_Time'] = df['Start_Time'].astype(str)
df['End_Time'] = df['End_Time'].astype(str)

# Combine Date + Time
df['Start_DateTime'] = pd.to_datetime(
    df['Date'].astype(str) + ' ' + df['Start_Time'],
    errors='coerce'
)

df['End_DateTime'] = pd.to_datetime(
    df['Date'].astype(str) + ' ' + df['End_Time'],
    errors='coerce'
)

# Handle next day timing
df.loc[
    df['End_DateTime'] < df['Start_DateTime'],
    'End_DateTime'
] += pd.Timedelta(days=1)

# Calculate duration in hours
df['Duration_Hours'] = (
    df['End_DateTime'] - df['Start_DateTime']
).dt.total_seconds() / 3600

# Remove missing values
df.dropna(inplace=True)

# Remove duplicate rows
df.drop_duplicates(inplace=True)

# Display cleaned data
print("\nCleaned Data:")
print(df.head())

# =========================================
# 1. BAR CHART
# =========================================

product_time = df.groupby('Product')['Duration_Hours'].sum()

plt.figure(figsize=(8,5))
plt.bar(product_time.index, product_time.values)

plt.xlabel("Product")
plt.ylabel("Total Duration (Hours)")
plt.title("Product-wise Total Manufacturing Duration")

plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# =========================================
# 2. PIE CHART
# =========================================

plt.figure(figsize=(7,7))

plt.pie(
    product_time.values,
    labels=product_time.index,
    autopct='%1.1f%%'
)

plt.title("Percentage Contribution of Each Product in Manufacturing")

plt.show()

# =========================================
# 3. HISTOGRAM
# =========================================

plt.figure(figsize=(8,5))

plt.hist(
    df['Duration_Hours'],
    bins=10
)

plt.xlabel("Duration Hours")
plt.ylabel("Frequency")
plt.title("Distribution of Production Duration Hours")

plt.tight_layout()
plt.show()

# =========================================
# 4. SCATTER PLOT
# =========================================

plt.figure(figsize=(8,5))

plt.scatter(
    df.index,
    df['Duration_Hours']
)

plt.xlabel("Record Index")
plt.ylabel("Duration Hours")
plt.title("Variation in Manufacturing Duration Across Production Records")

plt.tight_layout()
plt.show()

# =========================================
# 5. LINE CHART
# =========================================

plt.figure(figsize=(8,5))

plt.plot(
    df.index,
    df['Duration_Hours']
)

plt.xlabel("Record Index")
plt.ylabel("Duration Hours")
plt.title("Trend Analysis of Manufacturing Duration")

plt.tight_layout()
plt.show()
