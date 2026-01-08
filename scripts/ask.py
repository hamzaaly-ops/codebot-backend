from rag.query import ask_codebase

if __name__ == "__main__":
    while True:
        q = input("\nAsk about the codebase (or 'exit'): ")
        if q.lower() == "exit":
            break

        answer = ask_codebase(q)
        print("\nANSWER:\n", answer)
