# Identidad y autorización

Este módulo define contratos de identidad, autenticación externa y autorización por roles para SIPP.

## Alcance del prototipo
- Representar identidades y sus roles.
- Aplicar permisos explícitos con denegación predeterminada.
- Delegar la validación de credenciales o afirmaciones firmadas a un proveedor externo mediante una interfaz.
- Evitar almacenar contraseñas, claves privadas, tokens o secretos en este módulo.

## Límites
Este código es una base de referencia para desarrollo y pruebas. No implementa emisión de certificados, inicio de sesión, sesiones, MFA, revocación distribuida ni conexión a un proveedor de identidad. Tampoco sustituye un KMS/HSM ni una revisión de seguridad.

## Uso
La aplicación debe obtener una identidad autenticada desde un adaptador confiable y luego consultar `AuthorizationPolicy` para cada acción protegida. Los roles y permisos deben proceder de una fuente de confianza y no de campos enviados libremente por el cliente.

## Pruebas
Las pruebas unitarias verifican el acceso permitido, el rechazo por defecto y el rechazo de identidades inactivas.
