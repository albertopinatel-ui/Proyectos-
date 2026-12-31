# SIPP — Puertas de preparación para producción

**Dictamen actual:** NO APTO PARA PRODUCCIÓN  
**Certificación:** no otorgada.

Marcar una casilla exige evidencia verificable, no solo documentación de intención.

## Gobierno y arquitectura
- [ ] Modelo de amenazas y activos aprobados.
- [ ] Límites de confianza y flujos de datos documentados.
- [ ] Revisión de arquitectura independiente completada.
- [ ] Riesgos críticos y altos cerrados o formalmente tratados según política aprobada.

## Criptografía
- [ ] Protocolos y formatos interoperables especificados.
- [ ] Algoritmos y parámetros aprobados para el contexto de uso.
- [ ] Implementación y módulo criptográfico identificados por versión.
- [ ] Validación/certificación aplicable comprobada para módulo, plataforma y modo de operación.
- [ ] Gestión de errores, límites, rotación y separación de contexto verificados.
- [ ] No hay primitivas criptográficas propias.

## Claves y secretos
- [ ] KMS/HSM o servicio equivalente integrado.
- [ ] Acceso mínimo privilegio, segregación de funciones y auditoría.
- [ ] Generación, almacenamiento, uso, rotación, revocación y destrucción probados.
- [ ] No se registran ni exponen secretos en APIs, logs, volcados o telemetría.
- [ ] Backups y recuperación de claves probados.

## Identidad y autorización
- [ ] Proveedor de identidad real integrado.
- [ ] Validación completa de tokens/assertions y estado.
- [ ] MFA y controles de sesión definidos según riesgo.
- [ ] Roles y permisos provienen de fuente confiable.
- [ ] Pruebas negativas y de revocación aprobadas.

## Código y cadena de suministro
- [ ] Dependencias fijadas y reproducibles.
- [ ] SBOM generado y archivado.
- [ ] SAST, SCA y análisis de secretos ejecutados.
- [ ] Acciones CI fijadas a SHA inmutable y revisadas.
- [ ] Vulnerabilidades conocidas evaluadas y tratadas.
- [ ] Artefactos de build trazables.

## Pruebas
- [ ] Pruebas unitarias e integración aprobadas.
- [ ] Pruebas criptográficas obligatorias ejecutadas sin omisiones.
- [ ] Interoperabilidad demostrada con implementaciones objetivo.
- [ ] Fuzzing y pruebas de entradas adversas completados.
- [ ] Pruebas de rendimiento, disponibilidad y recuperación aprobadas.
- [ ] Evaluación independiente de seguridad completada.

## Operación
- [ ] Entorno endurecido y segregado.
- [ ] Gestión segura de configuración y secretos.
- [ ] Observabilidad, alertas y registros protegidos.
- [ ] Plan de incidentes y responsables definidos.
- [ ] Backups/restauración y continuidad probados.
- [ ] Procedimientos de actualización y rollback probados.

## Decisión de lanzamiento

- [ ] Go: todos los controles obligatorios tienen evidencia y aprobación.
- [x] No-go: estado actual; no autorizar producción.

**Aprobadores:** propietario del sistema, responsable de seguridad, propietario de riesgos y evaluador independiente cuando corresponda.
