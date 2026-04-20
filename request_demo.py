# request_demo.py
import requests

response = requests.get("https://api.github.com")
print(response.status_code)    # 200 表示成功
print(response.json())         # 返回的 JSON 数据
