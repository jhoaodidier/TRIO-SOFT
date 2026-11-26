# Guía de Contribución — TRIO MEDICAL SOFT

Gracias por contribuir al desarrollo de **TRIO MEDICAL SOFT** (**TakumiSoft · Grupo G2**). Este proyecto sigue **Specification-Driven Development (SDD)**: toda modificación de código, lógica clínica o interfaz debe ser trazable a [docs/TRIO_MEDICAL_SOFT.md](./docs/TRIO_MEDICAL_SOFT.md).

## Principios e Invariantes Obligatorios

1. **Invariantes del Protocolo Clínico (Manchester — 4 Niveles):**
   * Preservar exactamente las cuatro clases de salida (`UCI inmediata`, `Observación`, `Consulta general`, `Alta domiciliaria`) con sus pesos de severidad clínica:
     * `UCI inmediata`: **$14.0\times$** (`#EF4444`)
     * `Observación`: **$4.5\times$** (`#F97316`)
     * `Consulta general`: **$1.5\times$** (`#F59E0B`)
     * `Alta domiciliaria`: **$1.0\times$** (`#10B981`)
   * Mantener el multiplicador de seguridad **$1.38\times$** en profundidad $d = 0$ (nodo raíz) para las variables con bandera de riesgo vital inmediato (`spo2` y `dolor`) cuando **`Priorización Alto Riesgo (Raíz)`** esté activo.

2. **Determinismo y Dataset Base:**
   * `DatasetModule` debe conservar la generación determinista basada en PRNG **Mulberry32** con **$180$ registros base** ($60$ Alta domiciliaria, $50$ Consulta general, $40$ Observación, $30$ UCI inmediata).
   * Toda importación JSON debe validar al menos $4$ registros y etiquetas exactas dentro del catálogo permitido.

3. **Arquitectura Autocontenida y Desacoplada:**
   * El MVP `trio_medical_soft.html` debe operar **100% en el navegador sin dependencias externas de servidor ni librerías pesadas** (`zero-dependencies`).
   * Mantener la separación clara de los seis módulos JS:
     `CLINICAL_CONFIG`, `DatasetModule`, `CartEngine`, `TreeLayoutEngine`, `SvgTreeRenderer` y `AppController`.
   * Cero superposiciones en el árbol SVG (`TreeLayoutEngine` debe calcular anchos de subárbol de abajo hacia arriba).

4. **Privacidad y Seguridad:**
   * Prohibido incluir datos reales de pacientes (PHI/PII) en el código, datasets o capturas.
   * Sanitizar o usar inserción segura en el DOM (`textContent` / escape estricto) al renderizar valores importados desde JSON o CSV.

5. **Convención de Commits:**
   * Usar **Conventional Commits**:
     * `feat(cart): ...` — nueva funcionalidad en el motor o interfaz
     * `fix(svg): ...` — corrección de renderizado, layout o cálculos
     * `docs(repo): ...` — documentación y especificaciones
     * `test(dataset): ...` — validaciones y pruebas
     * `ci: ...` — automatización y flujos de GitHub Actions
