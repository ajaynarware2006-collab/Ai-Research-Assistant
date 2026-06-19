from history import save_histroy
from datetime import datetime

def display_summary(data):
    now=datetime.now()
    if "error" in data:
        timestamp=now.strftime("%d/%m/%Y, %H:%M:%S")
        save_histroy(f"{data["error"]}, Time -> {timestamp}")
        return (data["error"])
    else:
        timestamp=now.strftime("%d/%m/%Y, %H:%M:%S")
        title=data["title"]
        summary=data["extract"]
        save_histroy(f"Title -> {title}, Time -> {timestamp}")
        return f"Title :- {title}\n{summary}"

    
    
