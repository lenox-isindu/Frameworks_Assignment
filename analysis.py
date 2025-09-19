import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# Load data
df = pd.read_csv("metadata.csv")

# Quick info
print(df.shape)       # rows, columns
print(df.info())      # column types
print(df.isnull().sum().head())  # missing values
df.head()

# Convert publish_time to datetime and extract year
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['year'] = df['publish_time'].dt.year

# Create abstract word count
df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Drop rows with missing title or journal
df_clean = df.dropna(subset=['title', 'journal'])

# -----------------------------
# Plot 1: Publications by Year
# -----------------------------
plt.figure()
year_counts = df_clean['year'].value_counts().sort_index()
plt.bar(year_counts.index, year_counts.values)
plt.title("Publications by Year")
plt.xlabel("Year")
plt.ylabel("Number of Publications")
plt.show()
plt.close()

# -----------------------------
# Plot 2: Top Journals
# -----------------------------
plt.figure()
top_journals = df_clean['journal'].value_counts().head(10)
top_journals.plot(kind='barh')
plt.title("Top Journals")
plt.xlabel("Number of Publications")
plt.show()
plt.close()

# -----------------------------
# Plot 3: WordCloud of Titles
# -----------------------------
plt.figure(figsize=(10,5))
text = " ".join(df_clean['title'].dropna().tolist())
wc = WordCloud(width=800, height=400, background_color="white").generate(text)
plt.imshow(wc, interpolation='bilinear')
plt.axis("off")
plt.title("WordCloud of Titles")
plt.show()
plt.close()

# -----------------------------
# Plot 4: Top Sources
# -----------------------------
plt.figure()
df_clean['source_x'].value_counts().head(10).plot(kind='bar')
plt.title("Top Sources")
plt.xlabel("Source")
plt.ylabel("Number of Publications")
plt.show()
plt.close()
