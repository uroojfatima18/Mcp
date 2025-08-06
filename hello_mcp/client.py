import requests
url="http://localhost:8000/mcp/"

header={
    "Accept":"application/json,text/event-stream",}

body={
    "jsonrpc": "2.0",
    "method": "tools/call",
    "id": 1,
    "params":{}
}

response = requests.post(url, headers=header, json=body)
print(response.text)

print("- "*100)