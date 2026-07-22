from levels import level0, level2, level1


with open("assets/banner.txt", encoding="utf-8") as file:
    print(file.read())


print("Hello, and welcome to the automatic Bandit")

from levels import level1, level2, level0


def menu():
    print("""
=========================
      BANDIT AUTO
=========================

[0] Level 0
[1] Level 1
[2] Level 2
[00] Exit

""")

    choice = input("Level select: ")

    if choice == "0":
        level0.run()

    elif choice == "1":
        level1.run()

    elif choice == "2":
        level2.run()

    elif choise == "3":
        level3.run()

    elif choise == "4":
        level4.run()

    elif choice == "00":
        print("Enjoy the next 24 hours")

    else:
        print("Invalid option")


if __name__ == "__main__":
    menu()
