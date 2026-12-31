# Estrategia de pruebas de SIPP

## Objetivo
Verificar el comportamiento de los contratos y adaptadores implementados sin confundir pruebas automatizadas con una certificación de seguridad.

## Cobertura actual
- **Motor criptográfico:** intercambio de secreto ML-KEM-768, firma ML-DSA-65 y rechazo de una firma cuando cambia el mensaje.
- **Gestión de claves:** creación de claves, uso para encapsulación/descapsulación y firma, eliminación y rechazo del uso posterior a la eliminación.
- **Autorización:** permisos explícitos, denegación predeterminada, identidades ausentes o inactivas, y rechazo de nombres de rol o permiso vacíos.
- **Integración continua:** GitHub Actions instala las dependencias en Python 3.12 y ejecuta pytest.

## Ejecución local
Desde `Propuestas/SIPP`:

    python -m pip install -e ".[test]"
    python -m pytest -v

La biblioteca `liboqs-python` necesita sus componentes nativos y algoritmos habilitados. Las pruebas criptográficas de integración se omiten si el módulo o los algoritmos no están disponibles; una ejecución con omisiones no debe presentarse como cobertura criptográfica completa.

## Límites
- El vault en memoria existe exclusivamente para pruebas.
- No hay integración real con KMS/HSM ni proveedor de identidad.
- Estas pruebas no sustituyen análisis estático, pruebas de interoperabilidad, revisión independiente, evaluación de amenazas ni validación de despliegue.
- No usar este prototipo para proteger datos reales ni declarar aptitud para producción basándose solo en pytest.
