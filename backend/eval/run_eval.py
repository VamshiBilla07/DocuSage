"""Evaluation runner for DocuSage."""

import json
from rag.chain import ask
from rag.vectorstore import get_vectorstore


def run_eval():
    """Run evaluation on the test questions."""
    with open("eval/questions.json") as f:
        questions = json.load(f)

    vs = get_vectorstore()

    print("DocuSage Evaluation")
    print("=" * 60)

    retrieval_hits = 0
    answer_scores = 0

    for i, item in enumerate(questions, 1):
        q = item["q"]
        expected_page = item["expected_page"]
        keywords = item["keywords"]

        print(f"\n[{i}/{len(questions)}] Q: {q}")

        # Retrieve
        docs = vs.similarity_search(q, k=4)

        # Check retrieval hit rate
        hit = False
        if expected_page is not None:
            hit = any(d.metadata.get("page", 0) + 1 == expected_page for d in docs)
            if hit:
                retrieval_hits += 1
            print(f"  Retrieval hit (page {expected_page}): {'✓' if hit else '✗'}")

        # Generate answer
        answer, sources = ask(q)
        print(f"  Answer: {answer[:200]}...")

        # Check answer quality
        score = 0
        if expected_page is None:
            # Unanswerable question - should say it can't find it
            if "couldn't find" in answer.lower() or "not in the document" in answer.lower():
                score = 1
        elif keywords:
            # Check for expected keywords
            if all(k.lower() in answer.lower() for k in keywords):
                score = 1
        else:
            # Answerable but no specific keywords - check if it's not a refusal
            if "couldn't find" not in answer.lower():
                score = 1

        answer_scores += score
        print(f"  Answer score: {score}/1")

    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    answerable = sum(1 for q in questions if q["expected_page"] is not None)
    unanswerable = len(questions) - answerable

    print(f"Total questions: {len(questions)}")
    print(f"  Answerable: {answerable}")
    print(f"  Unanswerable: {unanswerable}")
    print(f"Retrieval hit rate: {retrieval_hits}/{answerable} = {retrieval_hits/answerable*100:.1f}%")
    print(f"Answer quality: {answer_scores}/{len(questions)} = {answer_scores/len(questions)*100:.1f}%")


if __name__ == "__main__":
    run_eval()