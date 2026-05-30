from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document


def create_vector_db(text, embedder):

    # Create document
    doc = Document(page_content=text)

    # Split text into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", ".", " ", ""]
    )

    chunks = splitter.split_documents([doc])

    # Create vector database
    vector_db = FAISS.from_documents(
        documents=chunks,
        embedding=embedder
    )

    vector_db.save_local("research_paper_vector_d")

    return vector_db