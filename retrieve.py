from load import load_pdf
from embed import build_vector_store

from embed import build_vector_store
from split import split_text

def ask(store, question, k = 3):
    results = store.similarity_search(question, k = k)
    context = ""
    for r in results:
        context += r.page_content 
    return context



if __name__ == "__main__":
     store = build_vector_store(split_text(load_pdf("data/your_pdf_file.pdf")))
     question  = input("question : ")
     print(ask(store, question))

    

   