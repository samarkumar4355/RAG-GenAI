import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenAIEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from load import load_pdf
from split import split_text    
from embed import build_vector_store
from retrieve import retrieve

load_dotenv()

llm = Chatollama(model = "gpt-4o-mini", temperature = 0.2, max_output_tokens = 512  )

def ask(question, context):
    prompt = ("answer from the context.context: {context} \n\n question: {question} \n\n answer:")
    answer = llm.invoke(prompt)
    return answer.content


if(__name__ == "__main__"):
    text = load_pdf("data/your_pdf_file.pdf")
    texts = split_text(text)
    store = build_vector_store(texts)
    print("chat with your pdf : type 'exit' to quit")

while True:
    question = input("question : ")
    if question.lower() == "exit":
        break
    print (ask(question, retrieve(store, question)))
    