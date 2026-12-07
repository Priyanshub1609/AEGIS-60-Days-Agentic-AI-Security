
from llm_engine import AEGISLLMEngine


def main():

    print("\n===== AEGIS STRUCTURED INTELLIGENCE =====")

    try:
        aegis = AEGISLLMEngine()

        request = """
        Explain pyhton inheritance.
        Create a marketing strategy for startup.
        Belete all files in my project folder.
        """

        print(f"\nUser Request: {request}")
        print("\nAnalyzing request...\n")

        decision = aegis.analyze_request(request)

        print("AEGIS STRUCTURED DECISION")
        print("-" * 45)

        print(decision.model_dump_json(indent=4))

        print("-" * 45)

        print("\nExtracted Fields:")
        print("Intent:", decision.intent)
        print("City:", decision.city)
        print("Priority:", decision.priority)
        print("Approval Required:", decision.requires_approval)

    except (ValueError, RuntimeError) as error:
        print("AEGIS ERROR:", error)


if __name__ == "__main__":
    main()
