# Netflix Data Analysis Project
# Author : Samarth Jain
# Day 164 - 365 Day Coding Challenge
#
# Tools Used:
# - Python
# - Pandas
# - Matplotlib
#
# Objective:
# Analyze Netflix content and discover
# meaningful insights using data analysis
# and visualization.

import pandas as pd
import matplotlib.pyplot as plt 

data =pd.read_csv("netflix_titles.csv")

# Dataset Overview

print(data.head())
print(data.tail()) 
print(data.info())
print(data.describe())
print(data.describe(include="all"))
print(data.columns)

# Missing Value Analysis & Data Cleaning

print(data.isnull().sum())
data.dropna(subset=["director","cast","country","rating","duration"],inplace=True)
data["rating"] = data["rating"].fillna("Unknown")
print("After Removing the all null values ")
print(data.isnull().sum())

# Movies vs TV Shows Analysis

DT_count=data["type"].value_counts()
print(DT_count)

plt.figure(figsize=(10,6))
plt.pie(DT_count.values,labels=DT_count.index,
        autopct='%1.1F%%',
        explode=[0.1,0],
        colors=["Lightblue","Lightgreen"],
        shadow=True,
        frame=True)
plt.show()

# Top 10 Countries Analysis

top_country = data["country"].value_counts().head(10)
print(top_country)

plt.figure(figsize=(10,5))
plt.bar(top_country.index,
        top_country.values,)

plt.title("Top 10 Countries on Netflix")
plt.xlabel("Country")
plt.ylabel("Number of Titles")
plt.xticks(rotation=90)

plt.show()

# Content Rating Analysis

rating_count=data["rating"].value_counts()
print(rating_count)

plt.figure(figsize=(10,5))
plt.bar(rating_count.index,
        rating_count.values)

plt.title("Netflix Ratings")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.xticks(rotation=90)

plt.show()

# Release Year Analysis

print(data["release_year"].max())
print(data["release_year"].min())

release_count = data["release_year"].value_counts()
print(release_count)

plt.figure(figsize=(10,5))
plt.hist(data["release_year"],
         bins=20)

plt.title("Netflix Release Year Distribution")
plt.xlabel("Release Year")
plt.ylabel("Count")

plt.show()

# Genre Analysis

genre_count = data["listed_in"].value_counts().head(10)
print(genre_count)

plt.figure(figsize=(10,5))
plt.bar(genre_count.index,
        genre_count.values)

plt.xticks(rotation=90)
plt.title("Top 10 genre on netflix")
plt.xlabel("Genre")
plt.ylabel("Count")

plt.show()

# Director Analysis

director_count = data["director"].value_counts().head(10)
print(director_count)

plt.figure(figsize=(12,6))

plt.bar(director_count.index,
        director_count.values)

plt.title("Top 10 Directors on Netflix")
plt.xlabel("Director")
plt.ylabel("Number of Titles")
plt.xticks(rotation=90)
plt.show()

# India Specific Analysis

india = data[data["country"] == "India"]

print(india.shape)
print(india["type"].value_counts())
print(india["rating"].value_counts())


# Project Insights


print("\nPROJECT INSIGHTS")

print("""
1. Movies are more common than TV Shows on Netflix.

2. A few countries contribute a large
   percentage of Netflix content.

3. Netflix contains content with a wide
   variety of ratings.

4. Content production increased
   significantly in recent years.

5. Certain genres dominate the platform.

6. Some directors have contributed
   multiple titles to Netflix.

7. India contributes a significant amount
   of content to the Netflix library.
""")