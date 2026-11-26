# Política de Seguridad y Privacidad Clínica — TRIO MEDICAL SOFT

**TakumiSoft** y el equipo **Grupo G2** tratan la seguridad de la ejecución local, la integridad de las reglas clínicas y la privacidad de los datos como requisitos esenciales del proyecto.

## Alcance de Uso Clínico

* **TRIO MEDICAL SOFT** es un **simulador interactivo académico y de explicabilidad (XAI)** para demostrar la reducción de falsos negativos en triaje mediante CART sensible al costo y priorización en el nodo raíz.
* **No** constituye un dispositivo médico certificado ni reemplaza la valoración presencial, los monitores fisiológicos certificados o los protocolos institucionales de urgencias.

## Invariantes de Seguridad y Privacidad

1. **Ejecución 100% Local (Zero-Telemetry / Zero-Server):**
   * `trio_medical_soft.html` se ejecuta íntegramente en el navegador del usuario.
   * No envía signos vitales, registros importados ni métricas de simulación a servidores externos ni carga scripts remotos de terceros.

2. **Prohibición de Datos Reales de Pacientes (PHI / PII):**
   * El dataset base de $180$ registros es completamente sintético y determinista (`Mulberry32`).
   * **Nunca** subas al repositorio archivos JSON, CSV o capturas que contengan nombres, documentos de identidad, historias clínicas o datos reales de pacientes.

3. **Validación de Esquema e Higiene del DOM:**
   * Toda importación JSON debe validar estructura, tipos numéricos fisiológicos (`spo2`, `fc`, `temp`, `dolor`), tamaño mínimo ($\ge 4$ registros) y pertenencia exacta de `label` a las 4 clases Manchester.
   * Ningún dato proveniente de archivos JSON importados o entradas de usuario debe inyectarse sin escape como HTML ejecutable (`innerHTML` sin sanitizar), evitando vulnerabilidades XSS locales.

## Reporte de Vulnerabilidades

Si detectas una vulnerabilidad (por ejemplo, inyección XSS al importar JSON/CSV o fallo en la lógica de clasificación):

1. **No** publiques detalles reproducibles de explotación en un *issue* público.
2. Envía un reporte privado a `security@takumisoft.dev` o mediante **GitHub Security Advisories** en este repositorio.
3. Incluye pasos mínimos de reproducción y el impacto observado.
