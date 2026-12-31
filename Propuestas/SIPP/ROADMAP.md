# Hoja de ruta

## Fase 1 — Diseño
- [x] Definir alcance integral y módulos.
- [x] Crear arquitectura inicial y principios de seguridad.
- [ ] Aprobar decisiones tecnológicas y modelo de amenazas.

## Fase 2 — Fundamentos
- [x] Definir interfaces criptográficas y contratos iniciales de API.
- [x] Seleccionar la biblioteca criptográfica inicial y documentar su versión.
- [ ] Completar el modelo de identidad, autorización y auditoría.

## Fase 3 — Servicios
- [x] Prototipo inicial del motor criptográfico con algoritmos estandarizados.
- [ ] Integración con KMS/HSM.
- [ ] Servicios de identidad, comunicaciones y protección de datos.

## Fase 4 — Operación
- [ ] Panel administrativo y observabilidad.
- [ ] Empaquetado y despliegue de desarrollo.
- [ ] Copias de seguridad y recuperación.

## Fase 5 — Validación
- [ ] Completar pruebas unitarias, integración e interoperabilidad.
- [ ] Análisis de dependencias y seguridad.
- [ ] Revisión independiente y resolución de hallazgos.

## Evidencia inicial
- GitHub Actions ejecutó correctamente la suite inicial: 11 pruebas aprobadas.
- La ejecución detectó una advertencia de colección de pytest en la clase auxiliar del vault de pruebas; se corrigió el nombre y se ampliaron los casos de autorización y ciclo de vida de claves.
- La nueva ejecución debe confirmar el resultado de estas modificaciones.

Las casillas indican trabajo pendiente; no representan capacidades ya implementadas ni aprobación para producción.
