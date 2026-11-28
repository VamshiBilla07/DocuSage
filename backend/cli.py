"""Terminal chat for testing the RAG chain."""

from rag.chain import ask


def main():
    print("DocuSage Terminal Chat (type 'quit' to exit)")
    print("-" * 40)

    history = []
    while True:
        q = input("\nAsk (or 'quit'): ").strip()
        if q.lower() == "quit":
            break
        if not q:
            continue

        try:
            answer, sources = ask(q, history)
            print("\n", answer)

            if sources:
                print("\nSources:")
                for s in sources:
                    print(f" - {s['file']}, page {s['page']}: {s['snippet']}...")

            # Update history
            history.append({"role": "user", "content": q})
            history.append({"role": "assistant", "content": answer})

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()