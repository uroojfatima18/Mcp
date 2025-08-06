# MCP(model-context-porotocol) Hello-World

## Server

- first  import MCP and i add context like data name (docs) .
- Define tools and one isto read that docs and one is for edit docs .

Command for run this file:
```python
uv run uvicorn server:mcp_app --reload
```


## Client
For  client  we should have server first  in running mode   
- we paste localhost **url** from server side . 
- add **header** to explain which is accept.    
- **Body** basic Json rpc and its latest version ,method, id  and params.    
This is basic body which is neccassary to given.    

Then we simply run this python code by give this command:
```python
uv run python  client.py
```


 