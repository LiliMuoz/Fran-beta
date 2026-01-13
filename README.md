# Proyecto Franco - Agente IA para Operaciones

## Información General
- **Cliente/Área:** Área de Operaciones
- **Sponsor:** Jefe de Tecnología
- **Product Owner:** Jefe de Tecnologías
- **Líder BlackBird:** Daniel Villareal
- **Fecha de levantamiento:** 13/01/2026
- **Metodología:** Scrum

## Objetivo del Negocio
Diseñar y poner en producción un agente IA que sirva como herramienta de apoyo para dar respuesta a consultas asociadas a procesos internos, comercio exterior, régimen aduanero, tributario, cambiario y en régimen de zonas francas en Colombia. Debe tener accesibilidad web, disponibilidad 24/7 y estar integrado a Microsoft Teams.

## KPIs
1. Cantidad de preguntas contestadas de manera adecuada.
2. Cantidad promedio de solicitudes recepcionadas en un determinado lapso de tiempo.
3. Porcentaje en tiempo de uso de la herramienta.
4. Cantidad de solicitudes por usuario.

## Alcance General
1. Capacitar y Orientar al personal interno del área de Operaciones.
2. Mejorar en un 30% la eficiencia en tiempos para la resolución de preguntas, trámites internos y relacionados al régimen franco.
3. IA como asistente/tutor operacional.
4. Mejorar la precisión de las actividades del equipo de operaciones.

## Definición de Usuarios
- **Personal Operario:** Busca respuestas certeras y ágiles.
- **Jefe de Tecnología (Admin):** Administra accesos y sincronización con AD.

## Historia de Usuario Principal
**Como** asistente de operación, **quiero** poder realizar consultas sobre el régimen aduanero **para** mejorar la eficiencia en resolución de problemas, procesos internos, procedimientos y políticas.

## Requerimientos Funcionales
- Respuestas certeras sobre procesos internos y normatividad.
- Actuar como tutor (ruta rápida de estudio).
- Uso de documentación base alojada en **SharePoint**.
- **No** inventar información (cero alucinaciones fuera de la base).
- **No** acceder a información externa no autorizada.
- Auditoría y registro de conversaciones.
- Manejo de roles y permisos (Seguridad).
- Escalado a humano cuando no sepa la respuesta.

## Consideraciones Técnicas
- **Integraciones:** SharePoint, Copilot (Microsoft Ecosystem).
- **Seguridad:** Roles, Permisos, Directorio Activo.
- **Performance:** Tiempo de carga < 60 segundos.
- **Interfaz:** Chat integrado a Teams, Diseño Responsive (Web).
- **Dashboard:** Métricas de usabilidad y efectividad.

## Definición de Done (DoD)
- Funcionalidad desplegada.
- Criterios de aceptación cumplidos.
- Pruebas aprobadas.
