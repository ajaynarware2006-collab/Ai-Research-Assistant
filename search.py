import requests as rq
from urllib.parse import quote

def search_topic(topic):

    topic=topic.strip()
    url_topic=quote(topic)
    headers = {
    "User-Agent": "AIResearchAssistant"
    }
    url=f"https://en.wikipedia.org/api/rest_v1/page/summary/{url_topic}"

    response=rq.get(url,headers=headers)

    if response.status_code==200:

        data=response.json()
        
        if data["type"]=="disambiguation":
            return {"error": f"Topic {data["title"]} is ambiguous. Please be more specific."}
        else:
            return data
    
    else:
        return {"error": f"{response.status_code} Search not found"}
    