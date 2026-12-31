# Arquitectura de SIPP

## 1. Vista lógica
SIPP se organiza en capas desacopladas:

- **Interfaces y administración:** API y panel administrativo; autenticación fuerte y autorización por roles.
- **Servicios de dominio:** comunicaciones, identidad, protección de datos, auditoría y políticas.
- **Servicios criptográficos:** interfaz común para KEM, firmas, cifrado simétrico y funciones hash.
- **Gestión de claves:** contrato de operaciones desacoplado del proveedor KMS/HSM; los servicios reciben identificadores opacos y metadatos públicos.
- **Persistencia y observabilidad:** metadatos no secretos, eventos de auditoría, métricas y alertas.

## 2. Componentes
### Motor criptográfico
Proporciona interfaces versionadas para encapsulación/desencapsulación de claves y firma/verificación. La evaluación contempla ML-KEM (FIPS 203), ML-DSA (FIPS 204) y SLH-DSA (FIPS 205), mediante bibliotecas mantenidas y verificadas. SIPP no implementará primitivas criptográficas propias.

### Comunicaciones
Integra protocolos seguros existentes y sus mecanismos de negociación. La compatibilidad híbrida clásica/poscuántica dependerá de soporte interoperable del protocolo y de las bibliotecas seleccionadas; no se improvisarán formatos propios.

### Identidad y autenticación
Gestiona identidades, políticas de autenticación, certificados y verificación de firmas. La emisión y validación de certificados deberá seguir perfiles y estándares aplicables.

### Gestión de claves
El módulo depende del contrato `KeyBackend`, que expone creación de claves, firma, desencapsulación y borrado mediante identificadores opacos. Un adaptador de producción debe ejecutar operaciones con claves no exportables dentro de un KMS/HSM. El adaptador liboqs exportable se limita a investigación y pruebas; no constituye una frontera KMS/HSM.

### Detección y supervisión
Centraliza eventos de seguridad, métricas y alertas. Los registros deben minimizar datos personales y excluir material secreto.

### Protección de información
Aplica cifrado autenticado con algoritmos simétricos aprobados, gestión de integridad, copias de seguridad y recuperación. El cifrado de datos y el establecimiento de claves son responsabilidades distintas.

### Panel de administración
Expone estado, políticas, auditoría y reportes. Las acciones administrativas requieren autorización explícita, trazabilidad y protección contra CSRF cuando corresponda.

## 3. Flujo conceptual de establecimiento de claves
1. Los extremos autentican el contexto y negocian un protocolo compatible.
2. Se ejecuta el mecanismo KEM aprobado mediante un backend compatible.
3. El secreto compartido se procesa mediante una KDF adecuada y separación de contexto.
4. Se derivan claves de sesión para cifrado autenticado.
5. Se aplican límites de uso, expiración y renovación.
6. Se registran metadatos de auditoría, nunca claves ni secretos.

Este flujo es conceptual; el protocolo concreto debe especificarse y probarse antes de implementarse.

## 4. Límites de confianza
- Los secretos de producción deben permanecer no exportables dentro de KMS/HSM cuando el diseño lo requiera.
- Los servicios se autentican mutuamente y usan permisos mínimos.
- Las entradas externas se validan en los límites de API.
- Las actualizaciones de dependencias y configuraciones se revisan.
- Los entornos de desarrollo, prueba y producción se mantienen separados.

## 5. Despliegue de referencia
Contenedores separados por servicio, configuración externa, identidad de carga de trabajo y observabilidad centralizada. No se define aún una topología de producción.

## 6. Decisiones pendientes
- Proveedor KMS/HSM con soporte comprobado para los mecanismos requeridos.
- Modelo de identidad de servicio y políticas de autorización.
- Protocolos de transporte e interoperabilidad.
- Requisitos de cumplimiento y evidencia de validación criptográfica.
- Objetivos de disponibilidad, recuperación y rendimiento.
