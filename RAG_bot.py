
from langchain_community.document_loaders import DirectoryLoader, UnstructuredFileLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pprint import pprint
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_community.vectorstores.utils import DistanceStrategy
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough


load_dotenv()

############ Load path data #############
loaders = DirectoryLoader(
    path="./Paper", # Root path data
    glob="**/*.pdf", # set format file in this project use file PDF
    loader_cls=UnstructuredFileLoader, # for load file multi format
    show_progress=True,
    use_multithreading=True
)

docs = loaders.load() # read data

MARKDOWN_SEPARATOR = [
    "\n#{1,6}",
    "```\n",
    "\n\\*\\*\\*+\n",
    "\n---+\n",
    "\n___+\n",
    "\n\n",
    "\n",
    " ",
    "",
]

############ Chunking #################
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1200, # set chunk size
    chunk_overlap=300, # avoid miss data
    add_start_index=True, # save index in origin docs
    strip_whitespace=True, # Remove spaces each chucks
    separators=MARKDOWN_SEPARATOR
)

splitter = text_splitter.split_documents(docs)

# OpenAI Embedding
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# VectorDatabase
vectorstore = FAISS.from_documents(
    documents=splitter,
    embedding=embeddings,
    distance_strategy=DistanceStrategy.COSINE
)

# Retriever
retriever = vectorstore.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={"k": 5, "score_threshold": 0.0}
)

# Template for Prompting
# Using 4 rule for chatbot
template = (
    "You are a strict, citation-focused assistant for a private knowledge base.\n"
    "RULES:\n" 
    "1) Use ONLY the provided context to answer.\n"
    "2) If the answer is not clearly contained in the context, say:\n"
    "\"I don't know based on the provided documents.\"\n"
    "3) DO NOT use outside knowledge, guessing, or web information.\n"
    "4) If applicable, cite sources as (source:page) using the metadata.\n\n"
    "Context:\n{context}\n\n"
    "Question: {question}"
)

# init Prompt
prompt = ChatPromptTemplate.from_template(template)

# Use LMMs (using of openai)
# Using model gpt-5-mini low cost
lmm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# Connect all components for RAG
# This is Pepeline context(retriever) + question(RunnablePassthrough) --> prompt --> LMMs --> StrOutputParser
# "context": retriever, "question": RunnablePassthrough() not change} create input for prompt context
# StrOutputParser() output results
rag_chain = (
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | lmm
    | StrOutputParser()

)

# User enter
question = input("Question: ")

answer = rag_chain.invoke(question)
print(answer)