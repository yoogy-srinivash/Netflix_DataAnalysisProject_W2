import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#loading dataset
df = pd.read_csv("D:\\Cosmic\\MENTORSHIP_WORK\\PythonWeekly_Projects\\Week2_Project\\Data\\netflix_title.csv")
df.head()
df.info()

#filling missing values
df['director'] = df['director'].fillna("Unknown")
df['cast'] = df['cast'].fillna("Unknown")
df['country'] = df['country'].fillna("Unknown")
df['date_added'] = df['date_added'].fillna("Unknown")
df['year'] = df['year'].fillna("Unknown")
df['rating'] = df['rating'].fillna("Unknown")
df['duration'] = df['duration'].fillna("Unknown")
df['listed_in'] = df['listed_in'].fillna("Unknown")

#dropping rows with missing title
df = df.dropna(subset=['title'])

#removing duplicates
df = df.drop_duplicates(subset='show_id')

#fixing incorrect years
df.loc[df['year'] > 2025, 'year'] = 2025

#exploration
df.head()
df.tail()
df.columns
df.shape
df.describe()

#sorting
df_sorted = df.sort_values(by='year', ascending=False)
df_sorted.head()

#visualization

#Matplotlib- bar char
df['year'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Years")
plt.xlabel("Year")
plt.ylabel("Count")
plt.show()

#Matplotlib- histogram
plt.hist(df['year'], bins=20)
plt.title("Year Distribution")
plt.xlabel("Year")
plt.ylabel("Frequency")
plt.show()

#seaborn countplot
sns.countplot(x='type', data=df)
plt.title("Movies vs TV Shows")
plt.show()

#seaborn histogram
sns.histplot(df['year'], bins=30, kde=True)
plt.title("Histogram with KDE – Years")
plt.show()

#seaborn boxplot
sns.boxplot(x='type', y='year', data=df)
plt.title("Year Spread: Movies vs TV Shows")
plt.show()

#analysing data

trend = df['year'].value_counts().sort_index()
plt.plot(trend.index, trend.values)
plt.title("Netflix Content Trend Over Years")
plt.xlabel("Year")
plt.ylabel("Number of Titles")
plt.show()

df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Countries on Netflix")
plt.xlabel("Country")
plt.ylabel("Count")
plt.show()

df['listed_in'].value_counts().head(10).plot(kind='barh')
plt.title("Top 10 Genres on Netflix")
plt.xlabel("Count")
plt.ylabel("Genre")
plt.show()