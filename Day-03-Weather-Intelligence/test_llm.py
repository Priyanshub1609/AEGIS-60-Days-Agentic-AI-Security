from llm_engine import AEGISLLMEngine

def main():
    print("\n======AEGIS LLM TEST======")

    try:
        aegis = AEGISLLMEngine()

        prompt = """
        Who created you?
        What is your primary role?
        what security rules do you follow?

        """

        print("\nSending prompt to Gemini....\n")

        response = aegis.generate_response(prompt)

        print("AEGIS RESPONSE :")
        print("-" * 40)
        print(response)
        print("-" * 40)

    except(ValueError,RuntimeError) as error:
        print(f"\nAEGIS ERROR: {error}")


if __name__=="__main__":
    main()