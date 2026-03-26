import sys
import pathlib 
import newspaper 
from newspaper import Article
from newsapi import NewsApiClient
import datetime
import spacy 


root = pathlib.Path(__file__).parent.parent.parent
sys.path.append(str(root))

from src.models.class_for_Project import new_article 



def get_all_articles():
    newsapi = NewsApiClient(api_key="bf22f1d557c84e88a5ede35225a3bc7c")
    all_articles = newsapi.get_everything(
    q="Donald Trump",
    language = "en",
    sort_by="relevancy",
    from_param = (datetime.datetime.now() -datetime.timedelta(days=2)),
    to=datetime.datetime.now())
    return all_articles



    
def get_article_object(counter, all_articles):
    article = all_articles["articles"][counter]
    url = article["url"]
    titel = article["title"]
    source = article["source"]["name"]
    publishedAt = article["publishedAt"]
    article_object = new_article(titel, source, url)
    article_object.Erscheinungstermin = publishedAt
    first_article = Article(url, language="en")
    first_article.download()
    first_article.parse()
    first_article.nlp()
    article_object.text = first_article.text
    article_object.summary = first_article.summary
    return article_object









