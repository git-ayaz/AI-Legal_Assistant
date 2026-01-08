from tools.ipc_sections_search_tool import search_ipc_sections

test_cases = [
    {
        "query": "A person broke into a house at night and stole valuables",
        "expected_sections": ["457", "380"]
    },
    {
        "query": "Someone threatened another person with a knife",
        "expected_sections": ["506"]
    }
]

def evaluate():
    correct = 0
    total = 0

    for case in test_cases:
        results = search_ipc_sections.func(case["query"])
        retrieved = [r["section"] for r in results]

        if any(sec in retrieved for sec in case["expected_sections"]):
            correct += 1
        total += 1

    print(f"Top-3 Recall: {correct}/{total} = {correct/total:.2f}")

if __name__ == "__main__":
    evaluate()
