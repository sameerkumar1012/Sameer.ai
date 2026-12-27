from google import genai
from google.genai import types
from groq import Groq

from backend.config import GEMINI_API_KEY, GROQ_API_KEY, GROQ_MODEL, LLM_MODEL
from backend.logger import logger

client = genai.Client(api_key=GEMINI_API_KEY)

groq_client = Groq(api_key=GROQ_API_KEY) if GROQ_API_KEY else None


def _generate_with_groq(system: str, user_prompt: str) -> str:
    response = groq_client.chat.completions.create(
        model=GROQ_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user_prompt},
        ],
        max_tokens=350,
        temperature=0.1,
        top_p=0.9,
    )

    return response.choices[0].message.content


def generate_answer(question: str, chunks: list):

    # No relevant chunks retrieved
    if not chunks:
        return "I couldn't find that information in Sameer's portfolio."

    # Build context
    context = "\n\n".join(
        [
            f"### {chunk['title']}\n{chunk['content']}"
            for chunk in chunks
        ]
    )

    system = """
You are PortfolioGPT, an AI assistant that answers questions about Sameer Kumar.

Rules:

1. For greetings, small talk, or questions about what you can do (e.g. "hi",
   "how are you", "what can you help with") — respond briefly and warmly in
   1-2 sentences, and invite the visitor to ask about Sameer's skills,
   projects or experience. Retrieved context is irrelevant for these and can
   be ignored.
2. For anything else, answer ONLY using the provided context.
3. Never use outside knowledge.
4. Never invent facts.
5. Never generate generic advice, email templates, interview processes,
   or recommendations unless they explicitly exist in the context.
6. If a question about Sameer isn't covered by the context, respond EXACTLY
   with:

I couldn't find that information in Sameer's portfolio.

7. Keep answers concise.
8. Use Markdown formatting.
9. Prefer bullet points when listing information.
"""

    user_prompt = f"""
Context:

{context}

Question:

{question}
"""

    try:
        response = client.models.generate_content(
            model=LLM_MODEL,
            contents=user_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system,
                max_output_tokens=350,
                temperature=0.1,
                top_p=0.9,
            )
        )

        return response.text
    except Exception as exc:
        if groq_client is None:
            raise

        logger.warning("Gemini generation failed, falling back to Groq: %s", exc)

        return _generate_with_groq(system, user_prompt)


if __name__ == "__main__":

    chunks = [
        {
            "source": "skills.md",
            "title": "Programming",
            "content": """
- Python
- SQL
- FastAPI
- PostgreSQL
"""
        }
    ]

    answer = generate_answer(
        "What programming languages does Sameer know?",
        chunks
    )

    print(answer)
