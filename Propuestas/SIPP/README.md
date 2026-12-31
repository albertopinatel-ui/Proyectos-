# SIPP — Sistema Integral de Protección Poscuántica

## Propósito
SIPP es una plataforma modular de referencia para integrar criptografía poscuántica estandarizada, proteger datos y comunicaciones, administrar identidades y claves, y supervisar controles de seguridad.

## Alcance
La primera etapa contempla siete áreas:
1. Motor criptográfico.
2. Protección de comunicaciones.
3. Identidad y autenticación.
4. Administración del ciclo de vida de claves.
5. Detección y supervisión.
6. Protección de información.
7. Panel de administración.

## Principios
- Usar algoritmos y protocolos estandarizados y bibliotecas mantenidas.
- Separar interfaces criptográficas de sus implementaciones.
- Aplicar mínimo privilegio y configuraciones seguras por defecto.
- Registrar eventos de auditoría sin almacenar secretos.
- Probar interoperabilidad, rendimiento y recuperación.
- No afirmar seguridad absoluta ni aptitud para producción sin evaluación independiente.

## Estado
Prototipo de investigación en desarrollo. Hay adaptadores criptográficos y gestión de claves en fase inicial, además de un primer módulo de identidad y autorización por roles. Los componentes aún requieren ejecución de pruebas, integración con proveedores de identidad y KMS/HSM, revisión independiente y validación antes de cualquier uso real.

## Documentación
- [Arquitectura](ARCHITECTURE.md)
- [Requisitos de seguridad](SECURITY.md)
- [Hoja de ruta](ROADMAP.md)
- [Módulos](modules/README.md)
- [Identidad y autorización](modules/authentication/README.md)
