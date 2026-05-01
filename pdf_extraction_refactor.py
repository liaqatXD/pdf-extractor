"""
PDF extraction
Refactoring
"""
from PyPDF2 import PdfReader
from re import findall

def word_page_count(file_name,search_word):
    reader = PdfReader(file_name)
    number_of_pages = len(reader.pages)
    pages=[]
    for i in range(number_of_pages):
        page = reader.pages[i]
        text = page.extract_text()
        total_matches=len(findall(search_word,text))
        if total_matches>0:
            pages.append((total_matches,i))
    
    #Total word count
    total_count=sum([t[0] for t in pages])

    # number of pages containing search word
    pages_count= len(pages)
    
    return (total_count,pages_count)


#Arguments
file_name = "MS_2019.pdf"
search_word = "independent"

result=word_page_count(file_name,search_word)

print(f"The word '{search_word}' was found {result[0]} times across {result[1]} pages.")


