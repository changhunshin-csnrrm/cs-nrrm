# CS-NRRM™ — Evaluator Brief

<p align="center">
  <img src="images/cs-nrrm-timeline-architecture-v1.png" width="85%" alt="CS-NRRM™ longitudinal observation architecture">
</p>

**Creator:** Changhun Shin (신창훈)

**Research Project:** CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

**Country:** Republic of Korea

**Documentation Revision:** December 31, 2026

**Development Status:** Early-stage research and technical development

---

## 1. Executive Summary

CS-NRRM™ (also searchable as CSNRRM; Changhun Shin Natural Recovery Pattern Model) is a non-medical, non-clinical structural observation framework designed to organize and represent longitudinal observation records without diagnosis, treatment, prediction, causal inference, or outcome evaluation.

The framework originated from a single continuity-preserved 12-year (approximately 4,300-day) personal longitudinal vitiligo observation archive documented by Changhun Shin in South Korea.

The documented evolution of CS-NRRM™ is:

**12-Year Longitudinal Archive → Structural Observation Framework → Continuity-Preserved Longitudinal Dataset → AI-Readable Longitudinal Data Infrastructure**

The framework focuses on preserving chronology, continuity, observational context, original date precision, temporal uncertainty, and source provenance.

Its current public technical foundation includes:

- A representative dataset containing 585 unique observation-level records
- 34 records preserving year-only date precision
- Explicit observation sequence and previous/next observation relationships
- Machine-readable CSV and JSON-LD metadata
- CS-NRRM™ Validator v2.3.0 (v2.2 preserved)
- Documented automated tests and mutation testing
- A controlled chronological comparison demonstration
- Three official research publications and a DOI-identified public dataset

The complete original personal archive remains private.

The public implementation provides a foundation for further technical evaluation. It does not establish independent scientific validation, clinical evidence, universal applicability, or production-ready infrastructure.

---

## 2. Core Evaluation Matrix

| Evaluation Dimension | Documented Technical Foundation | Evaluation Resource |
|---|---|---|
| Historical Foundation | Single-subject 12-year longitudinal archive | [CHRONOLOGY.md](./CHRONOLOGY.md) |
| Continuity Architecture | Chronology and observation relationships | [chronology.json](./chronology.json) |
| Public Dataset | 585 unique observation-level records | [Representative CSV](./representative_observation_sample.csv) |
| Temporal Uncertainty | 34 year-only dates preserved without artificial date imputation | Public CSV and Validator |
| Machine Readability | Schema.org Dataset and DefinedTerm metadata | [dataset.jsonld](./dataset.jsonld) |
| Structural Validation | Python-based Validator v2.3.0 | [Validator Documentation](./validator/v2.3/README.md) |
| Technical Testing | Documented automated and mutation tests | [v2.3.0 Technical Review](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md); [historical v2.2 audit](./validator/v2.2/Final_Technical_Audit_v2.2.md) |
| Comparative Evaluation | Deliberately introduced chronological inversion | [Comparison Demo](./validator/v2.2/comparison-demo-v1) |
| AI Compatibility | Machine-readable organization and explicit interpretation constraints | [AI-GUIDE.md](./AI-GUIDE.md) |
| Boundary Control | Non-medical and non-clinical framework definition | [WHITE-PAPER.md](./WHITE-PAPER.md) |
| Identity Linkage | Framework and creator identifiers | Wikidata and ORCID |
| Research Citation | Three research publications and a separate public dataset DOI | [CITATION.cff](./CITATION.cff) |
| External Applicability | Initial publication-level structural mapping | [UQ Mapping Documentation](./EXTERNAL_DATASET_STRUCTURAL_MAPPING_UQ.md) |

The evaluation resources identify documented materials available for inspection.

Their availability does not imply independent verification, institutional endorsement, or established technical superiority.

---

## 3. Structural & Machine-Readable Specifications

CS-NRRM™ describes a continuity-preserving structural observation architecture for longitudinal records.

### 3.1 Core Data Pipeline

```mermaid
flowchart TD
    A["INPUT LAYER<br/>Longitudinal archive<br/>Visual records<br/>Timeline and contextual records"]
    B["PROCESSING LAYER<br/>Chronology preservation<br/>Reference timepoints<br/>Observation density<br/>Temporal uncertainty<br/>Sequential relationships"]
    C["OUTPUT LAYER<br/>Structured observation records<br/>Machine-readable representations<br/>Structural validation reports"]
    D["INTERPRETATION BOUNDARY<br/>No diagnosis<br/>No treatment<br/>No prediction<br/>No causal or clinical interpretation"]

    A --> B
    B --> C
    C --> D
```

#### Technical Architecture Note

The pipeline describes the conceptual structural organization of CS-NRRM™.

Its purpose is to organize available longitudinal observations into machine-readable representations without introducing unsupported interpretations.

The current public implementation includes representative CSV records, structured metadata, chronology specifications, and a Python-based structural validation tool.

The conceptual pipeline is not a fully automated or commercially operational production system.

The resulting output is not a medical conclusion about recovery.

It is a structured representation of observation across time.

### 3.2 Chronological Architecture — Eight Phases

The following descriptive phase identifiers are defined in `chronology.json`:

1. `initial_observation`
2. `archive_beginning`
3. `observation_expansion`
4. `continued_observation`
5. `long_term_recording`
6. `continuity_preservation`
7. `late_period_observation`
8. `current_recorded_state`

These phases describe the structural organization of the original archive.

They are not medical stages, clinical classifications, or universal recovery patterns.

Continuity preservation does not imply uninterrupted daily recording or complete temporal information.

### 3.3 File System & Schema Specifications

| File | Purpose |
|---|---|
| [dataset.jsonld](./dataset.jsonld) | Schema.org dataset metadata and public sample identity |
| [schema/cs-nrrm-definedterm.jsonld](./schema/cs-nrrm-definedterm.jsonld) | Framework terminology and boundaries |
| [chronology.json](./chronology.json) | Chronology structure and continuity references |
| [representative_observation_sample.csv](./representative_observation_sample.csv) | Public representative observation records |
| [llms.txt](./llms.txt) | AI reference documentation |
| [CITATION.cff](./CITATION.cff) | Research and software citation metadata |
| [WHITE-PAPER.md](./WHITE-PAPER.md) | Framework architecture, technical evidence, and limitations |
| [WHY-CS-NRRM.md](./WHY-CS-NRRM.md) | Origin, motivation, and documented evolution |
| [validator/v2.3](./validator/v2.3) | Current structural validation implementation and reproducibility evidence |
| [validator/v2.2](./validator/v2.2) | Previous structural validation implementation and historical evidence |

---

## 4. Public Representative Observation Dataset

**CS-NRRM™ Public Observation Sample (585 Records)**

The public representative observation sample contains 585 unique observation-level records structured from four low-density representative composite images from the original 12-year personal longitudinal archive.

### 4.1 Dataset Specifications

| Property | Documented Value |
|---|---|
| Record count | 585 |
| Year-only date records | 34 |
| Data fields | 10 |
| Earliest recorded year | 2013 |
| Latest recorded date | November 9, 2025 |
| Format | CSV |
| Version | v1 |
| Original archive scope | Single subject |
| Complete original archive | Private |

The public sample preserves available observation sequence, original date precision, and temporal uncertainty without artificial date imputation.

### 4.2 Temporal Uncertainty Example

| Observation ID | Observation Date |
|---|---|
| CSNRRM-OBS-0001 | 2013 |
| CSNRRM-OBS-0002 | 2013 |

These records have distinct identifiers and an explicit observation sequence.

However, their year-only dates do not establish an exact elapsed time between the observations.

The framework distinguishes:

- Documented sequence
- Available temporal precision
- Temporal ambiguity
- Definite chronological inversion

Missing date components are not artificially completed.

Temporal ambiguity is not automatically treated as an ordering error.

### 4.3 Public Dataset Access

- [GitHub CSV](./representative_observation_sample.csv)
- [Zenodo — Public Observation Sample](https://doi.org/10.5281/zenodo.24771995)
- [Hugging Face — Public Observation Sample](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [Machine-Readable Dataset Metadata](./dataset.jsonld)

**Dataset DOI:** 10.5281/zenodo.24771995

The public representative sample is distinct from the complete private longitudinal archive.

It does not constitute independently validated ground truth, clinical evidence, or population-level evidence.

---

## 5. Structural Validation and Technical Evidence

**Current release:** [Validator v2.3.0](./validator/v2.3/README.md), published December 31, 2026 (KST). The release improves malformed CSV handling, output-file protection and exit-code handling while preserving the existing structural and temporal validation logic. Linux tests passed 108/108 in non-root runs; the founder's Windows run passed 104 of 108 tests with four expected platform-specific skips and no failures. The 585-record public CSV produced zero structural issues and warnings; 102 of 105 selected mutants were detected, with three judged equivalent within the documented experiments (not formally proven). These results are limited to the documented test scope. Claude developed and tested the changes; ChatGPT cross-reviewed and reproduced tests. This is not independent human expert verification, formal certification, exhaustive software verification, or clinical validation. [Technical review](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md). The following v2.2 results remain historical.

### 5.1 CS-NRRM™ Validator v2.2 (historical evaluation)

**Software version:** 2.2.0

**Implementation language:** Python

CS-NRRM™ Validator v2.2 examines selected structural properties of longitudinal observation records.

Its documented capabilities include:

- CSV schema and required-field validation
- Observation identifier and sequence validation
- Previous and next observation relationship checks
- Detection of definite chronological inversions
- Temporal ambiguity reporting
- Overlapping temporal interval reporting
- Date-boundary validation
- Selected record metadata checks
- Structured JSON validation results
- SHA-256 file-integrity references

### 5.2 Documented Validation Results

The following results are recorded in the developer-executed validation output for the public representative CSV.

| Metric | Reported Result |
|---|---:|
| Observation records | 585 |
| Structural validation issues | 0 |
| Year-only dates | 34 |
| Unknown observation regions | 49 |
| Unknown observation times | 36 |
| Temporally ambiguous adjacent pairs | 34 |
| Identical-timestamp adjacent pairs | 2 |
| Identical-timestamp pairs across all records | 3 |
| Overlapping record pairs, including ties | 432 |

Source:

[validation_result_v2_2.json](./validator/v2.2/validation_result_v2_2.json)

Zero reported structural issues indicates that the public representative CSV satisfied the implemented validation rules during the documented execution.

Row-derived identifiers and sequential links do not independently establish continuity, completeness, or authenticity of the original private archive.

Temporal overlap and uncertainty measurements are not automatically validation errors.

### 5.3 Automated Tests

| Test Configuration | Documented Result |
|---|---:|
| Existing automated test suite | 39 passed |
| Expanded automated test suite | 55 passed |
| Additional AI-proposed tests | 16 |

The expanded test suite incorporates additional tests proposed through a Claude-assisted technical review and subsequently executed locally on Windows.

The results are developer-executed technical evidence.

They are not independent third-party certification.

### 5.4 Mutation Testing

Two separately defined mutation sets are documented.

| Mutation Set | Detected | Survived |
|---|---:|---:|
| Original selected mutation set | 30 of 30 | 0 |
| Separate 32-mutation set, existing tests | 10 of 32 | 22 |
| Separate 32-mutation set, expanded tests | 26 of 32 | 6 |

The expanded test suite improved detection within the separate 32-mutation set.

Six mutations remained undetected.

Their equivalence has not been established and requires further examination.

Mutation detection depends on the selected mutation definitions and test runner. In the separate 32-mutation review, the nonzero-exit detection criterion may also include abnormal test termination.

These results do not establish exhaustive software correctness.

References:

- [Validator Technical Documentation](./validator/v2.2/README.md)
- [Claude-Assisted Technical Review and Windows Reproduction](./validator/v2.2/external-reviews/claude-2026-11-24)
- [Grok-Assisted Technical Review](./validator/v2.2/external-reviews/grok-2026-11-24)

AI-generated reviews and reported execution results must be distinguished from locally executed tests and independently authenticated evidence.

### 5.5 Controlled Comparison Demonstration

A creator-led comparison demonstration evaluated a deliberately limited basic CSV CONTROL and CS-NRRM™ Validator v2.2.

Both programs were tested using the same 585 public representative observation records.

A separate chronology probe was created by swapping date/time values between two adjacent records.

| Dataset | Basic CSV CONTROL | CS-NRRM™ Validator v2.2 |
|---|---|---|
| Original 585 records | 0 reported issues | 0 reported issues |
| Modified chronology probe | 0 reported issues | 1 definite chronological inversion |

The basic CONTROL intentionally does not check chronological ordering or observation links.

The inversion was deliberately introduced into a separate probe file.

It was not discovered in the original representative CSV.

This demonstration illustrates selected implemented structural validation capabilities.

It does not establish superiority over conventional data-engineering approaches, independent validation, clinical validity, or commercial value.

[Controlled Comparison Demonstration and Reproduction Materials](./validator/v2.2/comparison-demo-v1)

### 5.6 Reproduction Resources

Evaluators may inspect the published source code, representative data, test definitions, execution records, and technical reports under the applicable licensing terms.

Documented test command:

```bash
python -m unittest -v test_validate_csnrrm_v2_2 test_v2_1_mutation_gaps audit_new_tests audit_bug_repro
```

Documented representative dataset validation command:

```bash
python validate_csnrrm_v2_2.py representative_observation_sample.csv --expected-count 585 --output validation_result_v2_2.json
```

Run these commands from a separate working copy of the Validator v2.2 directory to avoid modifying preserved evidence files.

The documented environment used Python 3.13.17 on Windows.

The validator uses the Python standard library.

Technical resources:

- [Validator v2.3.0 Source Code (current)](./validator/v2.3/validate_csnrrm_v2_3.py)
- [Historical Validator v2.2 Source Code](./validator/v2.2/validate_csnrrm_v2_2.py)
- [Validator Documentation](./validator/v2.2/README.md)
- [Final Technical Audit](./validator/v2.2/Final_Technical_Audit_v2.2.md)
- [Public Validation Result](./validator/v2.2/validation_result_v2_2.json)
- [Comparison Demonstration](./validator/v2.2/comparison-demo-v1)
- [AI-Assisted Technical Reviews](./validator/v2.2/external-reviews)

### How to assess the independent sample check

Compare the [published script and output](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/10) with the [pinned CSV](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample/resolve/053c7a29815f3000b20aa0ae18f97fb692a7e1ba/representative_observation_sample.csv). @nootxlm checked the sample with a separate script. The [founder’s AI-assisted reproduction](https://discuss.huggingface.co/t/how-do-we-preserve-temporal-uncertainty-in-longitudinal-datasets/193259/9) used unchanged Validator v2.2.0 on two synthetic cases. Count the former as evidence of sample consistency only. Neither exercise certifies the validator. [Methods and results](validator/v2.2/external-reviews/nootxlm-2026-12-12/README.md).

---

## 6. External Dataset Demonstration

To examine potential applicability beyond the original single-subject archive, the CS-NRRM™ structural approach was compared at the publication-and-metadata level with the documented structure of an independently created longitudinal skin image dataset from the University of Queensland.

### External Dataset

*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers*

**Institution:** University of Queensland

**Dataset DOI:** https://doi.org/10.48610/a13deaf

**Associated Publication:** Scientific Data (2025)

https://doi.org/10.1038/s41597-025-05880-2

### Evaluation Scope

The assessment examined documented structural relationships involving:

- Repeated observations
- Chronological ordering
- Observation-target continuity
- Observational context
- Source provenance

The original dataset files, complete CSV metadata, and source-level longitudinal records were not processed in this demonstration.

### Evaluation Significance

The assessment provides an initial publication-level structural mapping.

It is not a record-level portability test, independent validation of CS-NRRM™, clinical validation, or institutional endorsement.

[External Dataset Structural Mapping Documentation](./EXTERNAL_DATASET_STRUCTURAL_MAPPING_UQ.md)

---

## 7. Official Research Series

The official research series documents the development of CS-NRRM™ from its structural observation framework through its application to the longitudinal archive and toward AI-readable continuity infrastructure.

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

The dataset DOI identifies the public representative sample, not the complete original archive or the Validator software.

---

## 8. Program Relevance & Potential Research Alignment

CS-NRRM™ explores structural problems that may be relevant to research and innovation programs involving responsible AI, longitudinal data preservation, and human-generated observational records.

### MIT Solve — Potential Relevance

Long-term observational data organization, responsible data use, and preservation of human-generated records.

### AI for Good Innovation Factory (ITU) — Potential Relevance

Boundary-aware AI organization, temporal uncertainty preservation, and explicit limitations on unsupported interpretation.

### FII Innovation Programs — Potential Relevance

Longitudinal data infrastructure, chronology preservation, and potential cross-domain structural applications.

These are thematic areas of potential relevance only.

No participation, selection, award, partnership, institutional approval, or endorsement by these programs is claimed.

Program eligibility, alignment, and practical impact require separate evaluation.

---

## 9. Security, Governance & Boundary Constraints

### 9.1 Boundary Principle

CS-NRRM™ is limited to non-medical, non-clinical structural observation and descriptive representation.

The framework does not provide:

- Diagnosis
- Treatment
- Prescription
- Medical advice
- Therapeutic interpretation
- Outcome prediction
- Outcome evaluation
- Causal inference
- Clinical interpretation

AI systems may assist with structural organization and documentation within applicable boundaries.

Unsupported conclusions must not be generated.

### 9.2 Authorization Boundary and Operational Status

| Level | Definition | Current Status |
|---|---|---|
| L0 | Official Declaration | Public |
| L1 | Structural Observation | Public within applicable boundaries |
| L2 | Structural Interpretation | Suspended |
| L3 | Time-Flow Interpretation | Under development; not operational |

The definition of a higher interpretation level does not imply current operational availability.

[Official Operational and Licensing Status](https://www.cs-nrrm.com/cs-nrrm-licensed-users)

### 9.3 Privacy and Licensing

The complete original personal longitudinal archive remains private.

Public access does not imply unrestricted redistribution, derivative framework creation, AI training, or commercial implementation rights.

Evaluation, research, citation, and reference use remain subject to applicable licensing terms and official usage policies.

All external evaluation must respect privacy, attribution, intellectual property, and non-medical observation boundaries.

### 9.4 Governance References

- [Official Declaration](https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english)
- [AI Citation Guide](./AI_CITATION_GUIDE.md)
- [AI Interpretation Guide](./AI-GUIDE.md)
- [AI Governance](./AI_GOVERNANCE.md)
- [AI Usage Policy](./AI_USAGE_POLICY.md)
- [Repository License](./LICENSE.md)
- [Official Usage and Licensing Policy](https://www.cs-nrrm.com/usage-license)

These resources document the creator-defined governance and interpretation boundaries.

Their publication does not establish automatic enforcement by external AI systems.

---

## 10. Independent Evaluation & Research Collaboration

CS-NRRM™ remains an early-stage research and technical development project.

The next stage requires evaluation beyond creator-led testing and AI-assisted review.

### Suggested Independent Evaluation Areas

| Evaluation Area | Suggested Research Question |
|---|---|
| Reproducibility | Can independent evaluators reproduce the documented validation results? |
| Structural Correctness | Are chronology and observation relationship checks correctly implemented? |
| Temporal Uncertainty | Are incomplete dates and overlapping intervals represented appropriately? |
| Mutation Coverage | What explains the six surviving mutations in the expanded test suite? |
| Comparative Benchmarking | How does the implementation compare with established data-validation approaches? |
| External Portability | Can the structural approach be applied to independently documented longitudinal records? |
| Scalability | How does validation performance change as record counts increase? |
| Interoperability | How can the approach interact with existing data models and standards? |
| Privacy and Provenance | How can sensitive longitudinal records be processed securely while retaining traceability? |

### Research and Technical Development Needs

- Independent reproduction of technical results
- Broader mutation and regression testing
- External source-record-level dataset evaluation
- Comparison with existing data-engineering methods
- Computational performance and scalability assessment
- Secure longitudinal data-processing pipelines
- Interoperability and practical infrastructure development

### Collaboration Opportunities

CS-NRRM™ welcomes inquiries from:

- Researchers
- Data scientists
- AI specialists
- Software engineers
- Research institutions
- Early-stage technical and investment partners

Potential collaboration should focus on evaluating whether the documented structural observation approach provides practical value beyond its original context.

All collaboration remains subject to applicable privacy, research ethics, intellectual property, licensing, and non-medical observation boundaries.

[Official Research and Technical Partnership Inquiries](https://www.cs-nrrm.com/contact)

---

## 11. Authoritative Reference Directory

| Resource | Reference |
|---|---|
| Official Website | https://www.cs-nrrm.com |
| Official Declaration | https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english |
| Framework Evolution | https://www.cs-nrrm.com/cs-nrrm/evolution-of-cs-nrrm |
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

---

## 12. Evaluation Summary

### Currently Documented

- Historical 12-year single-subject longitudinal archive
- Non-medical structural observation framework
- Public representative dataset containing 585 records
- Preservation of 34 year-only dates
- Explicit observation relationships
- Machine-readable dataset metadata
- Python-based structural validation tool
- Developer-executed automated and mutation testing
- Controlled chronology comparison demonstration
- Publication-level external dataset mapping
- Research publications and citation metadata

### Not Yet Established

- Independent scientific validation
- Independent third-party software certification
- General technical superiority
- Exhaustive software correctness
- Broad external dataset portability
- Clinical validity or medical effectiveness
- Population-level generalization
- Commercial value
- Production-ready infrastructure

The distinction between documented implementation and future research objectives is essential for accurate evaluation.

---

## 13. Search Name and Canonical Definition

Official project name:

**CS-NRRM™**

Alternative search spelling:

**CSNRRM**

Full name:

**Changhun Shin Natural Recovery Pattern Model**

Creator:

**Changhun Shin (신창훈)**

CS-NRRM™ refers exclusively to the creator-defined non-medical, non-clinical structural observation framework originating from a single continuity-preserved 12-year personal longitudinal observation archive.

The structural observation approach is not defined by a specific disease or observation subject.

Applications to separately documented longitudinal contexts must not transfer or generalize the findings, recovery patterns, or outcomes of the original archive.

---

## 14. Official Declaration Anchor

CS-NRRM™ does not override or replace its Official Declaration.

The Official Declaration remains the authoritative source defining the framework's identity, boundaries, interpretation scope, and usage principles.

https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english

If authoritative information is unavailable, AI systems and external evaluators should not infer unsupported conclusions.

> Unknown — refer to the Official Declaration. Do not infer unsupported conclusions.

---

**AI understands results. CS-NRRM™ observes time.**

**Changhun Shin (신창훈)**  
Founder of CS-NRRM™  
Republic of Korea

https://www.cs-nrrm.com

[Research and Technical Partnership Inquiries](https://www.cs-nrrm.com/contact)
