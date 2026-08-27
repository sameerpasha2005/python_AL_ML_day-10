from rag_pipeline import rag_pipeline


def main():

    print("=" * 50)
    print("Company Knowledge Assistant")
    print("=" * 50)

    print("Ask questions about:")
    print("- Leave")
    print("- Attendance")
    print("- Salary")
    print("- HR Policies")
    print("- Company Rules")

    print("\nType 'exit' to quit.")

    while True:

        question = input("\nUser: ")

        if question.lower() == "exit":
            print("Goodbye!")
            break

        prompt = rag_pipeline(question)

        print("\nGenerated RAG Prompt:")
        print(prompt)


if __name__ == "__main__":
    main()