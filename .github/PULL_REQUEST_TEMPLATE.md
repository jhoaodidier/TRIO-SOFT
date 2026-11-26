## Resumen

Describe el cambio realizado y qué sección de [docs/TRIO_MEDICAL_SOFT.md](../docs/TRIO_MEDICAL_SOFT.md) implementa o actualiza.

## Checklist SDD y Clínica

- [ ] Trazable a la especificación canónica en [docs/TRIO_MEDICAL_SOFT.md](../docs/TRIO_MEDICAL_SOFT.md).
- [ ] Preserva las 4 clases Manchester (`UCI inmediata`, `Observación`, `Consulta general`, `Alta domiciliaria`) y sus pesos ($14.0\times$, $4.5\times$, $1.5\times$, $1.0\times$).
- [ ] Mantiene la priorización en profundidad $d=0$ ($1.38\times$ para `spo2` y `dolor`) cuando el interruptor está en `ON`.
- [ ] Conserva los 6 módulos JS desacoplados (`CLINICAL_CONFIG`, `DatasetModule`, `CartEngine`, `TreeLayoutEngine`, `SvgTreeRenderer`, `AppController`) sin dependencias externas pesadas ni scripts remotos.
- [ ] Sin datos reales de pacientes (PHI/PII) ni vulnerabilidades XSS al importar/exportar JSON o CSV.
- [ ] Se validó localmente la visualización y pasaron las comprobaciones de CI.
