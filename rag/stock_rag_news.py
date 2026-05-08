from langchain_community.document_loaders import WebBaseLoader
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

load_dotenv()

def get_latest_nepal_news():
    embeddings=OpenAIEmbeddings()
    llm=ChatOpenAI()
    parser=StrOutputParser()

  
    loader=WebBaseLoader("https://english.onlinekhabar.com")
    docs=loader.load()

    splitter=CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks=splitter.split_documents(docs)

   
    vector_store=Chroma(
        embedding_function=embeddings,
        persist_directory="chroma_db",
        collection_name="news"
    )

    if len(vector_store.get()["ids"]) == 0:
         vector_store.add_documents(chunks)


    retriever = vector_store.as_retriever(
        search_kwargs={"k": 3},
        search_type="mmr"
    )

    query = "latest news Nepal politics business economy"

    docs = retriever.invoke(query)

   
    context = "\n\n".join(
        f"Chunk {i+1}:\n{doc.page_content.strip()}"
        for i, doc in enumerate(docs)
    )

 
    prompt = PromptTemplate(
        template="""
You are a news extraction assistant.

Extract ONLY top 3 latest Nepal news headlines with timestamp.

Context:
{context}
""",
        input_variables=["context"]
    )

    chain = prompt | llm | parser

    response = chain.invoke({
        "context": context
    })

    return response




