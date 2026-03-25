import gradio as gr
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI 
from langchain_chroma import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.prompts import ChatPromptTemplate
from langchain.schema.runnable import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, MessagesState, START, END

embedding = OpenAIEmbeddings(model="text-embedding-3-small")


docs = []

for file in Path("data").glob("*.pdf"):
    loader = PyPDFLoader(str(file))
    doc = loader.load()
    docs.extend(doc)

splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
docs = splitter.split_documents(docs)

vectordb = Chroma.from_documents(
    documents=docs,
    embedding=embedding,
    persist_directory="db"
)

retriever = vectordb.as_retriever(search_kwargs={"k": 3})

llm = ChatOpenAI(model="gpt-4o-mini")

message = """
You are a helpful AI assistant explaining information clearly and simply.

Guidelines:
- Use only the provided context.
- If the answer cannot be found, reply exactly:
  "I don't know based on the provided documents."
- Explain the answer in a clear and easy-to-understand way.
- If useful, give a short example based only on the context.

Context:
{context}

Question:
{question}

Answer:
"""

prompt_template = ChatPromptTemplate.from_messages([("human", message)])

rag_chain = ({"context": retriever, "question": RunnablePassthrough()}
            | prompt_template
            | llm
            | StrOutputParser())

memory = MemorySaver()

def call_rag(state: MessagesState):
    question = state["messages"][-1].content

    answer = rag_chain.invoke(question)
    
    return {"messages": [("ai", answer)]}

graph = StateGraph(MessagesState)
graph.add_node("rag", call_rag)
graph.add_edge(START, "rag")
graph.add_edge("rag", END)

graph_compile = graph.compile(checkpointer=memory)

def chat(question, history, request: gr.Request):
    config = {"configurable": {"thread_id": request.session_hash}}
    
    response = graph_compile.invoke({"messages": [("human", question)]}, config=config)

    return response["messages"][-1].content

app = gr.ChatInterface(chat, type="messages", autofocus=False)

if __name__ == "__main__":
    app.launch(
        server_name="0.0.0.0",  # WAJIB untuk Docker
        server_port=7860
    )
