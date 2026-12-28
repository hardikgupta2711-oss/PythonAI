import requests

URL="https://v2.jokeapi.dev/joke/Any?type=single"

def fetch_joke():
    try:
        response=requests.get(URL,timeout=10)

        if response.status_code==200:
            data=response.json()
            print(f"Setup: {data['joke']}")
            # print(f"Punchline:{data['punchline']}")
        else:
            print(f"API returned status code:{response.status_code}")

    except requests.exceptions.RequestException as e:
        print(f"[Network Error]Could not reach the API:{e}")

if __name__=="__main__":
    print("===LIVE PUBLIC API TEST ===\n")
    fetch_joke()