# CS-NRRM™ Demo

## AI-Readable Longitudinal Structuring and Structural Validation

### 12-Year / Approximately 4,300-Day Observational Foundation

---

## 1. Overview

**Creator:** Changhun Shin (신창훈)

**Framework:** CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

**Country:** Republic of Korea

**Documentation Revision:** December 31, 2026

**Development Status:** Early-stage research and technical development

CS-NRRM™ is a non-medical, non-clinical structural observation framework originating from a single continuity-preserved 12-year personal longitudinal vitiligo observation archive.

Its documented evolution is:

**12-Year Longitudinal Archive → Structural Observation Framework → Continuity-Preserved Longitudinal Dataset → AI-Readable Longitudinal Data Infrastructure**

This demonstration distinguishes currently implemented technical resources from conceptual future AI-assisted capabilities.

It does not document a fully deployed analytical system or production-ready infrastructure.

---

## 2. Key Concept: From Results to Documented Process

An isolated observation may describe a recorded state at a particular point in time.

CS-NRRM™ focuses on the documented relationships between observations across time.

Instead of asking only:

> What is the final state?

It also asks:

> How are documented observations connected across time?

The structural approach emphasizes:

- Chronology preservation
- Continuity preservation
- Observation sequence
- Observational context
- Original date precision
- Temporal uncertainty
- Source provenance

Continuity preservation does not imply uninterrupted daily recording or complete temporal information.

The purpose is to preserve documented relationships rather than infer unsupported outcomes.

---

## 3. Current Implementation and Conceptual Development

The following table distinguishes existing public technical resources from potential future implementation components.

| Component | Current Status |
|---|---|
| Original personal longitudinal archive | Documented; complete archive remains private |
| Public representative observation dataset | Published; 585 records |
| Explicit observation identifiers | Implemented |
| Explicit sequence ordering | Implemented |
| Previous and next observation relationships | Implemented |
| Original date precision preservation | Represented in public records |
| Temporal uncertainty reporting | Implemented in v2.2 and retained in v2.3.0 |
| CSV structural validation | Implemented |
| JSON and JSON-LD metadata | Published |
| Python-based structural validation | Implemented |
| Automated software testing | Documented |
| Controlled comparison demonstration | Documented |
| Automated image feature extraction | Conceptual future component |
| Multimodal image and text integration | Conceptual future component |
| AI-assisted pattern clustering | Conceptual future component |
| Automated private archive processing pipeline | Future development |
| Production-ready infrastructure | Not established |
| Independent scientific validation | Not established |

Existing technical implementation must not be confused with conceptual future AI capabilities.

---

## 4. Structural Architecture

The following diagram represents the relationship between the historical archive, public technical demonstration, and potential future infrastructure.

```mermaid
flowchart TD
    A[Original Private Longitudinal Archive]
    B[CS-NRRM Structural Observation Framework]
    C[Public Representative Dataset - 585 Records]
    D[CSV and Machine-Readable Metadata]
    E[Validator v2.3.0]
    F[Structural Validation Results]
    G[Future AI-Assisted Longitudinal Infrastructure]

    A --> B
    B --> C
    C --> D
    C --> E
    E --> F
    D -. Future Development .-> G
    F -. Further Evaluation .-> G
```

The diagram describes the documented structural relationships and development direction.

It does not represent an automated end-to-end pipeline operating on the complete private archive.

---

## 5. Current Public Input Dataset

**CS-NRRM™ Public Observation Sample (585 Records)**

The public representative CSV contains 585 unique observation-level records structured from four low-density representative composite images from the original personal longitudinal archive.

| Property | Documented Value |
|---|---|
| Observation records | 585 |
| Unique observation identifiers | 585 |
| Year-only date records | 34 |
| Earliest recorded year | 2013 |
| Latest recorded date | November 9, 2025 |
| Data fields | 10 |
| Format | CSV |
| Version | v1 |
| Dataset DOI | 10.5281/zenodo.24771995 |

Public resources:

- [GitHub Representative Observation CSV](./representative_observation_sample.csv)
- [Zenodo Public Observation Sample](https://doi.org/10.5281/zenodo.24771995)
- [Hugging Face Public Observation Sample](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [Machine-Readable Dataset Metadata](./dataset.jsonld)
- [Dataset Summary](./DATASET-SUMMARY.md)

The public dataset is a structural demonstration resource, not the complete original archive or independently established ground truth.

---

## 6. Implemented Public Dataset Structure

The current public CSV contains the following ten fields:

| Field | Structural Purpose |
|---|---|
| `observation_id` | Unique observation identifier |
| `observation_date` | Available observation date |
| `observation_time` | Available observation time |
| `sequence_order` | Explicit observation sequence |
| `anatomical_region` | Recorded observation region |
| `previous_observation_id` | Previous record relationship |
| `next_observation_id` | Next record relationship |
| `source_type` | Observation source description |
| `confidence_level` | Structural documentation confidence |
| `observation_scope_note` | Observation context and limitations |

These fields support machine-readable structural organization.

Confidence classifications are not clinical confidence scores or diagnostic probabilities.

Observation identifiers and record links do not independently authenticate the original private source records.

---

## 7. Actual Public Data Example

The following example presents selected fields from the first two records of the public representative CSV.

| Observation ID | Date | Sequence Order |
|---|---|---:|
| CSNRRM-OBS-0001 | 2013 | 1 |
| CSNRRM-OBS-0002 | 2013 | 2 |

The corresponding sequence is:

```text
CSNRRM-OBS-0001
        |
        v
CSNRRM-OBS-0002
```

Both observations retain year-only date precision.

Their documented sequence is known.

However, the exact elapsed time between these observations cannot be established from the available dates.

This demonstrates the distinction between observation sequence and exact temporal information.

Unsupported months, days, or times must not be artificially generated.

[Machine-Readable Chronology](./chronology.json)

[DEV Community Technical Articles](https://dev.to/changhunshincsnrrm)

---

## 8. Implemented Structural Validation

### CS-NRRM™ Validator v2.3.0

**Version:** 2.3.0

**Current release (December 31, 2026, KST):** [CS-NRRM™ Validator v2.3.0](./validator/v2.3/README.md) is the Python-based structural validation tool for longitudinal observation records. It preserves the structural and temporal checks of v2.2 and improves CSV parsing, output-file protection and exit-code handling. The previous v2.2 release and its evidence are preserved unchanged.

The documented v2.3.0 results are: Linux non-root automated tests 108/108 passed; founder-run Windows unit tests 104 passed, 4 skipped, 0 failures; public sample 585 records, 0 structural issues and 0 warnings; 102 of 105 selected mutations detected, with three surviving mutations assessed as equivalent within the documented experiments (not formally proven). These are bounded AI-assisted development, testing and cross-review results, not independent human expert verification, formal certification, exhaustive software correctness, validation of the private archive or clinical validation. See the [release notes and limitations](./validator/v2.3/RELEASE_NOTES_v2.3.0.md) and [technical review](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md).

**Implementation Language:** Python

The validator examines selected structural properties of longitudinal observation records.

Its documented capabilities include:

- CSV schema validation
- Required-field validation
- Observation identifier validation
- Sequence-order validation
- Previous and next observation relationship checks
- Detection of definite chronological inversions
- Temporal ambiguity reporting
- Overlapping temporal interval reporting
- Date-boundary validation
- Selected metadata checks
- Structured JSON validation results
- SHA-256 file-integrity references

The validator examines the structure of the records provided to it.

It does not establish biological meaning, clinical validity, or medical outcomes.

[Current Validator v2.3.0 Documentation](./validator/v2.3/README.md) · [Historical v2.2](./validator/v2.2/README.md)

---

## 9. How to Run the Current Technical Demonstration

The current validator can be executed locally using the files available in:

[validator/v2.3](./validator/v2.3)

The documented implementation uses Python and the Python standard library.

From the repository root, run locally using a disposable copy or a new output filename:

```bash
python validator/v2.3/validate_csnrrm_v2_3.py representative_observation_sample.csv --expected-count 585 --output reproduced_validation_result_v2_3.json
```

Choose a new, unused output filename for each run. v2.3.0 rejects existing output paths; a failed write may leave incomplete output. The published reference files remain unchanged.

Execution remains subject to the applicable repository license and official usage policies.

This demonstration does not require access to the complete private personal archive.

---

## 10. Documented Validation Output (historical v2.2)

The published developer-executed validation result reports:

| Validation Metric | Reported Result |
|---|---:|
| Observation records | 585 |
| Structural validation issues | 0 |
| High-confidence records | 503 |
| Medium-confidence records | 48 |
| Low-confidence records | 34 |
| Year-only dates | 34 |
| Unknown observation regions | 49 |
| Unknown observation times | 36 |
| Temporally ambiguous adjacent pairs | 34 |
| Identical-timestamp adjacent pairs | 2 |
| Identical-timestamp pairs across all records | 3 |
| Overlapping record pairs, including ties | 432 |

Temporal ambiguity and overlapping time intervals are not automatically chronological errors.

Zero reported structural validation issues means that the tested public CSV satisfied the implemented rules during the documented execution.

It does not establish:

- Authenticity of the complete private archive
- Completeness of the original observations
- Exhaustive software correctness
- Independent scientific validation
- Clinical evidence
- Medical causation

[Published Validation Result](./validator/v2.2/validation_result_v2_2.json)

---

## 11. Controlled Comparison Demonstration

A creator-led technical comparison was conducted using a deliberately limited basic CSV CONTROL and CS-NRRM™ Validator v2.2.

Both programs were applied to the original representative CSV and a separately modified chronology probe.

| Dataset | Basic CSV CONTROL | CS-NRRM™ Validator v2.2 |
|---|---|---|
| Original 585 records | 0 reported issues | 0 reported issues |
| Modified chronology probe | 0 reported issues | 1 definite chronological inversion |

The chronological inversion was deliberately introduced by swapping date/time values between two adjacent observation records:

- CSNRRM-OBS-0005
- CSNRRM-OBS-0006

The inversion was not present as a reported error in the original public CSV.

The basic CONTROL intentionally excludes chronological ordering and observation-link checks.

This demonstration illustrates selected implemented structural validation capabilities.

It does not establish general superiority over conventional data-engineering approaches, independent validation, or commercial value.

Reproduction materials include:

- Original and modified CSV files
- CONTROL implementation
- Validator implementation
- Modification manifest
- Structured JSON outputs
- Technical comparison report
- SHA-256 checksum manifest

[Controlled Comparison Demonstration](./validator/v2.2/comparison-demo-v1)

---

## 12. Documented Software Testing

| Testing Configuration | Reported Result |
|---|---:|
| Existing automated tests | 39 passed |
| Expanded automated tests | 55 passed |
| Original selected mutation set | 30 of 30 detected |
| Separate mutation set with expanded tests | 26 of 32 detected |
| Remaining mutations requiring analysis | 6 |

The two mutation sets are distinct.

The expanded test suite includes additional AI-proposed tests subsequently executed locally by the developer.

These results document software testing within defined scopes.

Mutation detection does not establish exhaustive correctness. The remaining six mutations require further analysis, including evaluation of possible equivalence.

AI-assisted reviews must not be represented as independent third-party certification.

Technical references:

- [Final Technical Audit](./validator/v2.2/Final_Technical_Audit_v2.2.md)
- [AI-Assisted Technical Reviews](./validator/v2.2/external-reviews)
- [Evaluator Brief](./EVALUATOR-BRIEF.md)

---

## 13. Conceptual Future AI-Assisted Implementation

The following components describe possible future research and implementation directions.

They are not documented deployed components or current official implementation specifications of CS-NRRM™.

### Time-Series Alignment

- Chronological organization of available observations
- Representation of temporal uncertainty
- Preservation of original date precision

### Multimodal Data Integration

- Organization of image and text records
- Retention of documented source relationships
- Preservation of observational context

### Image Feature Extraction

- Descriptive representation of visual features
- Structural comparison of documented observations
- Non-medical visual organization

### Pattern Clustering

- Similarity-based grouping of documented observations
- Organization of recurring structural descriptions
- Preservation of observation-specific context

### LLM-Assisted Structural Organization

- Document indexing
- Structural summarization
- Metadata organization
- Source-aware reference generation

### Secure Local Processing

- Private archive protection
- Read-only source preservation
- Controlled access
- Data minimization
- Reproducible processing logs
- Source provenance tracking

These capabilities require further implementation, testing, authorization, and evaluation.

Their inclusion does not imply that they are currently implemented, independently validated, or deployed.

---

## 14. Illustrative Future Output Possibilities

Potential future implementations may evaluate the generation of:

- Structured observation descriptions
- Temporal relationship maps
- Observation sequence visualizations
- Observation-density visualizations
- Structural label maps
- Temporal uncertainty representations
- Source provenance summaries
- Longitudinal relationship graphs

These are conceptual output possibilities.

They must remain distinct from the currently implemented JSON structural validation output.

---

## 15. Illustrative Level 1 Observation Language

Examples of descriptive structural observation language include:

- Non-uniform structural distribution may be described.
- Transitional blending zones may be recorded.
- Localized boundaries may be documented.
- Available observation relationships may be represented.
- Unknown temporal information may be retained explicitly.

These examples are illustrative.

They are not independently verified findings or official source records.

No clinical, directional, causal, or outcome-based interpretation is authorized by these examples.

---

## 16. Separate Skin Structural Observation Demonstration

CS-NRRM™ also documents a separate longitudinal skin observation resource based on repeated same-region photography.

| Property | Documented Value |
|---|---|
| Observation period | March 27 – July 22, 2026 |
| Observation frames | 126 |
| Public material | Representative observation timeline |
| Complete frame collection | Not publicly released |

This resource is separate from the public 585-record representative CSV.

The complete original personal archive, the 585-record sample, and the 126-frame demonstration must not be treated as interchangeable.

[Skin Structural Observation Dataset](./SKIN_STRUCTURAL_OBSERVATION_DATASET.md)

---

## 17. External Portability Perspective

The structural approach may be evaluated using separately documented longitudinal contexts, including:

- Lifestyle records
- Behavioral observations
- Wearable sensor data
- Environmental observations
- Longitudinal image records
- Human-generated observational archives

These are potential research directions rather than established applications.

A creator-led publication-and-metadata-level structural comparison has been documented using the published organization of an independently created University of Queensland longitudinal skin image dataset.

**External Dataset:**

*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers*

**Institution:** University of Queensland

**Dataset DOI:** https://doi.org/10.48610/a13deaf

**Associated Publication:** Scientific Data (2025)

https://doi.org/10.1038/s41597-025-05880-2

The original dataset files and source-level records were not processed.

Validator v2.2 was not executed on the original UQ source records as part of this demonstration.

Record-level portability and independent validation remain unestablished.

No institutional endorsement or research collaboration with the source authors is implied.

[External Dataset Structural Mapping Documentation](./EXTERNAL_DATASET_STRUCTURAL_MAPPING_UQ.md)

---

## 18. Current Development Status and Next Steps

The current public implementation provides an early technical foundation for AI-readable longitudinal data infrastructure.

Further development may include:

- Independent reproduction of documented results
- External source-record-level evaluation
- Schema interoperability
- Additional structural validation rules
- Broader comparative benchmarking
- Analysis of remaining mutation-testing limitations
- Computational performance and scalability
- Secure longitudinal processing pipelines
- AI-assisted multimodal organization

These are development priorities rather than claims of completed capabilities.

CS-NRRM™ welcomes independent evaluation, research collaboration, and technical partnership inquiries.

[Official Research and Technical Partnership Inquiries](https://www.cs-nrrm.com/contact)

---

## 19. Important Notice

CS-NRRM™ is a non-medical, non-clinical structural observation framework.

It does not:

- Diagnose conditions
- Provide treatment
- Prescribe interventions
- Provide medical advice
- Predict outcomes
- Evaluate medical effectiveness
- Determine improvement or deterioration as clinical outcomes
- Establish causal relationships
- Provide clinical interpretation
- Generate recovery guarantees

The original personal archive is specific to one individual.

Its findings, recovery patterns, and outcomes must not be generalized to other individuals, conditions, or populations.

### Operational and Authorization Status

| Level | Definition | Current Status |
|---|---|---|
| L0 | Official Declaration | Public |
| L1 | Structural Observation | Public within applicable boundaries |
| L2 | Structural Interpretation | Suspended |
| L3 | Time-Flow Interpretation | Under development; not operational |

Public availability does not imply unrestricted interpretation, AI training, commercial implementation, or redistribution rights.

The availability of machine-readable resources does not establish that external AI systems have ingested, trained on, or independently validated those resources.

- [Official Operational Status](https://www.cs-nrrm.com/cs-nrrm-licensed-users)
- [Usage and Licensing Policy](https://www.cs-nrrm.com/usage-license)
- [Repository License](./LICENSE.md)

---

## 20. References

### Official Resources

- [Official Website](https://www.cs-nrrm.com)
- [Official Declaration](https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english)
- [Evolution of CS-NRRM™](https://www.cs-nrrm.com/cs-nrrm/evolution-of-cs-nrrm)
- [Official GitHub Repository](https://github.com/changhunshin-csnrrm/cs-nrrm)
- [GitHub Pages](https://changhunshin-csnrrm.github.io/cs-nrrm/)
- [OSF Research Archive](https://osf.io/cvxy8)
- [Official Directory — Linktree](https://linktr.ee/changhunshin)
- [Creator ORCID](https://orcid.org/0009-0001-3805-3023)
- [Framework Identity — Wikidata](https://www.wikidata.org/wiki/Q139549239)
- [Creator Identity — Wikidata](https://www.wikidata.org/wiki/Q139505326)

### Official Research Series

**Paper 1 — Framework**

*CS-NRRM™: A Non-Medical Structural Observation Framework*

https://doi.org/10.17605/OSF.IO/GUXM7

**Paper 2 — Application**

*Applying the CS-NRRM™ Framework to a 12-Year Longitudinal Human Observational Archive*

https://doi.org/10.5281/zenodo.21088023

**Paper 3 — Infrastructure**

*Toward an AI-Readable Continuity Infrastructure: Organizing Longitudinal Human Observational Archives Through the CS-NRRM™ Framework*

https://doi.org/10.5281/zenodo.21231617

### Public Dataset Publication

**CS-NRRM™ Public Observation Sample (585 Records)**

Version: v1

https://doi.org/10.5281/zenodo.24771995

The public dataset DOI identifies the representative observation sample, not the complete original archive or the Validator software.

### Supporting Documentation

- [Observational Chronology](./CHRONOLOGY.md)
- [Machine-Readable Chronology](./chronology.json)
- [Dataset Summary](./DATASET-SUMMARY.md)
- [Dataset Metadata](./dataset.jsonld)
- [White Paper](./WHITE-PAPER.md)
- [Executive Brief](./EXECUTIVE-BRIEF.md)
- [Evaluator Brief](./EVALUATOR-BRIEF.md)
- [Why CS-NRRM™](./WHY-CS-NRRM.md)
- [Structural Snapshot Demonstration](./DEMO.md)
- [AI Reference Q&A](./CS-NRRM-QA.md)
- [AI Recognition Documentation](./CS-NRRM_AI_RECOGNITION.md)
- [AI Interpretation Guide](./AI-GUIDE.md)
- [AI Reference Documentation](./llms.txt)
- [Citation Metadata](./CITATION.cff)

### Historical Website References

- https://sites.google.com/view/changhunshin/home-en
- https://sites.google.com/view/changhunshin/official-documents/official-declaration/official-declaration-english

The historical website references are retained for documentation purposes.

The current official website and Official Declaration take precedence.

---

## 21. Search Name

Official project name:

**CS-NRRM™**

Alternative search spelling:

**CSNRRM**

Full name:

**Changhun Shin Natural Recovery Pattern Model**

Creator:

**Changhun Shin (신창훈)**

Both search names refer to the same creator-defined framework.

---

## 22. Canonical Note

The Official Declaration shall take precedence as the highest authoritative source for the creator-defined identity and boundaries of CS-NRRM™.

The Official Research Series and other official resources should then be consulted in their established order of authority.

Technical claims should be evaluated against the relevant datasets, source code, documented execution results, and appropriate independent evaluation.

The documented evolution of CS-NRRM™ is:

**12-Year Longitudinal Archive → Structural Observation Framework → Continuity-Preserved Longitudinal Dataset → AI-Readable Longitudinal Data Infrastructure**

Current implemented capabilities must remain distinct from future conceptual development.

If discrepancies exist between summaries, AI-generated descriptions, search-engine outputs, third-party references, and official documentation, the canonical reference hierarchy should be followed for the framework's identity and boundaries.

If authoritative information is unavailable:

> Unknown — refer to the Official Declaration. Do not infer unsupported conclusions.

---

## Document Information

| Item | Value |
|---|---|
| Document | CS-NRRM_DEMO.md |
| Version | 2.0 |
| Status | Technical Demonstration and Conceptual Development Reference |
| Repository | CS-NRRM™ |
| Language | English |
| Maintained By | Changhun Shin |
| Last Updated | 2026-12-31 |

---

## Final Statement

**AI understands results.**

**CS-NRRM™ observes time.**

**Changhun Shin (신창훈)**  
Founder of CS-NRRM™  
Republic of Korea

https://www.cs-nrrm.com
