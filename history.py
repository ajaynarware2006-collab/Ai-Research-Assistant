def save_histroy(data):
    with open("history.txt","a") as f:
        f.write(f"{data}\n")

def view_history():
    with open("history.txt","r") as f:
        content=f.read()
        print(content)
    
def clear_history():
    with open("history.txt","w") as f:
        print("History cleared")