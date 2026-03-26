# get News_article
# transform the he/him/President into donald Trump 
# get all the important sentences based on dependency parsing 
# put the Important sentences into the transformer Model (it checks if the logic is correct)


import sys
import pathlib

# Ensure repository root is on sys.path so `src` package can be imported
root = pathlib.Path(__file__).resolve().parent.parent
if str(root) not in sys.path:
	sys.path.append(str(root))

import spacy
from src.fetch.newsapi_client import get_all_articles, get_article_object


articles = get_all_articles()
object = get_article_object(4, articles)















