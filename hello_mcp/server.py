from mcp.server.fastmcp import FastMCP

mcp= FastMCP(name="hello-mcp",stateless_http=True)

docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}


@mcp.tool()
def read_docs(doc_id: str):
    return docs[doc_id]

@mcp.tool()
def edit_docs(doc_id:str ,content: str):
    docs[doc_id] = content
    return f"Document updated successfully"

mcp_app=mcp.streamable_http_app()