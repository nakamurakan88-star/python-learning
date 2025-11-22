import requests
import json
from datetime import datetime

url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)
data = response.json()

print("===== API Response =====")
print(json.dumps(data, indent=2, ensure_ascii=False))

timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
filename = f"api_result_{timestamp}"

with open(filename,"w",encoding="utf-8")as f:
    json.dump(data,f,ensure_ascii=False, indent=2)

print(f"\nデータを保存しました：{filename}")
