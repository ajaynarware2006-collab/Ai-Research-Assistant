from history import save_histroy,clear_history,view_history
from get_topic import get_topic
from menu import menu
from search import search_topic
from display import display_summary


def perform_research():
    topic=get_topic()
    print()
    search=search_topic(topic)
    view=display_summary(search)
    print(view)
    

while True: 

    user_choice={
    "1": perform_research,
    "2": view_history,
    "3":clear_history
    }

    choice=menu()
    if choice in user_choice:
        working_in=user_choice[choice]
        working_in()

    elif choice=="4":
        break

    else:
        print("Please enter only 1 , 2 , 3 or 4")
