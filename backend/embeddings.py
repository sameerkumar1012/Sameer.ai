from google import genai
from google.genai import types

from backend.config import EMBEDDING_MODEL, GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)


def get_embedding(text: str):

    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=text,
        config=types.EmbedContentConfig(output_dimensionality=768)
    )

    return response.embeddings[0].values


if __name__ == "__main__":

    embedding = get_embedding("Hello World")

    print(f"Embedding Length: {len(embedding)}")
    print(embedding[:10])
