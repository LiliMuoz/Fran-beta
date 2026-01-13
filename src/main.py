from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Franco AI Agent API",
    description="API para el agente IA de Operaciones (Proyecto Franco)",
    version="0.1.0"
)

class QueryRequest(BaseModel):
    question: str
    user_id: str
    conversation_id: Optional[str] = None

class SourceDocument(BaseModel):
    title: str
    content: str
    source_url: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[SourceDocument]

@app.get("/")
async def root():
    return {"status": "online", "project": "Franco AI Agent"}

@app.post("/chat", response_model=QueryResponse)
async def chat_endpoint(request: QueryRequest = Body(...)):
    """
    Endpoint principal para consultar al agente.
    Aquí se integraría la lógica RAG con SharePoint y Azure OpenAI.
    """
    # TODO: Implementar lógica de recuperación (RAG)
    # 1. Vectorizar la pregunta (Embeddings)
    # 2. Buscar en Azure AI Search (SharePoint index)
    # 3. Construir prompt con contexto
    # 4. Llamar a Azure OpenAI (GPT-4)
    
    return QueryResponse(
        answer="Esta es una respuesta simulada. La lógica RAG debe ser implementada conectando Azure AI Search.",
        sources=[
            SourceDocument(
                title="Procedimiento Aduanero General.pdf",
                content="Fragmento relevante del documento...",
                source_url="https://empresa.sharepoint.com/sites/operaciones/docs/guia.pdf"
            )
        ]
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
