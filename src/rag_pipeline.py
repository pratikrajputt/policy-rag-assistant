from langchain_community.llms import Ollama

def build_llm():
    llm = Ollama(model="llama3")
    return llm


def run_rag(query, retriever, prompt):

    docs = retriever.get_relevant_documents(query)

    if len(docs) == 0:
        return "No relevant policy found.", []

    context = "\n\n".join([d.page_content for d in docs])

    llm = build_llm()

    final_prompt = prompt.format(context=context, question=query)

    response = llm.invoke(final_prompt)

    return response, docs
