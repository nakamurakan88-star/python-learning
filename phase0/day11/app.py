import requests

url = "https://jsonplaceholder.typicode.com/todos/1"
response = requests.get(url)

print("===== Docker 内での API 実行結果 =====")
print(response.json())

print("これはホスト側で書き換えたメッセージです")
