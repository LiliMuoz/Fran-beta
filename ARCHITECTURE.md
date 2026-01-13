# Propuesta de Arquitectura y Solución Técnica - Proyecto Franco

Basado en los requerimientos de integración con SharePoint, Teams y el uso de Copilot, se recomienda una arquitectura basada en **Microsoft Azure y el ecosistema Microsoft 365**.

## Opción Recomendada: Arquitectura RAG con Microsoft Copilot Studio

Esta opción es la más rápida para integrar SharePoint y Teams, cumpliendo con la seguridad de Active Directory nativamente.

### 1. Componentes Principales

*   **Interfaz de Usuario (Frontend):**
    *   **Microsoft Teams:** Canal principal para los asistentes de operación.
    *   **Portal Web (Opcional):** Web part en SharePoint o sitio web embebido para acceso fuera de Teams.
*   **Orquestador y Lógica (Core):**
    *   **Microsoft Copilot Studio:** Plataforma para configurar el flujo conversacional, las reglas de negocio y la conexión con fuentes de datos.
*   **Inteligencia Artificial (Brain):**
    *   **Azure OpenAI Service:** Integrado vía Copilot Studio (Generative Answers) para procesar las preguntas y generar respuestas naturales basadas *exclusivamente* en la documentación.
*   **Base de Conocimiento (Knowledge):**
    *   **SharePoint Online:** Repositorio de documentos (PDFs, Word, Excel) con la normatividad y procesos.
    *   **Indexación:** Copilot Studio puede indexar directamente sitios de SharePoint para usarlos en "Generative Answers".
*   **Seguridad e Identidad:**
    *   **Microsoft Entra ID (Azure AD):** Autenticación Single Sign-On (SSO) automática en Teams.

### 2. Flujo de Información (RAG - Retrieval Augmented Generation)

1.  **Usuario** hace una pregunta en Teams.
2.  **Copilot Studio** recibe la intención.
3.  El sistema busca en el índice de **SharePoint** los fragmentos de documentos más relevantes.
4.  Se envían la pregunta + los fragmentos encontrados al modelo **GPT (Azure OpenAI)**.
5.  El modelo genera una respuesta citando la fuente (requisito de "no alucinación").
6.  Si la respuesta no es satisfactoria o el tema es delicado, se activa el flujo de **Escalamiento a Humano**.

### 3. Dashboard y Métricas (KPIs)

Para cumplir con el requisito de métricas detalladas:
*   **Built-in Analytics:** Copilot Studio ofrece paneles de uso, satisfacción (CSAT) y resolución.
*   **Power BI Custom Dashboard:** Para métricas más específicas (ej. "calidad de respuesta evaluada por experto"), se pueden exportar los logs de conversación a **Azure Monitor / Application Insights** y conectarlos a Power BI.

### 4. Plan de Implementación (Roadmap)

1.  **Configuración del Entorno (Sprints 1-2):**
    *   Provisionar Azure OpenAI y Copilot Studio.
    *   Conectar SharePoint como fuente de conocimiento.
2.  **Desarrollo del Agente (Sprints 2-3):**
    *   Configurar "Generative Answers" restringido a los documentos.
    *   Implementar mensajes de bienvenida y manejo de errores.
    *   Configurar autenticación (Solo usuarios autorizados).
3.  **Integración y Pruebas (Sprint 4):**
    *   Despliegue en canal de pruebas de MS Teams.
    *   Validación con usuarios "Stakeholders" (BlackBird, Jefe Tecnología).
    *   Ajuste de prompts del sistema ("System Prompt") para asegurar tono y rol de "Tutor".
4.  **Dashboard y Despliegue (Sprint 5):**
    *   Configurar reportes en Power BI.
    *   Pase a producción.

## Consideraciones de Seguridad
*   **Data Residency:** Asegurar que los recursos de Azure estén en la región adecuada.
*   **Access Control:** El bot respetará los permisos de lectura de SharePoint del usuario que consulta (User-delegated access).

## Alternativa "Pro Code" (Custom Development)
Si se requiere un control total sobre la UI o la lógica de búsqueda (ej. un algoritmo de búsqueda híbrida muy específico), se usaría:
*   Frontend: React/Next.js + Bot Framework Web Chat.
*   Backend: Python (LangChain/Semantic Kernel).
*   Search: Azure AI Search directo.
*   Ventaja: Mayor flexibilidad. Desventaja: Mayor tiempo de desarrollo y mantenimiento.

**Recomendación:** Iniciar con **Copilot Studio** por la rapidez de integración con SharePoint y Teams.
