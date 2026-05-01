from PyPDF2 import PdfReader
from re import findall
reader = PdfReader("MS_2019.pdf")
number_of_pages = len(reader.pages)
target_word="approach"
appearances=[]
for i in range(number_of_pages):
    page = reader.pages[i]
    text = page.extract_text()
    total_matches=len(findall(target_word,text))
    if total_matches>0:
       appearances.append((total_matches,i))
    
total_count=sum([t[0] for t in appearances])
print("Appearances:",appearances)
print("Total Count:",total_count)




