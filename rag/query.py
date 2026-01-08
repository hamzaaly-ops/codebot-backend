from retrieval.hybrid_search import hybrid_search
from rag.prompt import build_prompt
from rag.llm import generate_answer

def ask_codebase(question: str):
    # 1. Retrieve top-k relevant code
    results = hybrid_search(question)

    if not results:
        return "No relevant code found."

    # 2. Build context
    context_blocks = []
    for r in results:
        context_blocks.append(
            f"File: {r.payload['file_path']}\n"
            f"{r.payload['text']}"
        )

    context = "\n\n---\n\n".join(context_blocks)

    # 3. Build prompt
    prompt = build_prompt(context, question)

    # 4. Ask LLM
    return generate_answer(prompt)
