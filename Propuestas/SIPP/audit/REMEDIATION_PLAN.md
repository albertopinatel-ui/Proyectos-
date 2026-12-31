# SIPP — Plan de remediación de seguridad

Este plan ordena el trabajo para abordar los hallazgos AUD-001 a AUD-010. No declara que las correcciones estén implementadas.

## Fase 0 — Contención y gobierno

- [ ] Mantener SIPP fuera de producción y no cargar datos reales sensibles.
- [ ] Definir propietario técnico, propietario de riesgos y revisores independientes.
- [ ] Documentar activos, límites de confianza, usuarios, despliegue previsto y jurisdicción.
- [ ] Establecer protección de rama, revisión requerida y checks obligatorios.

**Salida:** alcance y modelo de amenazas aprobados; cambios trazables.

## Fase 1 — Diseño criptográfico y de claves

- [ ] Especificar protocolos, formatos, KDF, cifrado autenticado, separación de contexto y límites de uso.
- [ ] Seleccionar módulo criptográfico y comprobar validaciones/certificados pertinentes.
- [ ] Diseñar integración KMS/HSM con permisos mínimos y operaciones protegidas.
- [ ] Definir ciclo de vida: generación, activación, rotación, expiración, revocación, respaldo y destrucción.
- [ ] Evitar devolver claves privadas o secretos compartidos a capas de negocio cuando el backend permita operaciones internas.

**Salida:** diseño revisado y backend de laboratorio integrado.

## Fase 2 — Identidad y autorización

- [ ] Elegir proveedor de identidad y protocolo.
- [ ] Validar firma, algoritmo, emisor, audiencia, expiración, nonce, revocación/estado y repetición.
- [ ] Definir sesiones, MFA cuando aplique, recuperación y separación de roles.
- [ ] Probar identidades inactivas, claims inválidos, roles no confiables y revocación.

**Salida:** proveedor integrado y pruebas negativas aprobadas.

## Fase 3 — Código y cadena de suministro

- [ ] Añadir validación estricta de entradas y límites de recursos.
- [ ] Normalizar errores sin filtrar secretos.
- [ ] Configurar SAST, SCA, análisis de secretos y SBOM.
- [ ] Fijar dependencias reproducibles y acciones GitHub por SHA completo.
- [ ] Establecer política de actualización y gestión de vulnerabilidades.

**Salida:** pipeline reproducible con resultados y excepciones aprobadas.

## Fase 4 — Pruebas técnicas

- [ ] Pruebas unitarias, integración e interoperabilidad.
- [ ] Fuzzing de interfaces y entradas malformadas.
- [ ] Pruebas de permisos, revocación, rotación y recuperación de claves.
- [ ] Pruebas de carga y límites de recursos.
- [ ] Verificar que pruebas criptográficas requeridas no se omiten silenciosamente.
- [ ] Revisión criptográfica y de arquitectura independiente.

**Salida:** informe de pruebas con resultados reproducibles y defectos corregidos.

## Fase 5 — Operación

- [ ] Definir arquitectura de despliegue, aislamiento y hardening.
- [ ] Configurar secretos, TLS, segmentación y mínimo privilegio.
- [ ] Proteger logs y métricas; excluir secretos y minimizar datos personales.
- [ ] Implementar backups cifrados, restauración y continuidad.
- [ ] Preparar respuesta a incidentes, rotación de credenciales y comunicación.
- [ ] Probar recuperación ante fallos.

**Salida:** entorno preproductivo endurecido y evidencia de ejercicios.

## Fase 6 — Evaluación de preparación y certificación

- [ ] Definir el marco exigido por contrato, sector y jurisdicción.
- [ ] Contratar evaluación independiente competente/acreditada cuando el marco lo requiera.
- [ ] Resolver hallazgos críticos y altos.
- [ ] Verificar evidencia del entorno exacto que se pretende desplegar.
- [ ] Obtener aprobación formal de riesgos y autorización de lanzamiento.

**Salida:** decisión formal go/no-go. No asumir certificación hasta que el organismo competente la emita.

## Regla de aceptación

No pasar a producción con hallazgos críticos abiertos, controles obligatorios ausentes o evidencia insuficiente. Cualquier riesgo residual debe tener propietario y aceptación formal documentada.
