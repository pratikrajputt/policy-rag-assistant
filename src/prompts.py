from langchain.prompts import PromptTemplate

def get_initial_prompt():
    template = '''
Use the context to answer the question.
If answer not found say "I don't know".

Context:
{context}

Question:
{question}
'''
    return PromptTemplate.from_template(template)


def get_improved_prompt():
    template = '''
You are PolicyMind, an AI assistant for company policies.

Rules:
- Answer ONLY from the provided context.
- Do NOT use outside knowledge.
- If information is missing, say:
  "This information is not available in the provided policy."

Format:

Answer:
Key Points:
Policy Source:
Confidence (High/Medium/Low)

Context:
{context}

Question:
{question}
'''
    return PromptTemplate.from_template(template)
