# SIPP — Plan de remediación de seguridad

## AUD-001 — Crítico: integración KMS/HSM de producción

### Estado: parcialmente abordado — contrato independiente del proveedor integrado

- Añadido `core/key_manager/backend.py` con contrato `KeyBackend` orientado a operaciones.
- Refactorizado `KeyManager`: delega generación, firma, desencapsulación y borrado mediante identificadores opacos, sin recibir ni devolver claves privadas.
- Añadido `LibOQSExportableBackend` como adaptador de compatibilidad exclusivo para desarrollo. El material privado aún atraviesa el proceso de SIPP; está prohibido para secretos de producción.
- Añadidas pruebas del contrato con backend simulado. No prueban seguridad KMS/HSM ni interoperabilidad con proveedores.

### Evidencia pendiente para cerrar el hallazgo

AUD-001 permanece ABIERTO hasta integrar un adaptador KMS/HSM real con claves no exportables, soporte demostrado para los algoritmos requeridos, identidad de servicio de mínimo privilegio, auditoría, controles de ciclo de vida, pruebas de integración y revisión independiente.

No se configuraron credenciales, recursos cloud, SDK ni endpoints de producción. SIPP continúa NO APROBADO PARA PRODUCCIÓN.
