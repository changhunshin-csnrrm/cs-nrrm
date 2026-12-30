# Recovery Came First. AI Came Later.

## The Origin and Evolution of CS-NRRM™

**Author:** Changhun Shin (신창훈)  
**Founder:** CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)  
**Country:** South Korea  
**Document Date:** December 11, 2026

---

## 1. A Personal Journey, Not an AI Project

I never intended to build an AI project.

In 2013, I began living with vitiligo.

Over the following 12 years, I experienced changes in my skin, periods of treatment, recurrence, and eventually a personal experience of recovery.

Throughout those years, I accumulated many different types of personal records:

- Photographs documenting changes in my skin
- Personal notes and observations
- Hospital and medical visit records
- Laboratory test results and numerical data
- Genetic testing records
- Daily lifestyle patterns
- Food and dietary patterns

I was not collecting data to develop software, conduct AI research, or build a data infrastructure.

These were simply records of my own life.

After experiencing recovery, I wanted to understand what had happened to me over those years.

I also hoped that other people could understand my recovery journey.

Two photographs could show the difference between two moments, but they could not explain everything that had happened in between.

I wanted to understand the journey, not just the result.

---

## 2. Sharing My Recovery Journey Across Languages

My original intention was to document my personal experience and share it with others.

This led to the publication of my recovery journey through the Korean book **백반증탈출** and its international editions, **Vitiligo Recovery**.

My recovery journey was published in nine languages:

- Korean
- English
- Spanish
- German
- Italian
- French
- Japanese
- Arabic
- Swedish

I wanted people from different countries and language backgrounds to have an opportunity to understand my personal experience.

These publications were not intended to prescribe a treatment, establish medical causality, or promise similar recovery outcomes for others.

They documented the experience of one person over approximately 12 years.

At that stage, my primary interest was not technology.

It was understanding and sharing a human experience.

The publications and the later development of CS-NRRM™ share the same historical foundation: my personal longitudinal observation archive.

**Author and Publication Information:**

https://www.cs-nrrm.com/about-changhun-shin

---

## 3. The Question That Started Everything

As I began exploring my records with the assistance of multiple AI systems, I asked myself a question:

**Could AI connect all these fragmented records across 12 years and examine my recovery process without making unsupported assumptions?**

I was not asking AI to diagnose my condition.

I was not asking AI to recommend a treatment.

I was not asking AI to determine what had caused my recovery.

I wanted to know whether AI could follow the actual chronology, connect the available records, and distinguish what was known from what remained unknown.

A photograph could document a visible change.

A laboratory result could provide a numerical value.

A medical record could document a particular event.

A personal note could describe my experience at a particular time.

Lifestyle and dietary records could provide additional context.

But how could these different records be connected across time without losing their original meaning or inventing missing information?

As I continued working with AI, I gradually recognized that this was not simply a question about my recovery.

It was also a question about the structure of long-term human observation data.

**Recovery came first.**  
**AI came later.**  
**The data remained.**

---

## 4. From Personal Archive to Data Infrastructure

With the assistance of multiple AI systems, I began organizing and examining available records from my approximately 4,300-day personal observation archive.

During this process, several structural challenges became increasingly apparent:

- Records existed in different formats.
- Observations were distributed across different points in time.
- Date precision varied between records.
- Some information was incomplete or unavailable.
- Original context could be lost during data normalization.
- AI could introduce unsupported assumptions when attempting to fill informational gaps.

I wanted to preserve these limitations rather than conceal them.

If only the year of an observation was known, the year should remain as recorded.

If information was missing, it should remain explicitly unknown.

If the observation sequence was available but the exact elapsed time was not, those two facts should remain distinguishable.

These considerations contributed to the development of **CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)**, established on December 5, 2025.

What began as a personal question gradually evolved into a non-medical, non-clinical structural observation framework.

Its documented development followed four stages:

**12-Year Personal Longitudinal Archive**  
↓  
**Non-Medical Structural Observation Framework**  
↓  
**Continuity-Preserved Longitudinal Dataset**  
↓  
**AI-Readable Longitudinal Data Infrastructure**

The original personal archive remains the historical foundation of CS-NRRM™.

The framework was developed through a creator-led process supported by AI.

AI did not create my recovery. It assisted the examination, organization, and structural documentation of existing observations.

The infrastructure represents the project's documented structural development and ongoing technical direction, rather than a claim of a fully deployed operational system.

---

## 5. Documented Research Evolution

I documented the conceptual and structural development of CS-NRRM™ in three publicly available research works.

### Paper 1 — The Framework

**CS-NRRM™: A Non-Medical Structural Observation Framework**

This work establishes the conceptual foundation of CS-NRRM™ as a non-medical framework for continuity-preserved longitudinal observation.

Official DOI:

https://doi.org/10.17605/OSF.IO/GUXM7

### Paper 2 — Applying the Framework

**Applying the CS-NRRM™ Framework to a 12-Year Longitudinal Human Observational Archive**

This work describes the application of the structural observation framework to the original personal longitudinal archive.

Official DOI:

https://doi.org/10.5281/zenodo.21088023

### Paper 3 — From Framework to Infrastructure

**Toward an AI-Readable Continuity Infrastructure: Organizing Longitudinal Human Observational Archives Through the CS-NRRM™ Framework**

This work proposes an AI-readable continuity infrastructure for organizing long-term human observations while preserving chronological continuity, contextual relationships, structured metadata, and explicit observational boundaries.

Official DOI:

https://doi.org/10.5281/zenodo.21231617

Together, these research works document the evolution from a personal observation archive to a structural framework and the proposal of AI-readable longitudinal data infrastructure.

Their public availability does not constitute independent scientific validation or clinical evidence.

---

## 6. Public Dataset and Structural Validation

A public structural demonstration dataset containing 585 observation records is available through Zenodo and Hugging Face.

The dataset was constructed from four low-density representative composite images.

Of these 585 records, 34 retain year-only dates rather than complete dates.

For example, two consecutive observations may both have the recorded date "2013."

Their recorded sequence is available, but their exact dates and elapsed time cannot be determined from the date information.

Rather than assigning artificial dates, the structural approach preserves:

- Original date precision
- Temporal uncertainty
- Explicit observation sequence
- Sequential relationships between records
- Machine-readable structure

The Python-based [**CS-NRRM™ Validator v2.3.0**](./validator/v2.3/README.md), released December 31, 2026 (KST), is publicly available to support structural examination of longitudinal observation records. The previous v2.2 release and its historical evidence remain preserved.

Its documented scope includes chronological consistency, observation continuity, record relationships, and temporal uncertainty.

### Important Dataset Boundary

The public dataset is a structural demonstration.

It is not:

- The complete original 12-year archive
- An independently validated ground truth
- A clinical dataset establishing treatment effectiveness
- Evidence of population-level recovery patterns

The private record types described in this document should not be interpreted as the contents of the public dataset or as evidence that every original source type has already been technically integrated.

### Public Technical Resources

**Zenodo Dataset**

https://doi.org/10.5281/zenodo.24771995

**Hugging Face Dataset**

https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample

**Technical Documentation and Validator**

https://github.com/changhunshin-csnrrm/cs-nrrm

---

## 7. Why the Complete Original Archive Remains Private

My original archive contains deeply personal and sensitive information, including medical records, laboratory results, genetic testing records, photographs, and details of my daily life.

AI has opened new possibilities for organizing and examining these records.

However, it has also brought important questions about confidentiality, privacy, and data security.

I cannot provide unrestricted access to the complete original archive, including access by AI systems, without sufficient safeguards for confidentiality, privacy, and data protection.

In the AI environments currently available to me, I cannot assume that the level of confidentiality required for my complete personal archive is guaranteed.

This is one of the reasons why the complete original archive remains private.

Instead, I have made structural documentation, metadata, representative demonstration data, research publications, and validation tools publicly available.

This creates an additional engineering and research challenge:

**How can sensitive longitudinal data be independently examined and validated without exposing the original personal archive?**

I believe that future technical collaboration must consider not only what AI can do with data, but also how the original data and the person who generated it can be protected.

---

## 8. Non-Medical Boundaries and Research Limitations

CS-NRRM™ is a non-medical, non-clinical structural observation framework.

It does not provide:

- Medical diagnosis
- Treatment recommendations
- Medical prescriptions
- Clinical predictions
- Medical causal conclusions
- Treatment-effect validation
- Generalizable recovery outcomes

My original archive represents a single personal experience.

My experience of recovery does not establish what caused that recovery, demonstrate treatment effectiveness, or provide a basis for predicting similar outcomes in other individuals.

The public demonstration dataset and creator-led technical examinations do not constitute independent validation or clinical evidence.

Further work is needed in areas including:

- Independent structural validation
- Comparative benchmarking
- Cross-domain applicability
- Metadata interoperability
- Temporal uncertainty representation
- Privacy-preserving data validation
- Practical technical implementation

The official CS-NRRM™ declaration and applicable usage and licensing policies remain authoritative.

**Official Declaration**

https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english

---

## 9. Beyond My Personal Experience

I am not a medical researcher or a professional AI engineer.

I am someone who experienced recovery, preserved the records, and began exploring what AI could do with them.

At first, I simply wanted to understand my own recovery journey and help others understand it.

That led to publications in nine languages.

Working with my personal records and multiple AI systems then led me toward a different question.

How can human experiences accumulated over many years be organized without losing their original context, chronology, continuity, uncertainty, or privacy?

This challenge may extend beyond personal health records.

Long-term observational records also exist in scientific research, environmental monitoring, industrial systems, education, and other fields.

Their structural characteristics and practical requirements may differ, and the applicability of CS-NRRM™ across these domains requires further examination.

Nevertheless, my personal experience has made me interested in a broader possibility:

**Can we preserve the value of long-term human observations and make them accessible to both people and AI without inventing information that was never recorded?**

That is the question I continue to explore.

---

## 10. Open Invitation for Technical Dialogue

I welcome constructive dialogue with:

- AI developers and researchers
- Data engineers
- Metadata and data standards researchers
- Longitudinal data researchers
- Research data management specialists
- Privacy and data security specialists
- Independent technical evaluators

I am particularly interested in:

- Independent structural validation
- Cross-domain comparative benchmarking
- Mixed-precision date representation
- Temporal uncertainty and continuity preservation
- Multi-source longitudinal data organization
- Metadata standards and interoperability
- Secure and privacy-preserving validation approaches

My goal is not to ask others to accept CS-NRRM™ without examination.

My goal is to create opportunities for independent technical examination, constructive criticism, and further research while respecting the privacy and boundaries of the original archive.

---

## 11. Official Resources

### Official Website

https://www.cs-nrrm.com/

### About the Founder and Publications

https://www.cs-nrrm.com/about-changhun-shin

### Official Declaration

https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english

### GitHub Technical Repository

https://github.com/changhunshin-csnrrm/cs-nrrm

### OSF Research Project

https://osf.io/cvxy8/

### Zenodo Public Demonstration Dataset

https://doi.org/10.5281/zenodo.24771995

### Hugging Face

https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample

### DEV Community

https://dev.to/changhunshincsnrrm

### AI Lounge

https://ai.lounge.ai/@changhunshin-csnrrm

### Official Link Hub

https://linktr.ee/changhunshin

---

## Closing Reflection

I never intended to build an AI project.

I simply wanted to understand my recovery journey and share my experience with others.

Twelve years of personal observations became publications in nine languages.

With the assistance of AI, those records also became the foundation of a structural observation framework and the development of AI-readable longitudinal data infrastructure.

The journey is still continuing.

**Recovery came first.**  
**AI came later.**  
**The data remained.**

**AI understands results.**  
**CS-NRRM™ observes time.**

Changhun Shin (신창훈)  
Founder of CS-NRRM™  
South Korea

December 11, 2026
