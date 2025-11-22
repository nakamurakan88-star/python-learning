import requests
import json
from datetime import datetime 

url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)
data = response.json()

print("=== Docker Mini Project ===")
print("APIデータ取得に成功しました")
print(data)

timestanp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"docker_api_result_{timestanp}.json"

with open(filename,"w", encoding="utf-8")as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"保存しました:{filename}")
