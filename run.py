from src.fetch.newsapi_client import * 
from src.parse.article_parse import *

all_articles = get_all_articles()
counter = len(all_articles["articles"])
location_list_fnl = []

for i in range(counter):
    try:
        article_object = get_article_object(i, all_articles)
        location_list = extract_locations(article_object.text)
        location_list_fnl.append(location_list)
    except Exception as e:
        print(f"Fehler beim Artikel {i}: {e}") 
        continue 

print(location_list_fnl)

