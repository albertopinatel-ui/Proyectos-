# Módulos

Áreas previstas:
- communications: integración con protocolos seguros.
- authentication: modelos de identidad, verificación delegada y autorización por roles.
- monitoring: eventos, métricas y alertas.
- data_protection: cifrado autenticado, integridad y recuperación.

## Estado de authentication
Existe un prototipo de modelos de identidad, contrato para verificador externo y política RBAC con denegación predeterminada. Consulta [su documentación](authentication/README.md).

Cada módulo deberá documentar API, límites de confianza, permisos, errores y pruebas. Los módulos de autenticación y autorización no deben almacenar secretos ni confiar en roles enviados directamente por clientes.
