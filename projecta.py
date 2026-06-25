import json


class Portfolio:
    def __init__(self, filename):
        with open(filename, "r", encoding="utf-8") as file:
            self.data = json.load(file)

        self.language = self.choose_language()
        self.content = self.data[self.language]

    def choose_language(self):
        print("=" * 40)
        print(" 1 - Қазақша", '\n'  ,"2 - Русский", '\n',"3 - English")
        print("=" * 40)

        while True:
            choice = input("Тілді таңдаңыз / Выберите язык / Choose language: ")

            if choice == "1":
                return "kz"
            elif choice == "2":
                return "ru"
            elif choice == "3":
                return "en"
            else:
                print("Қате енгізу!")

    def show_section(self, key):
        print("\n" + "=" * 50)
        print(self.content[key])
        print("=" * 50)

    def menu(self):
        while True:
            print("\n" + "=" * 50)

            for number, title in self.content["menu"].items():
                print(f"{number}. {title}")

            print("0. Exit")

            choice = input("\n>> ")

            if choice == "0":
                print("Goodbye!")
                break

            sections = {
                "1": "about",
                "2": "goal",
                "3": "it_story",
                "4": "mentor",
                "5": "progress",
                "6": "hobbies",
                "7": "works",
                "8": "github"
            }

            if choice in sections:
                self.show_section(sections[choice])
            else:
                print("Invalid choice!")


portfolio = Portfolio("data.json")
portfolio.menu()
