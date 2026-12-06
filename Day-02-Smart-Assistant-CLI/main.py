from assistant import AEGISAssistant

def main():
    assistant = AEGISAssistant()

    print("=" * 45)
    print("         AEGIS SMART ASSISTANT v1.0")
    print("=" * 45)

    print(assistant.introduce())
    print("Type 'help' to see available commands.")

    while True:

        try:
            command = input('\nYou: ').strip()

            if not command:
                print("AEGIS: Please enter a command.")
                continue

            if command.lower()=="exit":
                print("AEGIS: Shutting down. Goodbye!")
                break
            response = assistant.process_command(command)

            print("AEGIS:",response)

        except KeyboardInterrupt:
            print("\nAEGIS: Shutdown requested.")
            break

        except Exception as error:
            print("AEGIS: An Unexpected error occured.")
            print("Technical details:",error)

if __name__ == "__main__":
    main()


