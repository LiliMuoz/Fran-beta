# Asesoría Técnica - Proyecto Franco
## Agente IA para Zona Franca Colombia

**Fecha:** 13/01/2026  
**Versión:** 1.0  
**Elaborado para:** Área de Operaciones  

---

## 📋 Índice

1. [Resumen Ejecutivo](#1-resumen-ejecutivo)
2. [Arquitectura Propuesta](#2-arquitectura-propuesta)
3. [Componentes Técnicos](#3-componentes-técnicos)
4. [Integración con SharePoint](#4-integración-con-sharepoint)
5. [Autenticación y Seguridad](#5-autenticación-y-seguridad)
6. [Integración con Microsoft Teams](#6-integración-con-microsoft-teams)
7. [Stack Tecnológico Recomendado](#7-stack-tecnológico-recomendado)
8. [Plan de Implementación por Sprints](#8-plan-de-implementación-por-sprints)
9. [Métricas y Dashboard](#9-métricas-y-dashboard)
10. [Costos Estimados](#10-costos-estimados)
11. [Riesgos y Mitigaciones](#11-riesgos-y-mitigaciones)
12. [Recomendaciones Finales](#12-recomendaciones-finales)

---

## 1. Resumen Ejecutivo

### Objetivo
Desarrollar un agente de IA conversacional llamado **Franco** que asista al personal operativo con consultas sobre:
- Procesos internos
- Comercio exterior
- Régimen aduanero, tributario y cambiario
- Régimen de zonas francas en Colombia

### Enfoque Técnico Recomendado
Se propone implementar una arquitectura **RAG (Retrieval-Augmented Generation)** que combina:
- **Recuperación de información** desde SharePoint
- **Generación de respuestas** usando un LLM (Large Language Model)
- **Contexto empresarial** específico del régimen de zona franca

---

## 2. Arquitectura Propuesta

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         ARQUITECTURA FRANCO                              │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│   ┌──────────────┐     ┌──────────────┐     ┌──────────────────────┐   │
│   │   Usuario    │────▶│   Frontend   │────▶│    API Gateway       │   │
│   │  (Teams/Web) │     │  (React/Web) │     │   (Azure API Mgmt)   │   │
│   └──────────────┘     └──────────────┘     └──────────┬───────────┘   │
│                                                         │                │
│                              ┌──────────────────────────┼──────────┐    │
│                              │      BACKEND SERVICE     ▼          │    │
│                              │  ┌─────────────────────────────┐   │    │
│                              │  │     Orquestador (Python)    │   │    │
│                              │  │   - Semantic Kernel / LangChain │   │
│                              │  └─────────────┬───────────────┘   │    │
│                              │                │                    │    │
│                              │    ┌───────────┴───────────┐       │    │
│                              │    ▼                       ▼       │    │
│                              │ ┌──────────┐       ┌────────────┐  │    │
│                              │ │   RAG    │       │   Guardrails│  │    │
│                              │ │  Engine  │       │   & Filters │  │    │
│                              │ └────┬─────┘       └────────────┘  │    │
│                              └──────┼─────────────────────────────┘    │
│                                     │                                   │
│         ┌───────────────────────────┼───────────────────────────┐      │
│         │                           ▼                           │      │
│         │  ┌────────────────┐  ┌────────────┐  ┌─────────────┐ │      │
│         │  │   SharePoint   │  │   Vector   │  │   Azure     │ │      │
│         │  │   (Docs Base)  │  │  Database  │  │   OpenAI    │ │      │
│         │  │                │  │ (Embeddings)│  │   /Copilot  │ │      │
│         │  └────────────────┘  └────────────┘  └─────────────┘ │      │
│         │              CAPA DE DATOS & LLM                      │      │
│         └───────────────────────────────────────────────────────┘      │
│                                                                          │
│   ┌──────────────────────────────────────────────────────────────┐     │
│   │                    SERVICIOS TRANSVERSALES                    │     │
│   │  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐ │     │
│   │  │   Azure  │  │  Cosmos  │  │   App    │  │   Azure      │ │     │
│   │  │    AD    │  │    DB    │  │ Insights │  │   Monitor    │ │     │
│   │  │  (Auth)  │  │  (Logs)  │  │ (Metrics)│  │  (Alertas)   │ │     │
│   │  └──────────┘  └──────────┘  └──────────┘  └──────────────┘ │     │
│   └──────────────────────────────────────────────────────────────┘     │
│                                                                          │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Componentes Técnicos

### 3.1 Motor RAG (Retrieval-Augmented Generation)

**¿Por qué RAG?**
- Permite respuestas basadas **únicamente** en la documentación autorizada
- Evita "alucinaciones" del modelo
- Cumple con el requisito de "no acceder a información externa"
- Facilita la trazabilidad de las respuestas

**Flujo del RAG:**

```
1. Usuario hace pregunta
      ↓
2. Convertir pregunta a embedding (vector)
      ↓
3. Buscar documentos relevantes en Vector DB
      ↓
4. Recuperar contexto de SharePoint
      ↓
5. Construir prompt con contexto + pregunta
      ↓
6. Enviar a LLM para generar respuesta
      ↓
7. Aplicar guardrails y filtros
      ↓
8. Devolver respuesta al usuario
      ↓
9. Registrar conversación en auditoría
```

### 3.2 Procesamiento de Documentos

```python
# Ejemplo de pipeline de ingesta de documentos
class DocumentProcessor:
    """
    Pipeline para procesar documentos de SharePoint
    y convertirlos en embeddings para búsqueda semántica
    """
    
    def __init__(self):
        self.chunk_size = 1000  # tokens por fragmento
        self.chunk_overlap = 200  # solapamiento
        
    def process_document(self, doc_content, metadata):
        # 1. Extraer texto del documento
        text = self.extract_text(doc_content)
        
        # 2. Dividir en chunks
        chunks = self.split_into_chunks(text)
        
        # 3. Generar embeddings
        embeddings = self.generate_embeddings(chunks)
        
        # 4. Almacenar en Vector DB con metadata
        self.store_embeddings(embeddings, metadata)
        
        return {
            "document_id": metadata["id"],
            "chunks_processed": len(chunks),
            "status": "indexed"
        }
```

---

## 4. Integración con SharePoint

### 4.1 Opciones de Integración

| Opción | Descripción | Pros | Contras |
|--------|-------------|------|---------|
| **Microsoft Graph API** | API oficial de Microsoft | Oficial, segura, bien documentada | Requiere permisos específicos |
| **SharePoint REST API** | API nativa de SharePoint | Acceso directo a listas/bibliotecas | Más compleja |
| **Power Automate** | Flujos automatizados | Sin código, fácil de usar | Limitaciones de escala |

### 4.2 Recomendación: Microsoft Graph API

```python
# Ejemplo de integración con SharePoint via Graph API
import requests
from azure.identity import ClientSecretCredential

class SharePointConnector:
    def __init__(self, tenant_id, client_id, client_secret, site_id):
        self.credential = ClientSecretCredential(
            tenant_id=tenant_id,
            client_id=client_id,
            client_secret=client_secret
        )
        self.site_id = site_id
        self.graph_url = "https://graph.microsoft.com/v1.0"
        
    def get_documents_from_library(self, library_name):
        """Obtiene documentos de una biblioteca de SharePoint"""
        token = self.credential.get_token("https://graph.microsoft.com/.default")
        headers = {"Authorization": f"Bearer {token.token}"}
        
        url = f"{self.graph_url}/sites/{self.site_id}/drives"
        response = requests.get(url, headers=headers)
        
        # Filtrar por biblioteca específica
        drives = response.json().get("value", [])
        library = next((d for d in drives if d["name"] == library_name), None)
        
        if library:
            items_url = f"{self.graph_url}/drives/{library['id']}/root/children"
            items_response = requests.get(items_url, headers=headers)
            return items_response.json().get("value", [])
        
        return []
    
    def download_document_content(self, drive_id, item_id):
        """Descarga el contenido de un documento"""
        token = self.credential.get_token("https://graph.microsoft.com/.default")
        headers = {"Authorization": f"Bearer {token.token}"}
        
        url = f"{self.graph_url}/drives/{drive_id}/items/{item_id}/content"
        response = requests.get(url, headers=headers)
        
        return response.content
```

### 4.3 Estructura Recomendada en SharePoint

```
📁 Franco_Knowledge_Base/
├── 📁 01_Procesos_Internos/
│   ├── Manual_Operaciones.docx
│   ├── Procedimientos_Ingreso_Vehiculos.pdf
│   └── Guia_Rapida_Operadores.docx
│
├── 📁 02_Regimen_Aduanero/
│   ├── Normativa_Aduanera_2026.pdf
│   ├── Procedimientos_DUA.docx
│   └── FAQ_Aduanas.docx
│
├── 📁 03_Comercio_Exterior/
│   ├── Regulaciones_Importacion.pdf
│   ├── Regulaciones_Exportacion.pdf
│   └── Acuerdos_Comerciales.docx
│
├── 📁 04_Regimen_Tributario/
│   ├── IVA_Zona_Franca.pdf
│   ├── Beneficios_Tributarios.docx
│   └── Obligaciones_Fiscales.pdf
│
├── 📁 05_Regimen_Cambiario/
│   ├── Normativa_Divisas.pdf
│   └── Procedimientos_Cambio.docx
│
└── 📁 06_Zona_Franca_Colombia/
    ├── Decreto_Zonas_Francas.pdf
    ├── Requisitos_Usuarios.docx
    └── Beneficios_ZF.pdf
```

### 4.4 Sincronización de Documentos

```python
# Servicio de sincronización programada
class DocumentSyncService:
    """
    Sincroniza documentos de SharePoint con la base de vectores
    Se ejecuta periódicamente para mantener el conocimiento actualizado
    """
    
    def __init__(self, sharepoint_connector, vector_store, processor):
        self.sharepoint = sharepoint_connector
        self.vector_store = vector_store
        self.processor = processor
        
    async def sync_library(self, library_name):
        """Sincroniza una biblioteca completa"""
        documents = self.sharepoint.get_documents_from_library(library_name)
        
        results = {
            "processed": 0,
            "updated": 0,
            "errors": []
        }
        
        for doc in documents:
            try:
                # Verificar si necesita actualización
                if self._needs_update(doc):
                    content = self.sharepoint.download_document_content(
                        doc["parentReference"]["driveId"],
                        doc["id"]
                    )
                    
                    metadata = {
                        "id": doc["id"],
                        "name": doc["name"],
                        "library": library_name,
                        "modified": doc["lastModifiedDateTime"],
                        "web_url": doc["webUrl"]
                    }
                    
                    # Procesar e indexar
                    await self.processor.process_document(content, metadata)
                    results["updated"] += 1
                    
                results["processed"] += 1
                
            except Exception as e:
                results["errors"].append({
                    "document": doc["name"],
                    "error": str(e)
                })
                
        return results
    
    def _needs_update(self, doc):
        """Verifica si el documento ha sido modificado"""
        existing = self.vector_store.get_document_metadata(doc["id"])
        if not existing:
            return True
        return doc["lastModifiedDateTime"] > existing["modified"]
```

---

## 5. Autenticación y Seguridad

### 5.1 Integración con Azure Active Directory

```
┌─────────────────────────────────────────────────────────────────┐
│                    FLUJO DE AUTENTICACIÓN                        │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   Usuario          Frontend          Backend          Azure AD  │
│      │                │                 │                │      │
│      │───Accede───▶│                 │                │      │
│      │                │──Redirect──▶│                │      │
│      │                │                 │                │      │
│      │◀──Login Azure AD────────────────────────────────│      │
│      │                │                 │                │      │
│      │──Credenciales──────────────────────────────────▶│      │
│      │                │                 │                │      │
│      │◀──Token + Claims────────────────────────────────│      │
│      │                │                 │                │      │
│      │───Token───▶│                 │                │      │
│      │                │──Validar Token─▶│                │      │
│      │                │                 │──Verificar──▶│      │
│      │                │                 │◀──OK + Roles──│      │
│      │                │◀──Autorizado────│                │      │
│      │◀──Respuesta───│                 │                │      │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 Roles y Permisos

| Rol | Permisos | Descripción |
|-----|----------|-------------|
| `Franco.User` | Consultar, Ver historial propio | Personal operario |
| `Franco.Admin` | Gestionar usuarios, Ver métricas, Configurar | Jefe de Tecnología |
| `Franco.Auditor` | Ver todas las conversaciones, Exportar logs | Auditoría |

### 5.3 Implementación de Seguridad

```python
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2AuthorizationCodeBearer
from jose import JWTError, jwt
import httpx

app = FastAPI()

# Configuración Azure AD
AZURE_AD_TENANT_ID = "your-tenant-id"
AZURE_AD_CLIENT_ID = "your-client-id"
AZURE_AD_AUDIENCE = f"api://{AZURE_AD_CLIENT_ID}"

oauth2_scheme = OAuth2AuthorizationCodeBearer(
    authorizationUrl=f"https://login.microsoftonline.com/{AZURE_AD_TENANT_ID}/oauth2/v2.0/authorize",
    tokenUrl=f"https://login.microsoftonline.com/{AZURE_AD_TENANT_ID}/oauth2/v2.0/token"
)

class User:
    def __init__(self, id: str, email: str, name: str, roles: list):
        self.id = id
        self.email = email
        self.name = name
        self.roles = roles

async def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    """Valida el token y extrae información del usuario"""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudieron validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Obtener claves públicas de Azure AD
        jwks_url = f"https://login.microsoftonline.com/{AZURE_AD_TENANT_ID}/discovery/v2.0/keys"
        async with httpx.AsyncClient() as client:
            response = await client.get(jwks_url)
            jwks = response.json()
        
        # Decodificar y validar token
        payload = jwt.decode(
            token,
            jwks,
            algorithms=["RS256"],
            audience=AZURE_AD_AUDIENCE,
            issuer=f"https://login.microsoftonline.com/{AZURE_AD_TENANT_ID}/v2.0"
        )
        
        return User(
            id=payload.get("oid"),
            email=payload.get("preferred_username"),
            name=payload.get("name"),
            roles=payload.get("roles", [])
        )
        
    except JWTError:
        raise credentials_exception

def require_role(required_role: str):
    """Decorador para verificar roles"""
    async def role_checker(user: User = Depends(get_current_user)):
        if required_role not in user.roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Se requiere el rol: {required_role}"
            )
        return user
    return role_checker
```

### 5.4 Guardrails de Seguridad

```python
class ContentGuardrails:
    """
    Filtros de seguridad para las respuestas del agente
    Cumple con las reglas del negocio establecidas
    """
    
    def __init__(self):
        self.sensitive_patterns = [
            r'\b\d{10,}\b',  # Números de identificación largos
            r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b',  # Emails
            r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b',  # Teléfonos
        ]
        
        self.forbidden_topics = [
            "información personal de empleados",
            "datos bancarios",
            "contraseñas",
            "información confidencial no autorizada"
        ]
    
    def filter_response(self, response: str, user_role: str) -> str:
        """Filtra contenido sensible según el rol del usuario"""
        filtered = response
        
        # Aplicar filtros según rol
        if user_role != "Franco.Admin":
            for pattern in self.sensitive_patterns:
                filtered = re.sub(pattern, "[INFORMACIÓN RESTRINGIDA]", filtered)
        
        return filtered
    
    def validate_query(self, query: str) -> tuple[bool, str]:
        """Valida que la consulta sea apropiada"""
        query_lower = query.lower()
        
        for topic in self.forbidden_topics:
            if topic in query_lower:
                return False, f"No puedo proporcionar información sobre: {topic}"
        
        return True, ""
    
    def ensure_professional_tone(self, response: str) -> str:
        """Asegura un tono profesional y cordial"""
        # Agregar saludo si no existe
        if not response.startswith(("Hola", "Buenos", "Gracias")):
            response = f"Gracias por tu consulta. {response}"
        
        # Agregar ofrecimiento de ayuda adicional
        if "?" not in response[-50:]:
            response += "\n\n¿Hay algo más en lo que pueda ayudarte?"
        
        return response
```

---

## 6. Integración con Microsoft Teams

### 6.1 Opciones de Integración

| Opción | Complejidad | Recomendación |
|--------|-------------|---------------|
| **Bot Framework + Teams** | Media | ✅ Recomendada |
| **Power Virtual Agents** | Baja | Para MVPs rápidos |
| **Copilot Studio** | Baja-Media | Si ya usan Copilot |

### 6.2 Arquitectura del Bot de Teams

```
┌────────────────────────────────────────────────────────────┐
│                    BOT DE TEAMS - FRANCO                    │
├────────────────────────────────────────────────────────────┤
│                                                             │
│   Microsoft Teams                                           │
│        │                                                    │
│        ▼                                                    │
│   ┌─────────────┐      ┌─────────────────────────────┐    │
│   │  Bot        │      │    Azure Bot Service        │    │
│   │  Channel    │◀────▶│    - Messaging endpoint     │    │
│   │             │      │    - State management       │    │
│   └─────────────┘      └──────────────┬──────────────┘    │
│                                        │                   │
│                                        ▼                   │
│                        ┌─────────────────────────────┐    │
│                        │    Backend Franco API       │    │
│                        │    - RAG Engine             │    │
│                        │    - Conversation Handler   │    │
│                        └─────────────────────────────┘    │
│                                                             │
└────────────────────────────────────────────────────────────┘
```

### 6.3 Implementación del Bot

```python
# bot.py - Bot de Teams para Franco
from botbuilder.core import ActivityHandler, TurnContext, ConversationState
from botbuilder.schema import ChannelAccount, Activity, ActivityTypes
import aiohttp

class FrancoBot(ActivityHandler):
    def __init__(self, conversation_state: ConversationState, franco_api_url: str):
        self.conversation_state = conversation_state
        self.franco_api_url = franco_api_url
        self.conversation_data_accessor = conversation_state.create_property("ConversationData")
    
    async def on_message_activity(self, turn_context: TurnContext):
        """Maneja mensajes entrantes del usuario"""
        user_message = turn_context.activity.text
        user_id = turn_context.activity.from_property.id
        user_name = turn_context.activity.from_property.name
        
        # Indicador de escritura
        await turn_context.send_activity(Activity(type=ActivityTypes.typing))
        
        # Llamar al API de Franco
        response = await self._call_franco_api(
            message=user_message,
            user_id=user_id,
            user_name=user_name,
            conversation_id=turn_context.activity.conversation.id
        )
        
        # Enviar respuesta con formato de Adaptive Card
        await turn_context.send_activity(
            self._create_response_card(response)
        )
    
    async def _call_franco_api(self, message: str, user_id: str, 
                                user_name: str, conversation_id: str) -> dict:
        """Llama al API de Franco para obtener respuesta"""
        async with aiohttp.ClientSession() as session:
            payload = {
                "message": message,
                "user_id": user_id,
                "user_name": user_name,
                "conversation_id": conversation_id,
                "channel": "teams"
            }
            
            async with session.post(
                f"{self.franco_api_url}/chat",
                json=payload,
                headers={"Content-Type": "application/json"}
            ) as resp:
                return await resp.json()
    
    def _create_response_card(self, response: dict) -> Activity:
        """Crea una Adaptive Card con la respuesta"""
        card = {
            "type": "AdaptiveCard",
            "$schema": "http://adaptivecards.io/schemas/adaptive-card.json",
            "version": "1.4",
            "body": [
                {
                    "type": "TextBlock",
                    "text": response.get("answer", ""),
                    "wrap": True
                }
            ]
        }
        
        # Agregar fuentes si existen
        if response.get("sources"):
            card["body"].append({
                "type": "TextBlock",
                "text": "📚 Fuentes:",
                "weight": "Bolder",
                "spacing": "Medium"
            })
            
            for source in response["sources"]:
                card["body"].append({
                    "type": "TextBlock",
                    "text": f"• [{source['name']}]({source['url']})",
                    "wrap": True,
                    "size": "Small"
                })
        
        # Botón de feedback
        card["actions"] = [
            {
                "type": "Action.Submit",
                "title": "👍 Útil",
                "data": {"feedback": "positive", "response_id": response.get("id")}
            },
            {
                "type": "Action.Submit", 
                "title": "👎 No útil",
                "data": {"feedback": "negative", "response_id": response.get("id")}
            }
        ]
        
        return Activity(
            type=ActivityTypes.message,
            attachments=[{
                "contentType": "application/vnd.microsoft.card.adaptive",
                "content": card
            }]
        )
    
    async def on_members_added_activity(self, members_added: list[ChannelAccount], 
                                        turn_context: TurnContext):
        """Mensaje de bienvenida cuando se agrega el bot"""
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                welcome_text = """
¡Hola! 👋 Soy **Franco**, tu asistente de operaciones para Zona Franca.

Puedo ayudarte con consultas sobre:
• 📋 Procesos internos y procedimientos
• 🚢 Comercio exterior
• 📜 Régimen aduanero y tributario
• 💱 Régimen cambiario
• 🏭 Zona Franca Colombia

**¿En qué puedo ayudarte hoy?**
                """
                await turn_context.send_activity(welcome_text)
```

---

## 7. Stack Tecnológico Recomendado

### 7.1 Opción A: Stack Microsoft (Recomendada)

| Capa | Tecnología | Justificación |
|------|------------|---------------|
| **Frontend Web** | React + Fluent UI | Consistencia con ecosistema Microsoft |
| **Backend API** | Python + FastAPI | Ecosistema ML/AI maduro |
| **Orquestador IA** | Semantic Kernel | SDK oficial Microsoft para IA |
| **LLM** | Azure OpenAI (GPT-4) | Cumplimiento, SLA empresarial |
| **Vector DB** | Azure AI Search | Integración nativa con Azure |
| **Base de datos** | Azure Cosmos DB | Logs, historial, métricas |
| **Autenticación** | Azure AD / Entra ID | Ya existente en la organización |
| **Bot** | Azure Bot Service | Integración Teams nativa |
| **Hosting** | Azure App Service | PaaS, escalabilidad |
| **CI/CD** | Azure DevOps | Integración completa |

### 7.2 Opción B: Stack Open Source

| Capa | Tecnología | Justificación |
|------|------------|---------------|
| **Frontend Web** | React + Tailwind | Flexibilidad |
| **Backend API** | Python + FastAPI | Ecosistema ML/AI |
| **Orquestador IA** | LangChain | Popular, bien documentado |
| **LLM** | Azure OpenAI o Claude | Alta calidad de respuestas |
| **Vector DB** | Qdrant / Pinecone | Performance, escalabilidad |
| **Base de datos** | PostgreSQL | Robustez, costo |
| **Autenticación** | Azure AD (MSAL) | Requisito del cliente |
| **Bot** | Bot Framework SDK | Compatible con Teams |

### 7.3 Dependencias Python

```txt
# requirements.txt
fastapi==0.109.0
uvicorn[standard]==0.27.0
python-jose[cryptography]==3.3.0
httpx==0.26.0
pydantic==2.5.3

# Azure
azure-identity==1.15.0
azure-storage-blob==12.19.0
azure-cosmos==4.5.1
azure-search-documents==11.4.0

# IA/ML
openai==1.10.0
semantic-kernel==0.5.0
tiktoken==0.5.2
langchain==0.1.0

# Bot Framework
botbuilder-core==4.14.8
botbuilder-integration-aiohttp==4.14.8

# Procesamiento de documentos
pypdf2==3.0.1
python-docx==1.1.0
beautifulsoup4==4.12.3

# Utilidades
python-multipart==0.0.6
python-dotenv==1.0.0
```

---

## 8. Plan de Implementación por Sprints

### Sprint 0: Preparación (2 semanas)

| Tarea | Responsable | Entregable |
|-------|-------------|------------|
| Configurar entorno Azure | DevOps | Suscripción, recursos base |
| Definir estructura SharePoint | Product Owner | Bibliotecas organizadas |
| Crear App Registration Azure AD | DevOps | Client ID, permisos |
| Configurar repositorio y CI/CD | DevOps | Pipeline base |

### Sprint 1: MVP Backend (3 semanas)

```
Objetivos:
✅ API básica funcionando
✅ Integración con SharePoint
✅ Pipeline de ingesta de documentos
✅ RAG básico operativo

Historias de Usuario:
- [ ] Como sistema, debo poder conectarme a SharePoint y leer documentos
- [ ] Como sistema, debo poder indexar documentos en la base de vectores
- [ ] Como sistema, debo poder responder preguntas usando RAG
```

### Sprint 2: Autenticación y Seguridad (2 semanas)

```
Objetivos:
✅ Autenticación con Azure AD
✅ Roles y permisos implementados
✅ Guardrails de contenido
✅ Auditoría de conversaciones

Historias de Usuario:
- [ ] Como usuario, debo autenticarme con mi cuenta corporativa
- [ ] Como admin, debo poder ver todas las conversaciones
- [ ] Como sistema, debo registrar todas las interacciones
```

### Sprint 3: Frontend Web (3 semanas)

```
Objetivos:
✅ Interfaz de chat responsive
✅ Login integrado
✅ Historial de conversaciones
✅ UI/UX pulida

Historias de Usuario:
- [ ] Como operador, quiero chatear con Franco desde mi navegador
- [ ] Como operador, quiero ver mi historial de consultas
- [ ] Como operador, quiero dar feedback sobre las respuestas
```

### Sprint 4: Integración Teams (2 semanas)

```
Objetivos:
✅ Bot de Teams funcionando
✅ Adaptive Cards
✅ Notificaciones
✅ Instalación en tenant

Historias de Usuario:
- [ ] Como operador, quiero chatear con Franco desde Teams
- [ ] Como operador, quiero recibir respuestas con formato enriquecido
```

### Sprint 5: Dashboard y Métricas (2 semanas)

```
Objetivos:
✅ Dashboard de administración
✅ KPIs implementados
✅ Reportes exportables
✅ Alertas configuradas

Historias de Usuario:
- [ ] Como admin, quiero ver métricas de uso
- [ ] Como admin, quiero ver precisión de respuestas
- [ ] Como admin, quiero exportar reportes
```

### Sprint 6: Optimización y UAT (2 semanas)

```
Objetivos:
✅ Performance < 60 segundos
✅ Pruebas de aceptación
✅ Documentación
✅ Capacitación usuarios

Actividades:
- [ ] Pruebas de carga
- [ ] Ajuste fino del modelo
- [ ] Capacitación a operadores
- [ ] Go-live
```

### Cronograma Visual

```
Semana:  1  2  3  4  5  6  7  8  9  10 11 12 13 14 15 16
         ├──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┼──┤
Sprint 0 ████                                           Preparación
Sprint 1    ██████████                                  Backend MVP
Sprint 2             ██████                             Autenticación
Sprint 3                   ██████████                   Frontend
Sprint 4                            ██████              Teams Bot
Sprint 5                                  ██████        Dashboard
Sprint 6                                        ██████  UAT & Go-live
```

---

## 9. Métricas y Dashboard

### 9.1 KPIs a Implementar

```python
class MetricsService:
    """Servicio de métricas para el dashboard de Franco"""
    
    async def get_dashboard_metrics(self, date_range: tuple) -> dict:
        return {
            # KPI 1: Preguntas contestadas adecuadamente
            "accuracy": {
                "total_questions": await self._count_questions(date_range),
                "positive_feedback": await self._count_positive_feedback(date_range),
                "accuracy_rate": await self._calculate_accuracy(date_range),
                "target": 0.85  # 85% objetivo
            },
            
            # KPI 2: Promedio de solicitudes por lapso
            "throughput": {
                "daily_average": await self._avg_daily_requests(date_range),
                "hourly_distribution": await self._hourly_distribution(date_range),
                "peak_hours": await self._identify_peak_hours(date_range)
            },
            
            # KPI 3: Porcentaje de uso
            "usage": {
                "active_users": await self._count_active_users(date_range),
                "total_users": await self._count_total_users(),
                "usage_rate": await self._calculate_usage_rate(date_range),
                "avg_session_duration": await self._avg_session_duration(date_range)
            },
            
            # KPI 4: Solicitudes por usuario
            "per_user": {
                "avg_requests_per_user": await self._avg_requests_per_user(date_range),
                "top_users": await self._get_top_users(date_range, limit=10),
                "user_distribution": await self._user_distribution(date_range)
            },
            
            # Métricas adicionales
            "performance": {
                "avg_response_time_ms": await self._avg_response_time(date_range),
                "p95_response_time_ms": await self._p95_response_time(date_range),
                "target_ms": 60000  # < 60 segundos
            },
            
            "escalations": {
                "total_escalations": await self._count_escalations(date_range),
                "escalation_rate": await self._calculate_escalation_rate(date_range),
                "reasons": await self._escalation_reasons(date_range)
            }
        }
```

### 9.2 Modelo de Datos para Auditoría

```python
# models.py
from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class ConversationLog(BaseModel):
    """Registro de conversación para auditoría"""
    id: str
    conversation_id: str
    user_id: str
    user_name: str
    user_role: str
    channel: str  # "web" | "teams"
    
    # Mensaje
    user_message: str
    bot_response: str
    
    # Contexto RAG
    sources_used: List[dict]  # Documentos utilizados
    confidence_score: float
    
    # Timing
    timestamp: datetime
    response_time_ms: int
    
    # Feedback
    user_feedback: Optional[str]  # "positive" | "negative" | None
    feedback_comment: Optional[str]
    
    # Escalación
    escalated: bool = False
    escalation_reason: Optional[str]

class AuditTrail(BaseModel):
    """Registro de auditoría de acciones administrativas"""
    id: str
    action: str  # "user_created", "role_changed", "document_indexed"
    performed_by: str
    target_entity: str
    details: dict
    timestamp: datetime
    ip_address: str
```

### 9.3 Dashboard UI (Wireframe)

```
┌────────────────────────────────────────────────────────────────────┐
│  🤖 FRANCO - Dashboard Administrativo                    [Usuario ▼]│
├────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐ ┌────────────┐│
│  │ 📊 Precisión │ │ 📈 Consultas │ │ 👥 Usuarios  │ │ ⏱️ Tiempo  ││
│  │    87.3%     │ │    1,234     │ │     45/52    │ │   12.3s    ││
│  │   ▲ +2.1%    │ │   ▲ +156     │ │   86.5%      │ │  ▼ -3.2s   ││
│  └──────────────┘ └──────────────┘ └──────────────┘ └────────────┘│
│                                                                     │
│  ┌────────────────────────────────┐ ┌────────────────────────────┐ │
│  │  Consultas por Hora            │ │  Top Categorías            │ │
│  │  ▁▂▃▅▇█▇▅▃▂▁▁▂▃▄▅▆▇█▆▄▂▁      │ │  ████████ Aduanas (45%)    │ │
│  │  8  10 12 14 16 18 20 22       │ │  █████ Zona Franca (28%)   │ │
│  │                                 │ │  ███ Tributario (15%)      │ │
│  │                                 │ │  ██ Otros (12%)            │ │
│  └────────────────────────────────┘ └────────────────────────────┘ │
│                                                                     │
│  ┌──────────────────────────────────────────────────────────────┐  │
│  │  Últimas Conversaciones                           [Ver todas] │  │
│  ├──────────────────────────────────────────────────────────────┤  │
│  │  👤 Juan Pérez    "¿Cuál es el proceso para...?"   👍  12:34 │  │
│  │  👤 María López   "Necesito saber sobre DUA..."    👎  12:28 │  │
│  │  👤 Carlos Ruiz   "¿Qué documentos necesito...?"   👍  12:15 │  │
│  └──────────────────────────────────────────────────────────────┘  │
│                                                                     │
└────────────────────────────────────────────────────────────────────┘
```

---

## 10. Costos Estimados

### 10.1 Costos Mensuales Azure (Estimación)

| Servicio | SKU | Costo/Mes USD |
|----------|-----|---------------|
| Azure OpenAI | GPT-4 (~100K tokens/día) | $300 - $500 |
| Azure AI Search | Basic (15GB) | $75 |
| Azure App Service | P1v3 (Backend) | $150 |
| Azure Cosmos DB | 400 RU/s | $25 |
| Azure Bot Service | S1 | $500 |
| Azure Storage | LRS 50GB | $5 |
| Azure AD | P1 (incluido si ya tienen M365) | $0 |
| **Total Estimado** | | **$1,055 - $1,255/mes** |

### 10.2 Costos de Desarrollo (One-time)

| Concepto | Horas | Costo (estimado) |
|----------|-------|------------------|
| Desarrollo Backend | 240h | Variable según equipo |
| Desarrollo Frontend | 160h | Variable según equipo |
| Bot Teams | 80h | Variable según equipo |
| DevOps/Infraestructura | 60h | Variable según equipo |
| QA/Testing | 80h | Variable según equipo |
| **Total** | **620h** | **A definir** |

### 10.3 Alternativa: Microsoft Copilot Studio

Si el presupuesto o tiempo es limitado, considerar **Copilot Studio** (antes Power Virtual Agents):

| Aspecto | Copilot Studio | Desarrollo Custom |
|---------|----------------|-------------------|
| Tiempo implementación | 4-6 semanas | 12-16 semanas |
| Costo mensual | ~$200/mes | $1,000+/mes |
| Personalización | Limitada | Total |
| Integración SharePoint | Nativa | Requiere desarrollo |
| Integración Teams | Nativa | Requiere desarrollo |
| Escalabilidad | Limitada | Alta |

---

## 11. Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| **Baja calidad de respuestas** | Media | Alto | Ajuste fino de prompts, feedback loop, revisión de documentación base |
| **Documentación desactualizada en SharePoint** | Alta | Alto | Sincronización automática, alertas de documentos no actualizados |
| **Resistencia al cambio de usuarios** | Media | Medio | Capacitación, UX intuitiva, soporte inicial intensivo |
| **Tiempos de respuesta > 60s** | Media | Alto | Caché de embeddings, optimización de queries, CDN |
| **Costos superiores al presupuesto** | Media | Medio | Monitoreo de uso, alertas de costos, rate limiting |
| **Problemas de integración con AD** | Baja | Alto | Pruebas tempranas, coordinación con TI |
| **Incumplimiento de normativas** | Baja | Crítico | Auditoría continua, guardrails robustos, revisión legal |

---

## 12. Recomendaciones Finales

### ✅ Recomendaciones Prioritarias

1. **Empezar con MVP acotado**
   - Iniciar con 1-2 bibliotecas de SharePoint
   - Validar con grupo piloto de 5-10 usuarios
   - Iterar basándose en feedback real

2. **Priorizar calidad de la base de conocimientos**
   - La calidad de Franco depende 80% de la documentación
   - Invertir tiempo en organizar y actualizar documentos
   - Establecer proceso de actualización continua

3. **Implementar feedback loop desde el día 1**
   - Botones de 👍/👎 en cada respuesta
   - Analizar respuestas negativas semanalmente
   - Ajustar prompts y documentación según feedback

4. **No subestimar el change management**
   - Comunicación clara del alcance y limitaciones
   - Capacitación práctica a usuarios
   - Identificar "champions" en cada área

### 🎯 Criterios de Éxito

| Criterio | Métrica | Target |
|----------|---------|--------|
| Adopción | % usuarios activos | > 80% a los 3 meses |
| Precisión | Feedback positivo | > 85% |
| Eficiencia | Reducción tiempo consultas | > 30% |
| Satisfacción | NPS usuarios | > 50 |
| Disponibilidad | Uptime | > 99.5% |

### 📋 Próximos Pasos Inmediatos

1. [ ] Validar presupuesto y timeline con sponsor
2. [ ] Definir MVP scope con Product Owner
3. [ ] Configurar entorno Azure
4. [ ] Organizar documentación en SharePoint
5. [ ] Kickoff Sprint 0

---

## Anexos

### A. Glosario Técnico

| Término | Definición |
|---------|------------|
| **RAG** | Retrieval-Augmented Generation - Técnica que combina búsqueda de información con generación de texto |
| **Embedding** | Representación vectorial de texto para búsqueda semántica |
| **Vector DB** | Base de datos optimizada para almacenar y buscar embeddings |
| **LLM** | Large Language Model - Modelo de lenguaje de gran escala |
| **Guardrails** | Filtros de seguridad para controlar respuestas del modelo |

### B. Referencias

- [Azure OpenAI Service Documentation](https://learn.microsoft.com/azure/ai-services/openai/)
- [Microsoft Graph API - SharePoint](https://learn.microsoft.com/graph/sharepoint-concept-overview)
- [Bot Framework SDK](https://learn.microsoft.com/azure/bot-service/)
- [Semantic Kernel](https://learn.microsoft.com/semantic-kernel/)
- [Azure AI Search](https://learn.microsoft.com/azure/search/)

---

*Documento preparado por: Equipo de Asesoría Técnica*  
*Fecha: 13/01/2026*  
*Versión: 1.0*
