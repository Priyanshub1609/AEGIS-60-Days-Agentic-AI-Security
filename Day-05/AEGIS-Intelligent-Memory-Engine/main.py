
from memory_manager import MemoryManager


def main():

    print("=" * 55)
    print("       AEGIS INTELLIGENT MEMORY ENGINE")
    print("=" * 55)

    memory = MemoryManager()

    while True:

        print("\n1. Remember something")
        print("2. Search memories")
        print("3. View generated context")
        print("4. Forget a memory")
        print("5. Exit")

        choice = input("\nSelect an option: ").strip()

        if choice == "1":

            key = input("Enter memory key: ").strip()
            text = input("Enter memory text: ").strip()

            if key and text:
                memory.remember(key, text)
                print("Memory stored successfully!")
            else:
                print("Key and memory text cannot be empty.")

        elif choice == "2":

            query = input("Enter your search query: ").strip()

            if query:
                results = memory.search(query)

                for result in results:
                    print("\nMemory:", result["memory_text"])
                    print("Similarity:", round(result["similarity"], 4))
            else:
                print("Search query cannot be empty.")

        elif choice == "3":

            query = input("What context do you need? ").strip()

            if query:
                print("\n========== GENERATED CONTEXT ==========")
                print(memory.build_context(query))
            else:
                print("Query cannot be empty.")

        elif choice == "4":

            key = input("Enter memory key to delete: ").strip()

            if key:
                memory.forget(key)

        elif choice == "5":

            print("\nAEGIS Memory Engine shutting down.")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
