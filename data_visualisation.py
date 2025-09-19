import pandas as pd 
import matplotlib.pyplot as plt

# bar chart

df = pd.read_csv('netflix.titles.csv')
df = df.dropna(subset = ['type','release_year','rating','country','duration'])
type_count = df['type'].value_count()
plt.figure(figsize = (6.4))
plt.bar(type_count.index, type_count.values, color = ['skyblue','orange'])
plt.title('Number of movies VS tv shows on netflix')
plt.xlable('Type')
plt.ylable('count')
plt.tight_layout()
plt.savefig('movies_vs_tvshows.png')
plt.show()

# pie chart

rating_count = df['rating'].value_count()
plt.figure (figsize = (8,6))
plt.pie(rating_count, labels = rating_count.inexd, autopct = '%1.1f%%',startangle = 90)
plt.title('Percentage of content rating')
plt.tight_layout()
plt.savefig('content_rating_pie.png')
plt.show()

# hist graph

movie_df = df[df['type'] == 'movie'].copy()
movie_df['duration_int'] = movie_df['duration'].str.replace('min',' ').astype(int)
plt.figure(figsize = (8,6))
plt.hist(movie_df['duration_int'], bins = 30, color = 'purple',edgecolor = 'black')
plt.title('distribution of movies duration')
plt.xlable('duration('minutes'))
plt.ylable('number of movies')
plt.tight_layout()
plt.savefig('movie_duration_histogram.png')
plt.show()

# scatter plot

release_count = df['release_year'].value_count().sort_index()
plt.figure(figsize = (8,6))
plt.scatter(release_count.index, release_count.values, color = 'red')
plt.title('release year vs number of shows')
plt.xlable('release year')
plt.ylable('number of shows')
plt.tight_layout()
plt.savefig('release_year_scatter.png')
plt.show()

# horizontal bar

country_counts = df['country'].value_counts().head(10)
plt.figure(figsize = (8,6))
plt.barh(country_counts.index, country_counts.values, color = 'teal')
plt.title('top 10 countries by number of shows')
plt.xlable('number of shows')
plt.ylable('countries')
plt.tight_layout()
plt.savefig('top10_countries.png')
plt.show()