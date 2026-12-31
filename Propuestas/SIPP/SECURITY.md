# Requisitos y principios de seguridad

## Objetivos
- Confidencialidad, integridad, autenticidad y disponibilidad.
- Preparación gradual para amenazas de computación cuántica.
- Agilidad criptográfica y migración controlada.
- Trazabilidad y mínimo privilegio.

## Requisitos obligatorios
- Usar implementaciones criptográficas mantenidas; no crear algoritmos propios.
- Evaluar FIPS 203, FIPS 204 y FIPS 205 y sus implementaciones aplicables.
- No almacenar claves privadas, semillas ni secretos en Git, logs o bases de datos ordinarias.
- Usar KMS/HSM cuando el nivel de riesgo lo requiera.
- Validar entradas, autenticar servicios y aplicar autorización por roles.
- Fijar y revisar versiones de dependencias; generar inventario de componentes (SBOM).
- Proteger copias de seguridad y probar restauración.
- Realizar análisis estático, pruebas automatizadas y revisión independiente.

## Amenazas a evaluar
Robo de credenciales, exposición de claves, errores de configuración, ataques a dependencias, intermediarios, degradación de negociación, repetición de mensajes, denegación de servicio y captura de datos cifrados para descifrarlos en el futuro.

## Gestión de incidentes
Definir procedimientos de detección, contención, rotación/revocación, recuperación y comunicación. Las respuestas deben quedar auditadas.

## Criterio de salida
No habilitar producción hasta contar con revisión de diseño, pruebas de interoperabilidad, evaluación de implementación, gestión de vulnerabilidades y aprobación formal de riesgos.
