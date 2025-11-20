
DOMAIN_KNOWLEDGE = {
    "python": {
        "intro": "Python is a versatile programming language.",
        "topics": ["Variables", "Loops", "Functions"],
        "resources": ["W3Schools Python", "Automate the Boring Stuff"]
    }
}

PROGRESS_FILE = "studentbuddy_progress.txt"

def load_progress():
    data = {}
    try:
        with open(PROGRESS_FILE, "r") as f:
            for line in f:
                domain, topic = line.strip().split(":")
                data.setdefault(domain, {"completed": []})
                data[domain]["completed"].append(topic)
    except FileNotFoundError:
        pass
    return data


def save_progress(data):
    with open(PROGRESS_FILE, "w") as f:
        for domain, values in data.items():
            for topic in values["completed"]:
                f.write(f"{domain}:{topic}\n")


class StudentBuddy:
    def __init__(self):
        self.progress = load_progress()
        self.domain = None

    def set_domain(self, domain):
        domain = domain.lower()
        if domain not in DOMAIN_KNOWLEDGE:
            return False
        self.domain = domain
        self.progress.setdefault(domain, {"completed": []})
        save_progress(self.progress)
        return True

    def get_intro(self):
        return DOMAIN_KNOWLEDGE[self.domain]["intro"]

    def get_learning_path(self):
        topics = DOMAIN_KNOWLEDGE[self.domain]["topics"]
        completed = self.progress[self.domain]["completed"]
        return [t for t in topics if t not in completed]

    def mark_topic_completed(self, topic):
        if topic not in self.progress[self.domain]["completed"]:
            self.progress[self.domain]["completed"].append(topic)
            save_progress(self.progress)

    def get_resources(self):
        return DOMAIN_KNOWLEDGE[self.domain]["resources"]

    def ask_question(self, query):
        # Simplified placeholder Q&A
        return "This is a basic answer placeholder."


if __name__ == "__main__":
    bot = StudentBuddy()

    print("\n✨ Welcome to StudentBuddy – Your Learning Assistant ✨")
    print("Available domains: Python\n")

    domain = input("Enter your preferred domain: ")

    if not bot.set_domain(domain):
        print(" Domain not available. Please restart.")
        exit()

    print(f"\n✔ Domain set to: {domain.capitalize()}")
    print("\n Introduction:")
    print(bot.get_intro())

    while True:
        print("\n-------------------------------------------------")
        print("Choose an option:")
        print("1. View Learning Path")
        print("2. Mark Topic as Completed")
        print("3. Get Recommended Resources")
        print("4. Ask a Question")
        print("5. Weekly Summary")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            remaining = bot.get_learning_path()
            print("\n Remaining Topics:")
            for t in remaining:
                print("-", t)

        elif choice == "2":
            topic = input("Enter the topic to mark as completed: ")
            bot.mark_topic_completed(topic)
            print("✔ Topic marked as completed!")

        elif choice == "3":
            print("\n Recommended Resources:")
            for r in bot.get_resources():
                print("-", r)

        elif choice == "4":
            query = input("Ask your question: ")
            print("\n StudentBuddy:")
            print(bot.ask_question(query))

        elif choice == "5":
            completed = bot.progress[bot.domain]["completed"]
            total = len(DOMAIN_KNOWLEDGE[bot.domain]["topics"])
            print("\n📊 Weekly Summary:")
            print(f"Topics completed: {len(completed)}/{total}")
            percent = (len(completed) / total) * 100
            print(f"Progress: {percent:.2f}%")

        elif choice == "6":
            print("Goodbye! Keep learning ✨")
            break

        else:
            print("Invalid choice. Try again.")
