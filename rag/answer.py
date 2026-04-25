import os
import anthropic
from rag.retrieve import retrieve


def build_context(chunks: list[dict]) -> str:
    parts = []
    for chunk in chunks:
        parts.append(f"[Source: {chunk['source']}]\n{chunk['content']}")
    return "\n\n---\n\n".join(parts)


def answer(query: str) -> None:
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

    chunks = retrieve(query)
    context = build_context(chunks)

    prompt = f"""
    You are a helpful assistant. Answer the question using ONLY the context provided below.
    If the answer is not in the context, say "I don't have enough information to answer that."
    
    Context:
    {context}

    Question: {query}
    """
    # Stream the response token by token
    with client.messages.stream(
            model="claude-opus-4-5",
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
    ) as stream:
        for text in stream.text_stream:
            print(text, end="", flush=True)
    print()  # newline after response ends

    # response = client.messages.create(
    #     model="claude-opus-4-5",
    #     max_tokens=4096,
    #     messages=[{"role": "user", "content": prompt}]
    # )
    # return response.content[0].text