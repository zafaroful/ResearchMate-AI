
from langchain_core.messages import HumanMessage

from agent.graph import create_agent


def main():
    """Run ResearchMate AI in the terminal."""

    agent = create_agent()

    config = {
        "configurable": {
            "thread_id": "research-session-001"
        },
        "recursion_limit": 30
    }

    print("=" * 50)
    print("       Welcome to ResearchMate AI")
    print("    Intelligent Research Assistant")
    print("=" * 50)

    print("\nType 'exit' to close the application.")

    while True:

        try:
            question = input("\nYou: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("\nThank you for using ResearchMate AI.")
                break

            if not question:
                print("Please enter a research question.")
                continue

            print("\nAgent workflow:")
            print("-" * 50)

            result = agent.invoke(
                {
                    "messages": [
                        HumanMessage(content=question)
                    ]
                },
                config=config
            )

            print("\n" + "=" * 50)
            print("ResearchMate AI")
            print("=" * 50)

            print(result["final_answer"])

            print("\nTools used:")

            for name in dict.fromkeys(
                result.get("tools_used", [])
            ):
                print(f"- {name}")

            print("\nResearch attempts:",
                  result.get("retry_count", 0))

        except KeyboardInterrupt:
            print("\nApplication closed.")
            break

        except Exception as error:
            print(
                "\nUnable to complete this request."
            )
            print(
                f"Error type: {type(error).__name__}"
            )
            print(
                "Check your API configuration "
                "and try again."
            )


if __name__ == "__main__":
    main()
