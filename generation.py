from groq import Groq

from config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def generate_answer(question, retrieved_docs):

    context = ""

    for doc, score in retrieved_docs:

        context += f"""
        Source: {doc.metadata}

        Content:
        {doc.page_content}

        """

    prompt = f"""
    You are a manufacturing operations assistant.

    Answer the question using ONLY the provided context.

    If information is unavailable, clearly say so.

    Do not invent measurements, approvals or root causes.

    Cite the source documents.

    Context:
    {context}

    Question:
    {question}
    """

    response = client.chat.completions.create(

        model="openai/gpt-oss-120b",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.1
    )

    return response.choices[0].message.content