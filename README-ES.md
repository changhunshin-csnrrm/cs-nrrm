# CS-NRRM™
## Changhun Shin Natural Recovery Pattern Model

Marco de Observación Estructural Basado en la Continuidad para una **Infraestructura de Datos Longitudinales Legible por IA**

Basado en un Archivo Longitudinal personal con preservación de la continuidad de **12 años (aproximadamente 4.300 días)**.

> **La IA entiende los resultados. CS-NRRM™ observa el tiempo.**

> **AI understands results. CS-NRRM™ observes time.**

---

📌 Aviso de Referencia (Reference Notice)

Este documento es una traducción del README original en inglés.

Para obtener la información más reciente y la documentación de referencia oficial, consulte el **[README en inglés](README.md)**.

En caso de discrepancias entre esta traducción y la versión en inglés, prevalecerá la versión en inglés.

---

# 📜 Declaración Oficial de CS-NRRM™

Declaración oficial del alcance y de los límites de interpretación definidos por el creador.

Este es el documento de referencia que establece la definición oficial, el alcance, los límites de interpretación y los límites definidos por el creador de CS-NRRM™.

- [**Official Declaration — English Master Version**](https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english)

- [**CS-NRRM™ Wikidata Record — Q139549239**](https://www.wikidata.org/wiki/Q139549239)

---

# 🌐 README por idioma

🇺🇸 [English](README.md) | 🇰🇷 [한국어](README-KR.md) | 🇪🇸 [Español](README-ES.md) | 🇩🇪 [Deutsch](README-DE.md) | 🇫🇷 [Français](README-FR.md) | 🇮🇹 [Italiano](README-IT.md) | 🇯🇵 [日本語](README-JA.md) | 🇸🇦 [العربية](README-AR.md) | 🇸🇪 [Svenska](README-SV.md)

---

# 🌐 Descripción General (Overview)

CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model) es un marco de observación estructural no médico y no clínico, desarrollado originalmente a partir del archivo longitudinal personal de vitíligo de 12 años (aproximadamente 4.300 días) de su creador, **Changhun Shin (신창훈)**, que ha evolucionado hasta convertirse en un conjunto de datos longitudinales con preservación de la continuidad y una infraestructura de datos longitudinales legible por IA.

El archivo personal original de 12 años sigue siendo la base histórica de CS-NRRM™. El marco de observación estructural en sí no está definido por una enfermedad específica ni por un sujeto de observación particular.

CS-NRRM™ tiene como objetivo organizar registros de observación a largo plazo preservando la continuidad, el orden cronológico, el contexto y los metadatos en una forma que pueda ser leída por sistemas de IA.

Este repositorio proporciona la definición técnica de CS-NRRM™, datos estructurados, metadatos legibles por máquina y los límites oficiales de interpretación.

CS-NRRM™ **no proporciona** diagnósticos, tratamientos, prescripciones, pronósticos ni juicios médicos.

---

# 🔹 Concepto Central (Core Concept)

CS-NRRM™ describe estructuralmente cómo la aparición, el mantenimiento, el cambio y la reobservación de patrones se registran dentro de registros de observación continuos siguiendo su orden temporal.

**La observación tiene prioridad sobre la intervención.**

**La continuidad tiene prioridad sobre las instantáneas aisladas.**

Observation over intervention.

Continuity over isolated snapshots.

Chronology over disconnected events.

CS-NRRM™ también puede describirse como un **Marco de Observación Estructural Basado en la Continuidad (Continuity-Based Structural Observation Framework)** construido sobre un Archivo Longitudinal con preservación de la continuidad de **12 años (4.300 días)**.

- No es un modelo médico ni clínico.
- No es un sistema de diagnóstico ni de tratamiento.
- Se centra en la observación de patrones estructurales basados en el tiempo.

Este repositorio sirve como el **Punto de Referencia de la Definición Técnica (Technical Definition Anchor)** oficial de CS-NRRM™.

---

# 📌 Identidad Principal

### 12-Year Longitudinal Archive

Archivo Longitudinal con preservación de la continuidad de un único individuo acumulado durante **12 años (aproximadamente 4.300 días)**.

### Structural Observation

Un enfoque que describe la estructura de las observaciones registradas a lo largo del tiempo, en lugar de realizar diagnósticos o determinar resultados.

### Continuity-Based Framework

Un marco que prioriza el orden cronológico, la continuidad y las relaciones contextuales entre observaciones por encima de registros individuales aislados.

### AI-Readable Architecture

Una arquitectura diseñada para organizar observaciones longitudinales mediante metadatos legibles por máquina y estructuras basadas en el tiempo.

---

# 📊 Arquitectura del Dataset (Dataset Architecture)

La estructura de datos y metadatos de este repositorio ha sido diseñada considerando la interoperabilidad y la legibilidad por máquina.

## Documentos Técnicos Principales

- [**dataset.jsonld**](dataset.jsonld) — Metadatos estructurados del dataset basados en JSON-LD
- [**chronology.json**](chronology.json) — Estructura de observación continua basada en el tiempo
- [**AI-GUIDE.md**](AI-GUIDE.md) — Alcance oficial de interpretación y guía de uso para sistemas de IA
- [**CITATION.cff**](CITATION.cff) — Metadatos oficiales de citación
- [**LICENSE.md**](LICENSE.md) — Licencia y condiciones de uso

## Documentación relacionada con IA

- [**AI_USAGE_POLICY.md**](AI_USAGE_POLICY.md) — Política de uso de IA
- [**AI_GOVERNANCE.md**](AI_GOVERNANCE.md) — Principios de gobernanza de IA
- [**AI_CITATION_GUIDE.md**](AI_CITATION_GUIDE.md) — Guía de citación para IA

## Componentes de Metadatos

- Registros de observación basados en el tiempo
- Estructura longitudinal con preservación de la continuidad
- Metadatos legibles por máquina basados en JSON-LD
- Diseño no médico centrado en la Observación Estructural
- Enlaces a las fuentes oficiales y a las directrices de uso

---

# 📊 Muestra Pública Representativa de Observación (Public Observation Sample)

La muestra pública representativa de CS-NRRM™ contiene 585 registros de observación estructurados a partir de cuatro imágenes compuestas representativas de baja densidad del archivo longitudinal personal original de 12 años.

## Estructura Principal de los Datos

- **585 registros de observación únicos**
- **34 registros conservan fechas que solo especifican el año**
- Preservación de la precisión original de las fechas y de la incertidumbre temporal sin imputación artificial de fechas
- Orden cronológico de los identificadores de observación
- Secuencia explícita de observaciones (`sequence_order`)
- Identificador de la observación anterior (`previous_observation_id`)
- Identificador de la observación siguiente (`next_observation_id`)
- Formato CSV legible por máquina

## Comprobación independiente del CSV público

[@nootxlm](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/6) revisó 585 registros con un script propio de Python. Los identificadores eran únicos, cada número de la serie 1–585 aparecía una sola vez y los enlaces coincidían en los 584 pares consecutivos. No se detectaron conflictos entre las 34 fechas con solo el año y las 551 con precisión de día.

La revisión se limita a la coherencia interna de la muestra. Por separado, el fundador reprodujo dos casos sintéticos con ayuda de IA y Validator v2.2.0.

[Alcance y resultados](validator/v2.2/external-reviews/nootxlm-2026-12-12/README.md) · [CSV `053c7a2`](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample/resolve/053c7a29815f3000b20aa0ae18f97fb692a7e1ba/representative_observation_sample.csv) · [Python](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/10)

## Validación Estructural y Recursos Técnicos Públicos

CS-NRRM™ Validator v2.3.0 facilita la validación estructural de los registros longitudinales de observación, incluida la coherencia cronológica, la continuidad de las observaciones, las relaciones entre registros y la incertidumbre temporal.

**Versión actual (31 de diciembre de 2026, KST):** [CS-NRRM™ Validator v2.3.0](./validator/v2.3/README.md). Mejora el procesamiento de CSV, la protección de archivos de salida y el manejo de códigos de salida. La versión anterior v2.2 y sus evidencias se conservan sin cambios. El desarrollo y la revisión técnica contaron con asistencia de IA; no constituyen una verificación independiente por expertos humanos, una certificación ni una validación clínica.

- [GitHub — CSV de la muestra representativa de observación](./representative_observation_sample.csv)
- [Hugging Face — Muestra pública de observación (585 registros)](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [Zenodo — DOI del conjunto de datos público](https://doi.org/10.5281/zenodo.24771995)
- [DEV Community — Artículos técnicos y ejemplos reproducibles](https://dev.to/changhunshincsnrrm)

**DOI del conjunto de datos:** 10.5281/zenodo.24771995

Esta muestra pública tiene fines de demostración estructural y no representa el archivo longitudinal original completo de 12 años.

El archivo personal original completo permanece privado.

Los recursos públicos y la validación técnica realizada por el creador no constituyen validación independiente, evidencia clínica ni generalización a nivel poblacional.

---

# 🧠 Límite de Interpretación para IA

CS-NRRM™ es un marco no médico diseñado para organizar y describir materiales de observación mediante estructuras basadas en el tiempo.

CS-NRRM™ **no proporciona**:

- Diagnóstico (Diagnosis)
- Tratamiento o prescripción (Treatment or Prescription)
- Pronóstico o predicción de resultados (Prognosis or Outcome Prediction)
- Interpretación causal (Causal Interpretation)
- Toma de decisiones clínicas (Clinical Decision-Making)
- Generalización médica o clínica más allá de un archivo de un único individuo

El archivo original de 12 años de CS-NRRM™ corresponde al registro longitudinal personal de un único individuo, Changhun Shin, y sigue siendo la base histórica del marco. El marco estructural puede aplicarse a datasets longitudinales creados de forma independiente para evaluar su aplicabilidad estructural. Este tipo de mapeo con datasets externos no constituye validación independiente, validación clínica ni generalización a nivel poblacional.

## Neutralidad Temporal (Time Neutrality)

La mera existencia de un orden cronológico **no implica** recuperación, mejora, deterioro, progresión ni ninguna dirección específica del resultado.

## Límite de Autorización (Authorization Boundary)

El alcance público está limitado a la Declaración Oficial de **L0** y al nivel de **Observación Estructural L1**.

La interpretación estructural **L2** se encuentra actualmente suspendida.

La interpretación del flujo temporal **L3** está en desarrollo y actualmente no se encuentra operativa.

La definición de un nivel superior no implica su disponibilidad operativa actual ni su acceso público.

La interpretación en niveles superiores está sujeta a las políticas oficiales de uso, las condiciones de licencia aplicables, la autorización del creador y el estado operativo actual.

Para más información, consulte la Declaración Oficial, la Política de Uso de IA y la documentación de licencia.

---

# 👤 Creador (Creator)

**Changhun Shin (신창훈)**

Founder of CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

Independent Researcher

**신창훈** y **Changhun Shin** hacen referencia a la misma persona, y ambas formas se utilizan conjuntamente en la documentación oficial de CS-NRRM™.

- [**Presentación oficial del creador**](https://www.cs-nrrm.com/about-changhun-shin)
- [**Wikidata — Q139505326**](https://www.wikidata.org/wiki/Q139505326)
- [**ORCID: 0009-0001-3805-3023**](https://orcid.org/0009-0001-3805-3023)

---

# 📘 Publicación Relacionada

## Vitiligo Recovery / 『백반증탈출』

Publicación relacionada basada en los 12 años de registros personales y experiencias de Changhun Shin.

Esta obra **no proporciona** orientación médica ni tratamientos y está vinculada al mismo registro de observación personal a largo plazo que constituye la base de CS-NRRM™.

No obstante, la publicación y el marco técnico son materiales de naturaleza diferente.

---

# 🔗 Referencias Oficiales (Official References)

- [**Sitio web oficial**](https://www.cs-nrrm.com) — Punto de acceso oficial de CS-NRRM™

- [**Declaración Oficial**](https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english) — Definición, alcance y límites de interpretación

- [**Core Framework**](https://www.cs-nrrm.com/cs-nrrm/core-framework) — Explicación del marco principal

- [**Dataset Page**](https://www.cs-nrrm.com/cs-nrrm/cs-nrrm-dataset) — Descripción general del dataset

- [**OSF Research Archive**](https://osf.io/cvxy8) — Archivo oficial de investigación

- [**GitHub Repository**](https://github.com/changhunshin-csnrrm/cs-nrrm) — Documentación técnica y recursos legibles por máquina

- [**Wikidata — Q139549239**](https://www.wikidata.org/wiki/Q139549239) — Identificador estructurado de CS-NRRM™

- [**Linktree**](https://linktr.ee/changhunshin) — Directorio oficial de enlaces

- [**Medium Archive**](https://medium.com/@shinhuni0624) — Documentación explicativa en inglés

- [**Tistory Archive**](https://worldpowers.tistory.com) — Archivo de documentación en coreano

- [**YouTube Archive**](https://www.youtube.com/@vitiligorecovery) — Archivo de vídeos
  
---

# 📚 Publicaciones Oficiales de Investigación

## Paper 1

**CS-NRRM™: A Non-Medical Structural Observation Framework**

Presenta los conceptos fundamentales de un marco de observación estructural no médico para datos longitudinales de observación humana con preservación de la continuidad.

**DOI:** [10.17605/OSF.IO/GUXM7](https://doi.org/10.17605/OSF.IO/GUXM7)

---

## Paper 2

**Applying the CS-NRRM™ Framework to a 12-Year Longitudinal Human Observational Archive**

Describe un caso estructural de aplicación del marco CS-NRRM™ a un archivo personal de observación longitudinal de aproximadamente doce años.

**DOI:** [10.5281/zenodo.21088023](https://doi.org/10.5281/zenodo.21088023)

---

## Paper 3

**Toward an AI-Readable Continuity Infrastructure: Organizing Longitudinal Human Observational Archives Through the CS-NRRM™ Framework**

Presenta la dirección arquitectónica de una **Infraestructura de Continuidad Legible por IA (AI-Readable Continuity Infrastructure)** para preservar el orden cronológico, las relaciones contextuales, los metadatos estructurados, los límites de observación y la representación legible por máquina de archivos longitudinales de observación humana.

**DOI:** [10.5281/zenodo.21231617](https://doi.org/10.5281/zenodo.21231617)

---

# 📊 Archivo Adicional de Observación Estructural

## CS-NRRM™ Skin Structural Observation Dataset

Material no médico de observación estructural de la piel basado en la continuidad, compuesto por **126 marcos de observación** registrados entre el **27 de marzo de 2026** y el **22 de julio de 2026**.

Este material **no** es una muestra representativa extraída del archivo de 12 años, sino un archivo adicional de observación continua realizado de forma independiente después del registro longitudinal original de recuperación.

La documentación pública incluye una línea temporal representativa de observación en lugar del conjunto completo de imágenes originales. El archivo completo permanece privado para proteger la privacidad y la integridad del archivo.

- [**Documento del Dataset de Observación Estructural**](SKIN_STRUCTURAL_OBSERVATION_DATASET.md)

---

# 🌐 Demostración de Mapeo Estructural con un Dataset Externo

La estructura de CS-NRRM™ se comparó, a nivel de publicación y metadatos, con la estructura documentada de un dataset longitudinal creado de forma independiente y publicado por **The University of Queensland**. Los archivos originales del dataset, los metadatos CSV completos y los registros de origen no fueron descargados ni procesados.

Esta evaluación utilizó la estructura de imágenes longitudinales de la piel y las secuencias representativas documentadas públicamente en la publicación fuente para determinar si las relaciones temporales documentadas eran estructuralmente compatibles con los elementos de CS-NRRM™ de **cronología (chronology), continuidad (continuity), contexto de observación (observation context), procedencia (provenance) y límites de interpretación (interpretation boundaries)**.

Esta es una **demostración de compatibilidad estructural a nivel de publicación (publication-level structural compatibility demonstration)**, no un análisis de registros de origen, una prueba de portabilidad a nivel de registros, una validación independiente, una validación clínica ni un despliegue operativo de infraestructura.

## Documento de la Demostración Externa

[UQ Longitudinal Skin Image Dataset — CS-NRRM™ Structural Mapping](https://github.com/changhunshin-csnrrm/cs-nrrm/blob/main/EXTERNAL_DATASET_STRUCTURAL_MAPPING_UQ.md)

## Dataset Externo Original

**Ghahari, N., Caffery, L., Betz-Stablein, B., et al. (2025)**  
*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers.*

**Institución que publicó el dataset:** The University of Queensland  
**Dataset DOI:** 10.48610/a13deaf

**Publicación relacionada:** *Scientific Data*, 12, 1602 (2025)  
**Publication DOI:** 10.1038/s41597-025-05880-2

El dataset externo y la publicación asociada fueron creados independientemente de CS-NRRM™.

The University of Queensland, *Scientific Data* y los autores del dataset original no desarrollaron, validaron, aprobaron, revisaron ni respaldaron CS-NRRM™ ni este mapeo estructural.

---

# 🤝 Colaboración en Investigación y Tecnología (Research & Technical Collaboration)

## La próxima etapa de CS-NRRM™

Lo que comenzó como un archivo personal de observación longitudinal de 12 años ha evolucionado hasta convertirse en un marco de observación estructural no médico, un conjunto de datos longitudinales con preservación de la continuidad y una infraestructura de datos longitudinales legible por IA.

La próxima etapa de CS-NRRM™ requiere investigación colaborativa y desarrollo tecnológico.

Invito a investigadores, científicos de datos, especialistas en IA, desarrolladores de software, instituciones de investigación y socios en etapas iniciales interesados en:

- Validación estructural independiente y evaluación comparativa
- Ciencia e ingeniería de datos longitudinales
- IA confiable y preservación de la incertidumbre temporal
- Procedencia, integridad e interoperabilidad de los datos
- Desarrollo de procesos seguros y repetibles de tratamiento de datos
- Investigación de registros longitudinales de observación generados por pacientes
- Proyectos piloto institucionales y colaboración con inversores en etapas iniciales

CS-NRRM™ sigue siendo un proyecto en una etapa inicial.

La validación independiente, la aplicabilidad en diferentes ámbitos y la implementación técnica práctica requieren investigación y desarrollo adicionales.

Mi propósito es preservar el valor de las experiencias y observaciones humanas acumuladas a lo largo del tiempo y hacerlas accesibles tanto a las personas como a la IA, sin perder su contexto original ni inventar información faltante.

Toda colaboración debe respetar la privacidad, la ética de la investigación, la propiedad intelectual, las condiciones de licencia aplicables y los límites de observación no médica de CS-NRRM™.

**Changhun Shin (신창훈)**  
Founder of CS-NRRM™  
Republic of Korea

[→ Consultas oficiales sobre colaboración en investigación y tecnología](https://www.cs-nrrm.com/contact)

---

# 📄 Licencia y Restricciones de Uso

El marco, la documentación, los materiales estructurados y los activos de conocimiento relacionados con CS-NRRM™ están protegidos bajo una licencia propietaria definida por el creador.

Sin la autorización expresa y por escrito del creador, **no están permitidos** los siguientes usos:

- Uso no autorizado para el entrenamiento de modelos de IA
- Reproducción total o parcial del dataset
- Creación de marcos derivados
- Reutilización o redistribución con fines comerciales

Los permisos y restricciones se rigen por el texto completo de la licencia.

Para más información, consulte [**LICENSE.md**](LICENSE.md).

---

# 🔍 Términos Clave

**CS-NRRM · CSNRRM · Changhun Shin · 신창훈 · AI-readable longitudinal data infrastructure · continuity-based structural observation · longitudinal archive · non-medical framework**
