# SIPP — Auditoría técnica de seguridad (preliminar)

**Estado:** evaluación documental y revisión estática limitada  
**Alcance:** rama `feature/sipp-architecture`, revisión del estado disponible al 30 de diciembre de 2026  
**Resultado:** NO APTO PARA PRODUCCIÓN  
**Certificación:** ninguna certificación formal ha sido otorgada ni solicitada a un organismo acreditado.

## 1. Resumen ejecutivo

SIPP es un prototipo de investigación con adaptador criptográfico, contratos iniciales de gestión de claves y autorización por roles. La arquitectura documenta controles deseables, pero varios componentes críticos aún no están implementados. No debe procesar datos reales sensibles ni prestar servicios de producción.

La suite de pruebas existente comprueba algunos flujos funcionales. No acredita resistencia criptográfica, cumplimiento FIPS, interoperabilidad, seguridad de despliegue ni ausencia de vulnerabilidades.

## 2. Método y limitaciones

Se revisaron los archivos de arquitectura, requisitos de seguridad, hoja de ruta, estrategia de pruebas, configuración de dependencias, adaptador criptográfico, gestor de claves, modelos/política/contrato de autenticación, pruebas y workflow de GitHub Actions.

Esta revisión es estática y documental. No se ejecutaron pruebas de penetración, fuzzing, análisis dinámico, análisis SAST/SCA, revisión de infraestructura, pruebas de carga, inspección de secretos completa ni validación independiente. No se tuvo acceso a un entorno desplegado ni a una configuración real de KMS/HSM o proveedor de identidad.

La ejecución de CI más reciente observada durante la revisión estaba en curso; no se declara como aprobada.

## 3. Hallazgos

### AUD-001 — Gestión de claves no respaldada por KMS/HSM
**Severidad:** Crítica  
**Estado:** Abierto  
**Evidencia:** `core/key_manager/manager.py` define el protocolo `KeyVault`, pero no incorpora backend de producción. Los métodos `decapsulate` y `sign` recuperan bytes privados en el proceso de aplicación.  
**Riesgo:** exposición de claves ante compromiso del proceso, memoria, registros accidentales o backend inseguro; no se demuestra control de acceso, aislamiento ni destrucción.  
**Acción:** diseñar e integrar un KMS/HSM compatible con los requisitos de despliegue; preferir operaciones criptográficas dentro del límite protegido; implementar políticas IAM, auditoría, rotación, revocación, respaldo y pruebas de recuperación.  
**Criterio de cierre:** backend real configurado en entorno controlado, pruebas de permisos y ciclo de vida, evidencia de auditoría y revisión independiente.

### AUD-002 — Autenticación real no implementada
**Severidad:** Crítica  
**Estado:** Abierto  
**Evidencia:** `modules/authentication/service.py` contiene solo un protocolo; no existe verificador conectado.  
**Riesgo:** no se puede establecer una cadena de confianza de identidades para proteger operaciones.  
**Acción:** seleccionar un proveedor de identidad; validar firma, algoritmo permitido, emisor, audiencia, expiración, estado/revocación, nonce y protección contra repetición según el protocolo elegido. No aceptar roles proporcionados por el cliente.  
**Criterio de cierre:** integración probada, pruebas negativas y revisión del flujo de confianza y sesiones.

### AUD-003 — Material privado expuesto en objetos de aplicación
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** `PostQuantumProvider` devuelve `KeyPair.private_key` y `Encapsulation.shared_secret` como bytes; el gestor de claves recibe y pasa claves privadas al backend.  
**Riesgo:** secretos pueden persistir en memoria y ser copiados o expuestos por errores, volcados, depuración o instrumentación.  
**Acción:** rediseñar la interfaz para minimizar exportación de secretos y mantener operaciones dentro del KMS/HSM cuando sea viable; documentar límites de memoria y prohibir secretos en logs/telemetría.  
**Criterio de cierre:** revisión de diseño y pruebas que acrediten que los secretos no se serializan, registran ni devuelven por APIs de negocio.

### AUD-004 — Ciclo de vida de claves incompleto
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** el gestor crea, obtiene y elimina claves, pero no implementa estados, rotación, expiración, revocación, límites de uso, recuperación ni separación de propósito validada en cada operación.  
**Riesgo:** uso indebido o prolongado de claves y recuperación no controlada.  
**Acción:** especificar máquina de estados, metadatos, separación de funciones, límites criptográficos, rotación y revocación. Verificar propósito y algoritmo en cada operación.  
**Criterio de cierre:** pruebas de transición y rechazo de estados inválidos, más evidencia del backend protegido.

### AUD-005 — Validación de entradas y errores criptográficos incompleta
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** las funciones criptográficas delegan en liboqs sin capa explícita de validación de tipos, tamaños, límites de mensajes, errores normalizados o límites de recursos.  
**Riesgo:** excepciones inesperadas, agotamiento de recursos, comportamiento inconsistente y superficie de denegación de servicio.  
**Acción:** definir contratos de entrada y límites por algoritmo; validar tipos y tamaños; manejar errores sin revelar secretos; añadir pruebas negativas, fuzzing y límites de recursos.  
**Criterio de cierre:** suite negativa/fuzzing documentada y revisión de errores y límites.

### AUD-006 — Validación de cumplimiento criptográfico no demostrada
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** se seleccionan ML-KEM-768 y ML-DSA-65 a través de liboqs-python. El repositorio no aporta evidencia de que el módulo criptográfico concreto esté validado bajo FIPS 140 ni de que la configuración de despliegue esté cubierta.  
**Riesgo:** confundir algoritmo estandarizado con módulo criptográfico validado o afirmar conformidad sin evidencia.  
**Acción:** identificar jurisdicción y requisitos; seleccionar implementación/módulo y versión con validación aplicable; verificar certificados, modo operativo, plataforma y configuración.  
**Criterio de cierre:** evidencia verificable del certificado y de que el despliegue usa exactamente la configuración validada. El uso de FIPS 203/204 por sí solo no implica validación FIPS 140.

### AUD-007 — Cadena de suministro insuficientemente endurecida
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** `pyproject.toml` fija liboqs-python, pero pytest usa un rango; el workflow usa referencias de acción `@v4` y `@v5`, sin SHA inmutable, SBOM ni evidencia de análisis de dependencias.  
**Riesgo:** actualización o compromiso de dependencias/acciones, reproducibilidad limitada y exposición a vulnerabilidades transitivas.  
**Acción:** fijar dependencias de forma reproducible con hashes cuando proceda; generar SBOM; activar Dependabot y análisis de dependencias; fijar acciones por SHA completo y revisar actualizaciones.  
**Criterio de cierre:** artefactos SBOM, escaneos limpios o excepciones aprobadas y workflow endurecido.

### AUD-008 — Gobierno de rama y cambios no reforzado
**Severidad:** Media  
**Estado:** Abierto  
**Evidencia:** la rama revisada aparece sin protección y el último commit consultado no está firmado.  
**Riesgo:** cambios críticos podrían integrarse sin revisión obligatoria ni controles de integridad de commit.  
**Acción:** configurar protección de rama, revisión requerida, checks obligatorios y política de firmas según el modelo de mantenimiento.  
**Criterio de cierre:** configuración de protección verificada y reglas de revisión activas.

### AUD-009 — Operación y respuesta a incidentes no implementadas
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** la documentación describe objetivos, pero no hay evidencia de despliegue endurecido, observabilidad operativa, gestión de incidentes, backups o restauración probada.  
**Riesgo:** detección tardía, recuperación fallida y falta de trazabilidad.  
**Acción:** crear modelo de despliegue, gestión de secretos, hardening, logs protegidos, alertas, backup/restore, continuidad y runbooks.  
**Criterio de cierre:** pruebas operativas documentadas y aceptación de riesgo.

### AUD-010 — Cobertura de pruebas limitada y potencialmente omitida
**Severidad:** Alta  
**Estado:** Abierto  
**Evidencia:** las pruebas de liboqs usan `importorskip` y `skip` si los algoritmos no están disponibles. Los tests actuales cubren rutas funcionales básicas.  
**Riesgo:** un pipeline verde podría omitir pruebas criptográficas sin que se perciba como fallo; no se prueban integración, interoperabilidad ni escenarios adversos suficientes.  
**Acción:** separar jobs obligatorios y opcionales, fallar en el job criptográfico de referencia si falta un algoritmo requerido, reportar explícitamente skips y añadir pruebas de interoperabilidad, fuzzing, integración y regresión.  
**Criterio de cierre:** pipeline de referencia reproducible con evidencia de que las pruebas obligatorias se ejecutaron y no fueron omitidas.

## 4. Controles observados

- Política de autorización con denegación predeterminada.
- Validación de nombres vacíos en roles/permisos.
- Pruebas funcionales básicas para KEM, firmas y gestor de claves.
- CI con permisos `contents: read`.
- Documentación que reconoce expresamente que el proyecto es un prototipo.

Estos controles son positivos, pero no compensan los hallazgos críticos.

## 5. Dictamen

**NO APTO PARA PRODUCCIÓN.** No existe base para certificar SIPP en su estado actual. La evaluación debe repetirse después de implementar las correcciones, ejecutar pruebas independientes y obtener evidencias de conformidad del entorno real.

## 6. Aprobación y seguimiento

Este documento es un informe técnico preliminar, no un certificado, dictamen legal ni auditoría acreditada. Cada hallazgo requiere responsable, fecha objetivo, evidencia de corrección y verificación independiente antes de cerrarse.
