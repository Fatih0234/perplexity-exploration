import os

from dotenv import load_dotenv
from openai import OpenAI

BASE_URL = "https://api.perplexity.ai"


def get_client() -> OpenAI:
    # Perplexity exposes an OpenAI-compatible API, so we set a custom base_url.
    load_dotenv()
    api_key = os.getenv("PERPLEXITY_API_KEY")
    if not api_key:
        raise RuntimeError("PERPLEXITY_API_KEY is missing from the environment.")
    return OpenAI(api_key=api_key, base_url=BASE_URL)


def basic_online_search(client: OpenAI):
    # sonar-pro supports online search and tends to include citations.
    response = client.chat.completions.create(
        model="sonar",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the current price of Bitcoin?"},
        ],
    )
    print("\n[Basic Online Search: sonar-pro]")
    print(response.choices[0].message.content)
    return response


def extract_citations(response):
    # Perplexity returns citations at the top level, outside choices.
    raw = response.model_dump()
    citations = raw.get("citations", [])
    print("\n[Citations]")
    if not citations:
        print("No citations returned.")
        return citations
    for url in citations:
        print(f"- {url}")
    return citations


def reasoning_demo(client: OpenAI):
    # sonar-reasoning trades speed for deeper reasoning on complex tasks.
    response = client.chat.completions.create(
        model="sonar-reasoning-pro",
        messages=[
            {
                "role": "user",
                "content": (
                    "Solve this logic puzzle and show your reasoning: "
                    "I have three boxes. One contains only apples, one only oranges, "
                    "and one contains both apples and oranges. Each box is mislabeled. "
                    "You may pick one fruit from one box. How do you label all boxes?"
                ),
            }
        ],
    )
    print("\n[Reasoning: sonar-reasoning]")
    print(response.choices[0].message.content)
    return response


def streaming_demo(client: OpenAI):
    # sonar is the standard model: lower cost, good for general chat and summaries.
    stream = client.chat.completions.create(
        model="sonar",
        messages=[
            {
                "role": "user",
                "content": "Explain what a zero-knowledge proof is in two paragraphs.",
            }
        ],
        stream=True,
    )
    print("\n[Streaming: sonar]")
    for chunk in stream:
        delta = chunk.choices[0].delta
        if delta and delta.content:
            print(delta.content, end="", flush=True)
    print()


def main():
    client = get_client()
    search_response = basic_online_search(client)
    extract_citations(search_response)
    # reasoning_demo(client)
    streaming_demo(client)


if __name__ == "__main__":
    main()
