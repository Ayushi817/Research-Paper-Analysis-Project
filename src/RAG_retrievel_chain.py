from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain_classic.chains import RetrievalQA


def get_qa_chain(vectordb, llm):

    # Create retriever
    retriever = vectordb.as_retriever(
    search_kwargs={"k": 3}
    )

    # Custom prompt
    prompt_template = """
You are an assistant.
Answer the question ONLY using the information provided in the context below.

Do not use any outside knowledge.

Context:
{context}

Question:
{question}

Instructions:
- If the answer exists in the context, provide it concisely.
- If the answer is not present in the context, reply exactly:
  "I don't know."
"""

    # Create prompt template
    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )

    # Create RetrievalQA chain
    chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        input_key="query",
        return_source_documents=True,
        chain_type_kwargs={"prompt": PROMPT}
    )

    return chain