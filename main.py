
from uuid import uuid4

from langchain_core.messages import HumanMessage

from agent.memory import create_persistent_agent


def main():
    """Run ResearchMate AI with persistent memory."""

    print("=" * 50)
    print("       Welcome to ResearchMate AI")
    print("    Intelligent Research Assistant")
    print("=" * 50)

    print("\nAvailable commands:")
    print("/history - View conversation history")
    print("/new     - Start a new conversation")
    print("exit     - Close application")

    thread_id = input(
        "\nEnter session ID [default]: "
    ).strip() or "default"

    with create_persistent_agent() as agent:

        while True:

            config = {
                "configurable": {
                    "thread_id": thread_id
                },
                "recursion_limit": 30
            }

            try:
                question = input("\nYou: ").strip()

                if question.lower() in ["exit", "quit"]:
                    print("\nConversation saved.")
                    print("Thank you for using ResearchMate AI.")
                    break

                if not question:
                    print("Please enter a research question.")
                    continue

                if question == "/new":
                    thread_id = str(uuid4())
                    print("\nNew conversation created.")
                    print(f"Session ID: {thread_id}")
                    continue

                if question == "/history":

                    snapshot = agent.get_state(config)

                    messages = snapshot.values.get(
                        "messages", []
                    )

                    if not messages:
                        print("No conversation history.")
                        continue

                    print("\nConversation History:")
                    print("-" * 50)

                    for message in messages:

                        role = (
                            "You"
                            if message.type == "human"
                            else "ResearchMate AI"
                        )

                        print(f"\n{role}:")
                        print(message.content)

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

                print("\nResearchMate AI:")
                print(result["final_answer"])

                print("\nTools used:")

                for tool_name in dict.fromkeys(
                    result.get("tools_used", [])
                ):
                    print(f"- {tool_name}")

                print(
                    "\nResearch attempts:",
                    result.get("retry_count", 0)
                )

            except KeyboardInterrupt:
                print("\nApplication closed.")
                break

            except EOFError:
                break

            except Exception as error:
                print("\nUnable to complete the request.")
                print(f"Error type: {type(error).__name__}")
                print("Please check your configuration and try again.")


if __name__ == "__main__":
    main()
