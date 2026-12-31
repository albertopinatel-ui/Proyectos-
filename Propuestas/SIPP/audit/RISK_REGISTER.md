# SIPP — Registro de riesgos

**Estado:** inicial; derivado de la auditoría documental/estática preliminar.  
**Escala:** Crítica, Alta, Media. Las prioridades deberán recalibrarse con el contexto de uso, activos, exposición y amenazas reales.

| ID | Riesgo | Severidad | Estado | Tratamiento prioritario |
|---|---|---:|---|---|
| R-01 | Claves privadas gestionadas sin backend KMS/HSM de producción | Crítica | Abierto | Integrar vault protegido y reducir exportación de secretos |
| R-02 | Ausencia de proveedor real de identidad | Crítica | Abierto | Integrar IdP y validar cadena de confianza |
| R-03 | Exposición de secretos en memoria/proceso | Alta | Abierto | Operaciones dentro del límite protegido y revisión de datos |
| R-04 | Ciclo de vida de claves incompleto | Alta | Abierto | Estados, rotación, expiración, revocación y recuperación |
| R-05 | Entradas y errores criptográficos insuficientemente delimitados | Alta | Abierto | Validación, límites, manejo seguro y fuzzing |
| R-06 | Cumplimiento/validación del módulo criptográfico no demostrado | Alta | Abierto | Identificar requisitos y verificar certificados aplicables |
| R-07 | Dependencias y acciones CI sin cadena de suministro reforzada | Alta | Abierto | Lock/hashes, SBOM, escaneo y SHA inmutables |
| R-08 | Falta de pruebas de interoperabilidad y escenarios adversos | Alta | Abierto | Pruebas de integración, interoperabilidad y fuzzing |
| R-09 | Falta de operación segura, recuperación y respuesta a incidentes | Alta | Abierto | Hardening, backups, alertas y runbooks |
| R-10 | Rama sin protección y commits sin firma verificada | Media | Abierto | Protección, checks y política de firmas |

## Criterios de gestión

1. Los riesgos críticos bloquean cualquier uso en producción.
2. Los riesgos altos deben corregirse o tener aceptación formal documentada por el propietario del riesgo; no basta con marcar una tarea como completada.
3. Toda mitigación debe incluir evidencia reproducible.
4. El cierre de un hallazgo debe revisarlo alguien distinto de quien implementó el cambio cuando sea posible.
5. Un test verde no cierra por sí solo un riesgo de diseño, operación o cumplimiento.

## Evidencia requerida por riesgo

Registrar para cada ID: responsable, fecha objetivo, cambio/PR, artefacto de prueba, resultado, revisor, riesgo residual y aprobación.
