<div align="center">

<img src="./docs/assets/banner.svg" alt="TRIO MEDICAL SOFT — Simulador de Triaje Médico de Urgencias (IA)" width="100%" />

<p>
  <strong>Estación Web Interactiva de Triaje Médico de Urgencias con Árboles de Decisión CART Sensibles al Costo y Explicabilidad Clínica (XAI)</strong><br/>
  Desarrollado por <strong>TakumiSoft (TAKUMISOFT)</strong> · <strong>Grupo G2 — Triaje Médico de Urgencias</strong>
</p>

<p>
  <img src="https://img.shields.io/badge/Arquitectura-SDD%20%C2%B7%206%20M%C3%B3dulos-0B4F6C" alt="Arquitectura SDD 6 Módulos" />
  <img src="https://img.shields.io/badge/Motor-CART%20Cost--Sensitive-EF4444" alt="Motor CART Cost-Sensitive" />
  <img src="https://img.shields.io/badge/XAI-Explicabilidad%20Cl%C3%ADnica-0EA5E9" alt="Explicabilidad Clínica XAI" />
  <img src="https://img.shields.io/badge/Protocolo-Manchester%20(4%20Niveles)-F97316" alt="Protocolo Manchester 4 Niveles" />
  <img src="https://img.shields.io/badge/Runtime-HTML5%20%2B%20SVG%20Zero--Deps-10B981" alt="HTML5 + SVG Zero-Deps" />
  <img src="https://img.shields.io/badge/Licencia-MIT-64748B" alt="Licencia MIT" />
</p>

<p>
  <a href="./docs/TRIO_MEDICAL_SOFT.md">Especificación Canónica</a> ·
  <a href="#2-fundamento-matemático-priorización-en-el-nodo-raíz">Fundamento Matemático</a> ·
  <a href="#3-funcionalidades-del-mvp-trio_medical_softhtml">Funcionalidades MVP</a> ·
  <a href="#4-arquitectura-técnica">Arquitectura</a> ·
  <a href="#5-dataset-clínico-base-y-esquema-json">Dataset y JSON</a> ·
  <a href="#6-guía-de-uso-y-demostración-rápida">Guía de Uso</a> ·
  <a href="./SECURITY.md">Seguridad</a> ·
  <a href="./CONTRIBUTING.md">Contribuir</a>
</p>

</div>

---

# TRIO MEDICAL SOFT — Simulador de Triaje Médico de Urgencias (IA)

> **Proyecto:** Grupo G2 — Triaje Médico de Urgencias  
> **Enfoque:** Simulación interactiva de árboles de decisión (CART) con **priorización de variables de alto riesgo en el nodo raíz** y explicabilidad clínica (XAI).

**TRIO MEDICAL SOFT** es una estación web interactiva autocontenida que permite entrenar, inspeccionar y simular en tiempo real el flujo de decisión de un sistema de triaje de urgencias. Está diseñada con una estética de telemetría clínica de alto contraste y opera 100% en el navegador sin dependencias externas de servidor ni librerías pesadas.

> [!IMPORTANT]
> **Apoyo a la Decisión Clínica y Mitigación de Falsos Negativos:**  
> TRIO MEDICAL SOFT es una plataforma académica y de explicabilidad (XAI) orientada a demostrar la reducción de falsos negativos críticos en urgencias mediante priorización en el nodo raíz. **No** sustituye el criterio del personal médico, enfermería de triaje ni los protocolos hospitalarios vigentes.

---

## 1. Planteamiento Clínico y Dominio de Datos (G2)

En un servicio de urgencias, el costo de un error de clasificación es asimétrico: clasificar a un paciente crítico como leve (falso negativo en `UCI inmediata`) compromete su vida. El sistema evalúa cuatro signos vitales para asignar una de cuatro categorías de prioridad inspiradas en el protocolo de triaje Manchester.

### Variables de Entrada (Features)

| Variable | Clave | Tipo | Rango Fisiológico | Relevancia Clínica |
| :--- | :---: | :---: | :---: | :--- |
| **Saturación $\text{O}_2$** | `spo2` | Numérica (%) | $70\% - 100\%$ | **Alto riesgo vital inmediato.** Valores $\le 90\%$ indican hipoxemia severa. |
| **Frecuencia cardíaca** | `fc` | Numérica (lpm) | $35 - 190\text{ lpm}$ | **Riesgo bidireccional:** bradicardia extrema ($< 45$) o taquicardia severa ($> 130$). |
| **Temperatura** | `temp` | Numérica ($^\circ\text{C}$) | $34.0 - 41.5\,^\circ\text{C}$ | **Riesgo bidireccional:** hipotermia por shock/sepsis ($< 35.0$) o hiperpirexia ($\ge 39.5$). |
| **Dolor torácico** | `dolor` | Binaria (`0` / `1`) | `No` / `Sí` | **Alto riesgo cardiovascular.** Bandera roja de síndrome coronario agudo o embolia. |

### Clases de Salida (Target)

| Nivel | Clase de Triaje | Color | Peso de Severidad ($w_i$) | Acción Operativa |
| :---: | :--- | :---: | :---: | :--- |
| **Nivel 1** | `UCI inmediata` | Rojo (`#EF4444`) | $14.0\times$ | Activar Código Rojo, traslado inmediato a box de reanimación/UCI. |
| **Nivel 2** | `Observación` | Naranja (`#F97316`) | $4.5\times$ | Ingreso a sala de observación, monitoreo continuo y ECG. |
| **Nivel 3** | `Consulta general` | Ámbar (`#F59E0B`) | $1.5\times$ | Evaluación médica estándar en consultorio de urgencias ($< 60\text{ min}$). |
| **Nivel 4** | `Alta domiciliaria` | Verde (`#10B981`) | $1.0\times$ | Manejo ambulatorio con pautas de alarma domiciliaria. |

---

## 2. Fundamento Matemático: Priorización en el Nodo Raíz

Un árbol de decisión CART estándar selecciona divisiones maximizando la reducción de impureza de **Gini** o **Entropía**:

$$Gini(t) = 1 - \sum_{i=1}^{C} p_i^2 \qquad \qquad H(t) = -\sum_{i=1}^{C} p_i \log_2(p_i)$$

En urgencias reales, las consultas leves y cuadros febriles moderados suelen ser la mayoría del dataset. Un árbol sin ponderación tiende a colocar `Temperatura` en el nodo raíz, obligando a los casos críticos de hipoxemia o dolor torácico a atravesar mayor profundidad antes de ser detectados.

**TRIO MEDICAL SOFT** resuelve este problema integrando dos mecanismos activables en vivo mediante el interruptor **`Priorización Alto Riesgo (Raíz)`**:

1. **Aprendizaje Sensible al Costo (*Cost-Sensitive CART*):**  
   Las probabilidades de clase en cada nodo se ponderan según el peso de severidad clínica $w_i$:
   $$p_i^{(w)} = \frac{n_i \cdot w_i}{\sum_{j=1}^{C} n_j \cdot w_j}$$
2. **Multiplicador de Seguridad en Profundidad $0$:**  
   En el nodo raíz ($d = 0$), las variables con bandera de riesgo vital inmediato ($\text{SpO}_2$ y `Dolor torácico`) reciben un factor de priorización ($1.38\times$) sobre la ganancia ponderada $\Delta I$, asegurando que los signos de peligro inminente encabecen la evaluación y reduzcan la **Profundidad Media UCI**.

---

## 3. Funcionalidades del MVP (`trio_medical_soft.html`)

### Barra Superior de Control y Telemetría
* **Interruptor `Priorización Alto Riesgo (Raíz)` (`ON` / `OFF`):** Alterna instantáneamente entre el modelo clínico sensible al costo y un CART estándar sin pesos para comparar la estructura del árbol.
* **Criterio de Impureza:** Selector en tiempo real entre **Gini** y **Entropía**.
* **Profundidad Máxima:** Control interactivo de `max_depth` entre $2$ y $5$ niveles.
* **KPIs Clínicos en Vivo:** Recalcula automáticamente **Sensibilidad UCI (%)**, **Profundidad Media UCI**, **Precisión Global (%)** y **Total de Muestras**.

### Panel Operativo (3 Pestañas)
1. **Simular:**
   * **4 Presets Clínicos (1 clic):** *Hipoxemia Aguda*, *Dolor Torácico*, *Sepsis / Fiebre* y *Cuadro Leve*.
   * **Controles Fisiológicos Sincronizados:** Sliders con gradientes de riesgo fisiológico acoplados a entradas numéricas exactas e indicadores de estado (`Normal`, `Límite`, `Alerta`, `Crítico`).
   * **Tarjeta de Veredicto y Explicabilidad (XAI):** Muestra el nivel Manchester, recomendación de protocolo clínico y la **Regla Lógica Recorrida** en formato auditable (`SI ... Y ...` $\rightarrow$ `CLASE`).
2. **Cola (Simulación por Lotes):**
   * Permite encolar pacientes individuales o generar oleadas aleatorias de $5$ pacientes.
   * **Ejecución Secuencial Animada:** Recorre la cola actualizando contadores de ocupación (`Alta`, `Consulta`, `Observación`, `UCI`).
   * **Inspección y Exportación:** Clic en cualquier paciente para resaltar su ruta exacta y botón de exportación a **CSV**.
3. **Entrenar (Aprendizaje en Vivo):**
   * Formulario para inyectar nuevos casos clínicos etiquetados y observar cómo el árbol se reestructura en tiempo real.
   * Tabla compacta de registros con soporte para **Restaurar Dataset Base**, **Exportar JSON** e **Importar JSON** con validación de esquema.

### Lienzo SVG Interactivo
* **Layout Jerárquico Balanceado:** Calcula anchos de subárbol de abajo hacia arriba para garantizar **cero superposiciones** entre nodos en cualquier profundidad.
* **Recorrido Paso a Paso:** Controles de `Play / Pausa`, `Paso Anterior`, `Paso Siguiente`, `Reiniciar` y velocidad ($0.7\times$, $1\times$, $2\times$), acompañados de un pulso luminoso por la arista activa, atenuación de ramas descartadas y un *pill* de evaluación sobre el nodo actual.
* **Inspector Matemático de Nodos:** Al hacer clic en cualquier nodo se despliega su ID, nivel, impureza (Gini/Entropía), ganancia ($\Delta$), cantidad de muestras y barra apilada de distribución de clases.
* **Navegación Fluida:** Pan (arrastrar), Zoom (rueda del ratón y botones) y autoajuste (`Centrar Árbol`).

---

## 4. Arquitectura Técnica

La aplicación está contenida en un único archivo (`trio_medical_soft.html`) organizado en seis módulos JavaScript desacoplados para facilitar su mantenimiento o futura migración a un entorno Fullstack:

```mermaid
flowchart TD
    CFG["CLINICAL_CONFIG (Pesos Manchester, Rangos y Presets)"]
    DATA["DatasetModule (PRNG Mulberry32 · 180 Casos Base y Oleadas)"]
    CART["CartEngine (Motor CART · Gini/Entropía, Pesos y Traza XAI)"]
    LAYOUT["TreeLayoutEngine (Posicionamiento Espacial Balanceado sin Colisiones)"]
    SVG["SvgTreeRenderer (Renderizado SVG, Curvas Bézier, Pan/Zoom y Pulso)"]
    APP["AppController (Estado Reactivo, Simulador, Cola, Entrenamiento, CSV/JSON)"]

    CFG --> DATA
    CFG --> CART
    DATA --> CART
    CART --> LAYOUT
    LAYOUT --> SVG
    APP --> DATA
    APP --> CART
    SVG --> APP
```

### Estructura Modular del MVP y del Repositorio

```text
trio_medical_soft.html              # Estación web autocontenida (MVP zero-dependencies)
├── CLINICAL_CONFIG                 # Metadatos de clases, pesos de severidad, rangos y presets
├── DatasetModule                   # Generador determinista (Mulberry32) de 180 casos base y oleadas
├── CartEngine                      # Motor CART real (Gini/Entropía, pesos, traza paso a paso y métricas)
├── TreeLayoutEngine                # Algoritmo de posicionamiento espacial balanceado (sin colisiones)
├── SvgTreeRenderer                 # Renderizado SVG, curvas Bézier, pan/zoom y animaciones de pulso
└── AppController                   # Gestión de estado, UI reactiva, cola, XAI y exportadores CSV/JSON

TRIO-SOFT/
├── README.md                       # Documentación principal y arquitectura del proyecto
├── docs/
│   ├── TRIO_MEDICAL_SOFT.md        # Especificación clínica y matemática canónica (G2)
│   ├── assets/banner.svg           # Banner vectorial de telemetría clínica
│   └── workflows/ci.yml            # Plantilla de GitHub Actions lista para habilitar CI
├── scripts/
│   └── verify_repo.py              # Verificador local de integridad SDD, SVG, JSON y módulos
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md    # Checklist de calidad clínica/SDD para PRs
│   └── ISSUE_TEMPLATE/             # Plantillas estructuradas para reportes de errores y mejoras
├── CONTRIBUTING.md                 # Guía de contribución, invariantes clínicos y Conventional Commits
├── SECURITY.md                     # Política de seguridad, privacidad clínica y manejo seguro de DOM/JSON
└── LICENSE                         # Licencia MIT
```

---

## 5. Dataset Clínico Base y Esquema JSON

El simulador inicia con un conjunto sintético determinista de **$180$ registros** con proporciones realistas de un servicio de urgencias:

* **Alta domiciliaria:** $60$ registros ($33.3\%$)
* **Consulta general:** $50$ registros ($27.8\%$)
* **Observación:** $40$ registros ($22.2\%$)
* **UCI inmediata:** $30$ registros ($16.7\%$)

### Formato para Importación / Exportación JSON

```json
[
  {
    "id": "BASE-001",
    "spo2": 86,
    "fc": 124,
    "temp": 37.2,
    "dolor": 0,
    "label": "UCI inmediata",
    "isUserAdded": false
  }
]
```

> **Validación de importación:** Se requiere un arreglo JSON con al menos $4$ registros y etiquetas pertenecientes exactamente a `["Alta domiciliaria", "Consulta general", "Observación", "UCI inmediata"]`.

---

## 6. Guía de Uso y Demostración Rápida

### Ejecución Local
1. Clona o descarga el repositorio y abre el archivo `trio_medical_soft.html` directamente en cualquier navegador moderno (Chrome, Edge, Firefox o Safari). No requiere compilación ni servidor backend.
   ```bash
   git clone https://github.com/jhoaodidier/TRIO-SOFT.git
   ```

### Guion Sugerido para Presentación (G2)
1. **Demostrar la Priorización en el Nodo Raíz:** Con el interruptor `Priorización Alto Riesgo (Raíz)` en **`ON`**, observa que el nodo raíz evalúa una variable crítica ($\text{SpO}_2$ o `Dolor torácico`) y revisa la **Profundidad Media UCI** en la barra superior. Luego cámbialo a **`OFF`** para evidenciar cómo el árbol estándar desplaza la prioridad hacia variables de mayor frecuencia (como `Temperatura`), aumentando los pasos necesarios para detectar emergencias.
2. **Simular un Caso Crítico:** Haz clic en el preset **Hipoxemia Aguda** y sigue el recorrido animado paso a paso hasta activar la alerta de `UCI inmediata` y su regla lógica XAI.
3. **Inspeccionar la Matemática:** Haz clic en el nodo raíz y en una hoja para abrir el **Inspector Matemático** y mostrar la impureza, ganancia y distribución de muestras.
4. **Probar Escalabilidad y Reentrenamiento:** Ve a la pestaña **Cola** para lanzar una oleada de $5$ pacientes y exportar el CSV; luego pasa a **Entrenar** para inyectar un nuevo caso y ver la actualización inmediata del árbol.

---

## 7. Roadmap de Escalabilidad (Post-MVP)

Para llevar **TRIO MEDICAL SOFT** a un entorno productivo hospitalario o de investigación avanzada:
* **Integración Backend:** Conectar `CartEngine` a una API REST en Python (`FastAPI` + `scikit-learn`) manteniendo exactamente el mismo contrato de nodos JSON para el renderizador SVG.
* **Validación Cruzada y Matriz de Confusión:** Incorporar partición *Train/Test* y matriz de confusión $4 \times 4$ interactiva enfocada en falsos negativos críticos.
* **Interoperabilidad Clínica:** Soporte de ingesta de signos vitales bajo el estándar **HL7 FHIR** (`Observation` / `Encounter`).

---

## Gobernanza y Licencia

* [Especificación Canónica (G2)](./docs/TRIO_MEDICAL_SOFT.md)
* [Guía de Contribución](./CONTRIBUTING.md)
* [Política de Seguridad y Privacidad Clínica](./SECURITY.md)
* [Licencia MIT](./LICENSE)
