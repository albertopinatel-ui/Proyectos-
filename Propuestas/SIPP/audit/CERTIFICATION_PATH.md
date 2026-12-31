# SIPP — Ruta de evaluación y certificación

## 1. Primero definir qué significa “certificación”

No existe una certificación universal que convierta automáticamente una aplicación en “segura”. Los requisitos dependen del país, sector, datos tratados, clientes, contratos y arquitectura de despliegue.

Antes de elegir un esquema, determinar:
- jurisdicción y regulador aplicable;
- clasificación de datos y obligaciones contractuales;
- si se requiere un sistema de gestión, certificación de producto, validación de módulo criptográfico o evaluación de servicios cloud;
- entorno y versión exacta del producto que se evaluará.

## 2. Marcos que pueden resultar pertinentes

La selección debe confirmarse con el cliente/regulador y un organismo competente:

- **FIPS 203, FIPS 204 y FIPS 205:** estándares NIST para ML-KEM, ML-DSA y SLH-DSA, respectivamente. La conformidad del algoritmo no equivale a validación FIPS 140 del módulo criptográfico.
- **FIPS 140-3 / CMVP:** puede ser pertinente cuando se exige un módulo criptográfico validado. Debe comprobarse el certificado vigente, versión, entorno operacional y configuración exactos.
- **ISO/IEC 27001:** certificación de un sistema de gestión de seguridad de la información de una organización; no certifica por sí sola que el código SIPP sea seguro.
- **Common Criteria (ISO/IEC 15408):** puede ser pertinente para evaluación de un producto bajo un perfil de protección y nivel de aseguramiento definidos.
- **SOC 2:** informe de atestación sobre controles de una organización/servicio; no es certificación de producto ni sustituye evaluación criptográfica.

No se afirma que SIPP cumpla ninguno de estos marcos.

## 3. Secuencia recomendada

1. Definir uso previsto, activos, amenazas, jurisdicción y requisitos contractuales.
2. Elegir el esquema y alcance con un evaluador acreditado o competente.
3. Cerrar hallazgos de seguridad y construir evidencias técnicas.
4. Congelar una versión candidata y documentar componentes, dependencias, configuración y entorno.
5. Ejecutar evaluación independiente en el alcance exacto.
6. Corregir no conformidades y repetir pruebas.
7. Obtener el certificado/informe oficial del organismo que corresponda.
8. Mantener vigilancia, gestión de cambios, vulnerabilidades y recertificación cuando aplique.

## 4. Evidencia que debe prepararse

- arquitectura y modelo de amenazas;
- inventario de activos y flujos;
- SBOM y procedencia de dependencias;
- diseño y evidencia de gestión de claves;
- certificados y declaraciones del módulo criptográfico;
- pruebas funcionales, de interoperabilidad y seguridad;
- informes de análisis estático/dinámico y penetración;
- configuración del entorno evaluado;
- políticas operativas, incidentes, continuidad y recuperación;
- registro de riesgos, excepciones y aprobaciones.

## 5. Límite de este documento

Esta ruta es orientación inicial, no asesoramiento legal ni una declaración de elegibilidad. El esquema definitivo debe seleccionarse con el organismo de certificación/evaluación y el responsable de cumplimiento correspondiente.
