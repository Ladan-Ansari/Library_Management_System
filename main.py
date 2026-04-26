from add_book import add_book
from issue_book import issue_book
from show_book import show_book
from return_book import return_book


def library():
    width=40
    title="Library management systum "
    #print("\n" + "="*50)
    print("-"*(width-2))
    print("|" + title.center(width-2)+"|")
    #print("      (🕹️ Library management systum 📥) ")
    print("|" + title.center(width-2)+"|")
    print("-"*(width-2))

    #print("="*50)
    print("\n1. ➕Add Book")
    print("2. 📚Show Book")
    print("3. 🕹️Issue Book")
    print("4. 📱Return Book")
    print("5. ❌Exit")

    while True:
        
        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_book()

        elif choice == 2:
            show_book()

        elif choice == 3:
            issue_book()

        elif choice == 4:
            return_book()

        elif choice == 5:
            print("/n 🙏 Thank you for using library system /n")
            break

        else:
            print("/n❌ Invalid choice! plz enter choice in range ✔️ ")


library()
