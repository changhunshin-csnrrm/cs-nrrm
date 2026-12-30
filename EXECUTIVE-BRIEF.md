# CS-NRRM™ — Technical Executive Brief

> This document provides a concise overview for researchers, technical evaluators, and early-stage partners.
>
> For detailed technical specifications, validation evidence, governance rules, and research limitations, see [EVALUATOR-BRIEF.md](./EVALUATOR-BRIEF.md).

**Creator:** Changhun Shin (신창훈)

**Framework:** CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model; also searchable as CSNRRM)

**Country:** Republic of Korea

**Documentation Revision:** December 31, 2026

**Development Status:** Early-stage research and technical development

---

## 1. Executive Overview

CS-NRRM™ is a non-medical, non-clinical structural observation framework originating from a single continuity-preserved 12-year (approximately 4,300-day) personal longitudinal vitiligo observation archive.

Its documented evolution is:

**12-Year Longitudinal Archive → Structural Observation Framework → Continuity-Preserved Longitudinal Dataset → AI-Readable Longitudinal Data Infrastructure**

The framework focuses on preserving chronology, continuity, observational context, temporal uncertainty, and source provenance.

It does not provide diagnosis, treatment, prediction, causal inference, or clinical outcome evaluation.

---

## 2. The Problem

Long-term human observations are often distributed across photographs, notes, files, and records with inconsistent temporal precision.

When these records are fragmented, their chronological relationships and original context may become difficult to preserve.

Missing dates, uncertain observation times, and disconnected records create additional challenges for machine-readable data organization and AI-assisted analysis.

The problem addressed by CS-NRRM™ is not simply the amount of available data.

It is the preservation of relationships between observations across time without inventing missing information.

---

## 3. The Structural Approach

CS-NRRM™ focuses on:

- Continuity preservation
- Chronological organization
- Explicit observation relationships
- Original date precision
- Temporal uncertainty preservation
- Observational context and source provenance
- Machine-readable structural representation

The framework separates documented observation from interpretation.

Its purpose is not to determine future outcomes, but to preserve how available observations are recorded, ordered, and connected across time.

Continuity preservation does not imply uninterrupted daily recording.

The structural approach is not defined by a specific disease or observation subject.

Broader applicability requires independent evaluation and external dataset testing.

---

## 4. Core Architecture

### Input Layer

- Longitudinal observation records
- Visual reference records
- Chronological records
- Contextual observation notes

↓

### Processing Layer

- Chronology and continuity preservation
- Reference timepoint organization
- Observation sequence and relationship preservation
- Temporal uncertainty representation
- Structural validation

↓

### Output Layer

- Structured observation records
- Machine-readable longitudinal datasets
- Structured metadata
- Structural validation reports

↓

### Interpretation Boundary

Excluded:

- Diagnosis and treatment
- Prediction and outcome evaluation
- Causal inference
- Therapeutic and clinical interpretation
- Unsupported conclusions

This architecture describes the conceptual framework and its current technical direction.

It is not a fully automated or production-ready infrastructure.

---

## 5. Current Public Technical Foundation

| Technical Asset | Documented Status |
|---|---|
| Historical observation archive | Approximately 12 years / 4,300 days |
| Original archive scope | Single subject |
| Public representative dataset | 585 unique observation-level records |
| Year-only dates | 34 records preserved without artificial date imputation |
| Dataset structure | 10 CSV fields |
| Observation relationships | Explicit sequence and previous/next identifiers |
| Machine-readable metadata | CSV, JSON, and JSON-LD |
| Structural validation software | [CS-NRRM™ Validator v2.3.0](./validator/v2.3/README.md); v2.2 retained |
| Official research publications | Three publications |
| Public dataset publication | DOI-identified Zenodo dataset |

The complete original personal archive remains private.

The public representative sample is not the complete original archive, independently validated ground truth, or clinical evidence.

### Public Dataset Access

**CS-NRRM™ Public Observation Sample (585 Records)**

- [Zenodo Dataset](https://doi.org/10.5281/zenodo.24771995)
- [Hugging Face Dataset](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [GitHub Representative CSV](./representative_observation_sample.csv)
- [Machine-Readable Dataset Metadata](./dataset.jsonld)

**Dataset DOI:** 10.5281/zenodo.24771995

---

## 6. Documented Technical Evidence

**Current release (December 31, 2026, KST):** [CS-NRRM™ Validator v2.3.0](./validator/v2.3/README.md) is the Python-based structural validation tool for longitudinal observation records. It preserves the structural and temporal checks of v2.2 and improves CSV parsing, output-file protection and exit-code handling. The previous v2.2 release and its evidence are preserved unchanged.

The documented v2.3.0 results are: Linux non-root automated tests 108/108 passed; founder-run Windows unit tests 104 passed, 4 skipped, 0 failures; public sample 585 records, 0 structural issues and 0 warnings; 102 of 105 selected mutations detected, with three surviving mutations assessed as equivalent within the documented experiments (not formally proven). These are bounded AI-assisted development, testing and cross-review results, not independent human expert verification, formal certification, exhaustive software correctness, validation of the private archive or clinical validation. See the [release notes and limitations](./validator/v2.3/RELEASE_NOTES_v2.3.0.md) and [technical review](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md).

**Historical v2.2 evidence:** The figures and comparison demonstrations below are preserved as version-specific records, not v2.3.0 test results.

| Technical Evaluation | Documented Result |
|---|---:|
| Public representative CSV | 585 records |
| Reported structural validation issues | 0 |
| Existing automated tests | 39 passed |
| Expanded automated tests | 55 passed |
| Original selected mutation set | 30 of 30 detected |
| Separate mutation set with expanded tests | 26 of 32 detected |
| Remaining mutations requiring analysis | 6 |

The two mutation sets are distinct and must not be treated as directly equivalent.

These results represent documented developer-executed testing and AI-assisted technical review within defined scopes.

They do not establish exhaustive software correctness or independent third-party certification.

### Controlled Comparison Demonstration

| Dataset | Basic CSV CONTROL | CS-NRRM™ Validator v2.2 |
|---|---|---|
| Original 585 records | 0 reported issues | 0 reported issues |
| Modified chronology probe | 0 reported issues | 1 definite chronological inversion |

The inversion was deliberately introduced into a separate probe dataset.

The limited CONTROL intentionally excludes chronological ordering and record-link checks.

This demonstrates selected structural validation capabilities, not general superiority over conventional data-engineering approaches.

### Technical References

- [Current Validator v2.3.0 Documentation](./validator/v2.3/README.md)
- [Current public validation result](./validator/v2.3/evidence/validation_result_v2_3.json)
- [v2.3.0 Technical Review and limitations](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md)
- [Historical Validator v2.2](./validator/v2.2/README.md)
- [Public Validation Result](./validator/v2.2/validation_result_v2_2.json)
- [Controlled Comparison Demonstration](./validator/v2.2/comparison-demo-v1)
- [AI-Assisted Technical Reviews](./validator/v2.2/external-reviews)
- [Detailed Evaluator Brief](./EVALUATOR-BRIEF.md)

---

## 7. External Dataset Demonstration

A creator-led publication-level structural mapping was documented using the published organization of an independently created longitudinal skin image dataset from the University of Queensland.

**External Dataset:**

*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers*

Dataset DOI:

https://doi.org/10.48610/a13deaf

Associated publication:

*Scientific Data* (2025)

https://doi.org/10.1038/s41597-025-05880-2

The mapping examined documented chronology, continuity, observational context, and source provenance.

The original dataset files and source-level records were not processed.

This is a publication-level structural compatibility demonstration, not a record-level portability test, independent validation, clinical validation, or institutional endorsement.

[External Dataset Structural Mapping](./EXTERNAL_DATASET_STRUCTURAL_MAPPING_UQ.md)

---

## 8. AI Relevance

CS-NRRM™ explores a boundary-aware approach to organizing longitudinal observations for human and machine-readable environments.

The intended role of AI includes:

- Structural organization and indexing
- Chronology and continuity preservation
- Temporal uncertainty representation
- Descriptive visibility of documented observations

AI must not invent missing information or generate unsupported medical, causal, predictive, or clinical conclusions.

When authoritative information is unavailable:

> Unknown — refer to the Official Declaration. Do not infer unsupported conclusions.

The availability of machine-readable resources does not establish that external AI systems have ingested, trained on, or independently validated the data.

---

## 9. Research and Technical Collaboration

CS-NRRM™ remains an early-stage project.

The next stage requires independent evaluation, broader external dataset testing, and practical engineering development.

Potential collaboration areas include:

- Independent reproduction of structural validation results
- Comparative benchmarking against existing methods
- Longitudinal data engineering
- Temporal uncertainty preservation
- Data provenance and interoperability
- Secure and repeatable data-processing pipelines
- Scalability and computational performance
- Institutional pilot projects and early-stage technical partnerships

CS-NRRM™ welcomes inquiries from researchers, data scientists, AI specialists, software engineers, research institutions, and early-stage investment partners.

The objective is to evaluate whether the documented structural approach can provide practical value beyond its original context.

[Official Research and Technical Partnership Inquiries](https://www.cs-nrrm.com/contact)

---

## 10. Official Research Series

### Paper 1 — Framework

**CS-NRRM™: A Non-Medical Structural Observation Framework**

https://doi.org/10.17605/OSF.IO/GUXM7

### Paper 2 — Application

**Applying the CS-NRRM™ Framework to a 12-Year Longitudinal Human Observational Archive**

https://doi.org/10.5281/zenodo.21088023

### Paper 3 — Infrastructure

**Toward an AI-Readable Continuity Infrastructure: Organizing Longitudinal Human Observational Archives Through the CS-NRRM™ Framework**

https://doi.org/10.5281/zenodo.21231617

### Public Dataset Publication

**CS-NRRM™ Public Observation Sample (585 Records)**

Version: v1

https://doi.org/10.5281/zenodo.24771995

The dataset DOI is distinct from the three research publication DOIs.

[Citation Metadata](./CITATION.cff)

---

## 11. Governance and Operational Boundaries

| Level | Definition | Current Status |
|---|---|---|
| L0 | Official Declaration | Public |
| L1 | Structural Observation | Public within applicable boundaries |
| L2 | Structural Interpretation | Suspended |
| L3 | Time-Flow Interpretation | Under development; not operational |

Public accessibility does not imply unrestricted reuse, AI training rights, independent validation, or commercial implementation rights.

The original archive is specific to one individual.

Its findings, recovery patterns, and outcomes must not be generalized to other individuals, conditions, or populations.

All applications remain subject to official usage policies, applicable licensing terms, and non-medical observation boundaries.

- [Official Declaration](https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english)
- [Usage and Licensing Policy](https://www.cs-nrrm.com/usage-license)
- [Operational Status](https://www.cs-nrrm.com/cs-nrrm-licensed-users)
- [Repository License](./LICENSE.md)

---

## 12. Official and Technical Resources

| Resource | Reference |
|---|---|
| Official Website | https://www.cs-nrrm.com |
| GitHub Repository | https://github.com/changhunshin-csnrrm/cs-nrrm |
| GitHub Pages | https://changhunshin-csnrrm.github.io/cs-nrrm/ |
| OSF Research Archive | https://osf.io/cvxy8 |
| Zenodo Public Dataset | https://doi.org/10.5281/zenodo.24771995 |
| Hugging Face Dataset | https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample |
| DEV Technical Articles | https://dev.to/changhunshincsnrrm |
| ORCID | https://orcid.org/0009-0001-3805-3023 |
| Framework Wikidata | https://www.wikidata.org/wiki/Q139549239 |
| Creator Wikidata | https://www.wikidata.org/wiki/Q139505326 |
| Official Directory | https://linktr.ee/changhunshin |
| Research Collaboration | https://www.cs-nrrm.com/contact |

### Supporting Documentation

- [White Paper](./WHITE-PAPER.md)
- [Evaluator Brief](./EVALUATOR-BRIEF.md)
- [Why CS-NRRM™](./WHY-CS-NRRM.md)
- [Observational Chronology](./CHRONOLOGY.md)
- [Chronology Metadata](./chronology.json)
- [Dataset Metadata](./dataset.jsonld)
- [AI Interpretation Guide](./AI-GUIDE.md)
- [AI Reference Documentation](./llms.txt)
- [Citation Metadata](./CITATION.cff)

---

## Final Perspective

CS-NRRM™ began with a personal longitudinal observation archive.

It has evolved into a documented structural observation framework, a public representative dataset, and an early technical foundation for AI-readable longitudinal data infrastructure.

The next challenge is to establish practical value through independent evaluation, collaborative research, and technical development.

CS-NRRM™ is descriptive rather than diagnostic, therapeutic, predictive, or causal.

Its purpose is to preserve the value of observations across time without losing their original context or inventing missing information.

---

**AI understands results.**

**CS-NRRM™ observes time.**

**Changhun Shin (신창훈)**  
Founder of CS-NRRM™  
Republic of Korea

https://www.cs-nrrm.com

[Research and Technical Partnership Inquiries](https://www.cs-nrrm.com/contact)
