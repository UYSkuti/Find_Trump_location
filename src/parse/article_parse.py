import lmstudio as lms
import json
import spacy 
from spacy import displacy 




text = """
Washington, D.C. – President Donald Trump participated in a high-profile ceremony at the White House on Wednesday morning to present the Medal of Honor. During the event, he praised the bravery of American service members and emphasized the importance of national security.
After the ceremony, the 47th President met with military advisors in the Oval Office. According to sources, the commander-in-chief discussed the ongoing tensions in the Middle East. He expressed a desire for a swift resolution to the conflict before departing for a planned event later this week.
While many officials have moved to secure military housing, Trump is expected to remain at his primary residence in the capital for the next 48 hours. However, reports suggest that he will travel to Memphis on Friday to visit a new infrastructure project. The former real estate mogul is then scheduled to fly to his Mar-a-Lago resort in Palm Beach for the weekend.
"""



nlp = spacy.load("en_core_web_sm")


def in_sents(text):
    doc = nlp(text)
    sentences = doc.sents
    return sentences

def get_trump_sents(sentences):
    trump_replacments = ["Trump", "47th President", "commander-in", "he", "president", "former real estate mogul"]
    for sent in sentences:
        print (sent)





                
sentences = in_sents(text)
get_trump_sents(sentences)












