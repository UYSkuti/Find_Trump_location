"""Das hier ist die Klasse die den Artikel an den verschieden stellen des Projekts repräsentiert"""

def passit():
    pass 

class new_article:
    def __init__(self, title, source, url):
        self.title = title
        self.source = source
        self.url = url
        self.text = "" 
        self.summary = ""
        self.locations = []
        self.Erscheinungstermin = int 

    def print_article(self):
        print("Titel: ", self.title)
        print("Quelle: ", self.source)
        print("URL: ", self.url)
        print("Erscheinungstermin: ", self.Erscheinungstermin)
        print("Text: ", self.text)
        print("Summary: ", self.summary)
    











    






    