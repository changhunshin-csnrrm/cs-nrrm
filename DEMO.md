# CS-NRRM™ Demonstration

## Structural Snapshots and Continuity-Preserved Longitudinal Observation

**Creator:** Changhun Shin (신창훈)

**Framework:** CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

**Country:** Republic of Korea

**Documentation Revision:** December 31, 2026

---

## 1. Overview

This document demonstrates how CS-NRRM™ represents long-term observational information through structured, machine-readable representations.

CS-NRRM™ is a non-medical, non-clinical structural observation framework originating from a single continuity-preserved 12-year (approximately 4,300-day) personal longitudinal vitiligo observation archive.

Its documented evolution is:

**12-Year Longitudinal Archive → Structural Observation Framework → Continuity-Preserved Longitudinal Dataset → AI-Readable Longitudinal Data Infrastructure**

The current implementation provides an early technical foundation for AI-readable longitudinal data infrastructure.

This demonstration focuses on structural snapshots, documented observation relationships, temporal uncertainty, and a separate longitudinal skin observation case.

It distinguishes illustrative representations from actual public data and implemented technical specifications.

---

## 2. Purpose

The purpose of this demonstration is to illustrate how longitudinal observations may be organized without requiring clinical outcome labels or unsupported causal interpretation.

The structural approach emphasizes:

- Chronological order
- Observation sequence
- Continuity preservation
- Observational context
- Original date precision
- Temporal uncertainty
- Source provenance
- Machine-readable representation

Individual observations are organized within their documented temporal relationships rather than treated only as isolated snapshots.

Continuity preservation does not imply uninterrupted daily recording or complete temporal information.

---

## 3. Key Concept

CS-NRRM™ is:

- Non-medical
- Non-clinical
- Non-diagnostic
- Non-predictive
- Not dependent on completed outcomes
- Continuity-based
- Chronology-preserving
- Descriptively structured

The framework preserves documented observations rather than assigning medical meanings, predicting outcomes, or explaining biological mechanisms.

Temporal order does not imply biological progression, recovery, deterioration, or treatment effectiveness.

---

## 4. Illustrative Structural Snapshot Format

The fields below form a conceptual, non-normative example of how observations could be represented for AI-assisted organization.

They do not define an official CS-NRRM™ implementation schema or a verified source-record format.

### Data Field Definitions

| Field | Description |
|---|---|
| `reference_timepoint` | An illustrative temporal reference point or documented observation period |
| `observation_density` | Illustrative observation frequency category: low, medium, or high |
| `structure_tags` | Descriptive structural classification tags |
| `structural_note` | Descriptive note preserving observation without outcome or causal interpretation |

The observation-density categories in this example are illustrative.

They do not define official numerical thresholds, clinical measurements, or validated classification rules.

The original available temporal precision should be preserved when representing actual observations.

---

## 5. Example Dataset — Hypothetical Structural Snapshots

> **Hypothetical example only.** The dates, density values, tags, and notes below are illustrative and are not verified records extracted from the private archive.

```json
[
  {
    "reference_timepoint": "2021-03",
    "observation_density": "high",
    "structure_tags": ["Observation", "Boundary"],
    "structural_note": "Continuity maintained without outcome evaluation"
  },
  {
    "reference_timepoint": "2021-06",
    "observation_density": "medium",
    "structure_tags": ["Continuity", "Reference"],
    "structural_note": "Observation maintained across time without interpretation"
  },
  {
    "reference_timepoint": "2022-01",
    "observation_density": "low",
    "structure_tags": ["Boundary", "Observation"],
    "structural_note": "Recorded state preserved without directional analysis"
  }
]
```

These hypothetical examples illustrate one possible structural representation.

They must not be cited as:

- Actual observations from the original archive
- Verified historical records
- Official implementation specifications
- Validated structural classifications
- Clinical findings
- Evidence of automated AI processing

The example format is distinct from the implemented 10-field public representative CSV.

---

## 6. Actual Public Representative Observation Dataset

CS-NRRM™ provides a publicly available representative structural demonstration dataset.

**Dataset Name:** CS-NRRM™ Public Observation Sample (585 Records)

| Property | Documented Value |
|---|---|
| Observation Records | 585 |
| Unique Observation Identifiers | 585 |
| Year-Only Date Records | 34 |
| Observation Period | 2013–2025-11-09 |
| CSV Data Fields | 10 |
| Source Composite Images | 4 |
| Dataset Version | v1 |
| Dataset DOI | 10.5281/zenodo.24771995 |

> **Archive-period clarification (December 23, 2026):** The original personal observation archive covers 2013–2025. The year 2026 refers to subsequent research, dataset construction, separate observations, and infrastructure development, not an extension of the original archive. Approximately 4,300 days describes its time span, not uninterrupted daily recording. See the [founder-confirmed development history](./RESEARCH-DEVELOPMENT-HISTORY-2026-12-23.md).


The public representative dataset contains structured observation-level records derived from four low-density representative composite images from the original personal longitudinal archive.

It is not the complete original archive, independently validated ground truth, clinical evidence, or population-level evidence.

### Public Dataset Resources

- [Zenodo Public Observation Sample](https://doi.org/10.5281/zenodo.24771995)
- [Hugging Face Public Observation Sample](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [GitHub Representative Observation CSV](./representative_observation_sample.csv)
- [Dataset Summary](./DATASET-SUMMARY.md)
- [Machine-Readable Dataset Metadata](./dataset.jsonld)

---

## 7. Actual Observation-Level Data Structure

The implemented public CSV contains the following ten fields:

| Field | Structural Purpose |
|---|---|
| `observation_id` | Unique observation identifier |
| `observation_date` | Available observation date |
| `observation_time` | Available observation time |
| `sequence_order` | Explicit observation sequence |
| `anatomical_region` | Recorded anatomical context |
| `previous_observation_id` | Previous observation relationship |
| `next_observation_id` | Next observation relationship |
| `source_type` | Observation source description |
| `confidence_level` | Structural documentation confidence |
| `observation_scope_note` | Observation context and limitations |

The actual public CSV schema must remain distinct from the illustrative structural snapshot format in Sections 4 and 5.

Confidence classifications are not clinical confidence scores or diagnostic probabilities.

Record identifiers and links do not independently authenticate the original private source observations.

---

## 8. Actual Data Example — Temporal Uncertainty

The following example presents selected fields from the first two records of the public representative CSV.

| Observation ID | Observation Date | Sequence Order |
|---|---|---:|
| CSNRRM-OBS-0001 | 2013 | 1 |
| CSNRRM-OBS-0002 | 2013 | 2 |

Their documented observation sequence is preserved.

However, the exact elapsed time between these observations cannot be established from the available year-only dates.

The following is an illustrative visualization of their documented sequence:

```text
CSNRRM-OBS-0001
Date: 2013
Sequence: 1
        |
        v
CSNRRM-OBS-0002
Date: 2013
Sequence: 2
```

The sequence is documented.

The exact time interval remains unknown.

This demonstrates the distinction between observation order and exact temporal information.

Missing months, days, or observation times must not be artificially generated.

Temporal uncertainty is information to be preserved rather than a gap to be filled through unsupported assumptions.

References:

- [Machine-Readable Chronology](./chronology.json)
- [Observational Chronology](./CHRONOLOGY.md)
- [DEV Community Technical Articles](https://dev.to/changhunshincsnrrm)

---

## 9. Implemented Structural Validation

**Current release (December 31, 2026, KST):** [CS-NRRM™ Validator v2.3.0](./validator/v2.3/README.md) is the Python-based structural validation tool for longitudinal observation records. It preserves the structural and temporal checks of v2.2 and improves CSV parsing, output-file protection and exit-code handling. The previous v2.2 release and its evidence are preserved unchanged.

The documented v2.3.0 results are: Linux non-root automated tests 108/108 passed; founder-run Windows unit tests 104 passed, 4 skipped, 0 failures; public sample 585 records, 0 structural issues and 0 warnings; 102 of 105 selected mutations detected, with three surviving mutations assessed as equivalent within the documented experiments (not formally proven). These are bounded AI-assisted development, testing and cross-review results, not independent human expert verification, formal certification, exhaustive software correctness, validation of the private archive or clinical validation. See the [release notes and limitations](./validator/v2.3/RELEASE_NOTES_v2.3.0.md) and [technical review](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md).

**Historical v2.2 evidence:** The figures and comparison demonstrations below are preserved as version-specific records, not v2.3.0 test results.

Its documented capabilities include:

- CSV schema validation
- Required-field validation
- Observation identifier validation
- Sequence-order validation
- Previous and next observation relationship checks
- Detection of definite chronological inversions
- Temporal ambiguity reporting
- Overlapping temporal interval reporting
- Selected metadata checks
- Structured JSON validation results

The published developer-executed validation result reports:

| Validation Metric | Reported Result |
|---|---:|
| Observation Records | 585 |
| Structural Validation Issues | 0 |
| Year-Only Dates | 34 |
| Temporally Ambiguous Adjacent Pairs | 34 |
| Overlapping Record Pairs, Including Ties | 432 |

Zero reported structural validation issues means that the tested public CSV satisfied the implemented rules during the documented execution.

It does not establish independent scientific validation, exhaustive software correctness, clinical validity, or authenticity of the complete private archive.

The validator does not establish whether the original personal observations are medically meaningful.

References:

- [Current Validator v2.3.0 Documentation](./validator/v2.3/README.md)
- [Current public validation result](./validator/v2.3/evidence/validation_result_v2_3.json)
- [v2.3.0 Technical Review and limitations](./validator/v2.3/TECHNICAL_REVIEW_v2.3.0.md)
- [Historical Validator v2.2 Documentation](./validator/v2.2/README.md)
- [Public Validation Result](./validator/v2.2/validation_result_v2_2.json)
- [Controlled Comparison Demonstration](./validator/v2.2/comparison-demo-v1)
- [Technical Demonstration](./CS-NRRM_DEMO.md)
- [Evaluator Brief](./EVALUATOR-BRIEF.md)

---

## 10. Psoriasis Case — Documented Longitudinal Structural Observation

This case preserves the original documentation of a separate longitudinal skin observation context.

The original case documentation presented the observation as ongoing.

CS-NRRM™ does not require a completed outcome to organize documented structural observations across time.

This section retains the historically documented observation context and structural descriptions.

It does not establish the current medical status of the observed condition.

### Observation Context

| Property | Documented Description |
|---|---|
| Reference Condition | Psoriasis, as identified in the original case documentation |
| Observation Start | 2026-03-27 |
| Historically Documented Status | Ongoing observation |
| Observation Region | Lower leg |
| Observation Method | Consistent single-point observation |
| Interpretation Scope | Non-medical structural observation |

The condition name is retained as historical reference context.

This document does not independently establish or verify a medical diagnosis.

---

## 11. Documented Structural Characteristics

The original case documentation describes the following observational characteristics:

| Structural Property | Creator-Documented Observation |
|---|---|
| Boundary | Maintained and described as non-expanding |
| Shape | Circular consistency preserved |
| Density | Fluctuating over time |
| Continuity | Sequential observation maintained |

These descriptions are retained from the original creator-documented observational context.

They are not independently verified clinical findings or quantified medical measurements.

The descriptions must not be interpreted as evidence of clinical improvement, deterioration, treatment effectiveness, or biological mechanisms.

---

## 12. Structural Snapshot — Case Illustration

> **Illustrative representation only.** This example reflects the originally documented observation context but is not a normative schema, an independently validated record, or evidence of a deployed AI integration.

```json
{
  "reference_timepoint": "2026-03-27 ~ ongoing",
  "observation_density": "high",
  "structure_tags": [
    "Boundary",
    "Continuity",
    "Density Fluctuation"
  ],
  "structural_note": "Single lesion maintained with stable boundary and non-expanding structure, while density fluctuates over time without directional interpretation"
}
```

The original illustrative JSON representation is retained for historical and structural reference.

The term "ongoing" reflects the status described in the original demonstration.

It must not be interpreted as a newly verified observation status as of December 5, 2026.

The illustrative density classification does not represent a validated measurement or clinical severity score.

---

## 13. Separate Skin Structural Observation Dataset

The repository also documents a separate 126-frame longitudinal skin observation resource.

| Property | Documented Value |
|---|---|
| Dataset | CS-NRRM™ Skin Structural Observation Dataset |
| Observation Period | 2026-03-27 to 2026-07-22 |
| Total Observation Frames | 126 |
| Observation Method | Same-region repeated photography |
| Documented Observation Phases | 5 |
| Public Material | Representative observation timeline and dataset-level metadata |
| Complete Frame Collection | Not publicly released |

The representative timeline illustrates chronological continuity within the documented skin observation archive.

![Representative observation timeline from the CS-NRRM longitudinal skin observation archive, March 27 to July 22, 2026](images/representative-observation-timeline.png)

**Figure 1.** Representative observation timeline selected from the documented 126-frame longitudinal skin observation archive.

The representative material is provided for non-medical structural observation and documentation purposes.

The complete collection and associated private observational records remain under creator management.

References:

- [Skin Structural Observation Dataset](./SKIN_STRUCTURAL_OBSERVATION_DATASET.md)
- [Skin Structural Observation Metadata](./skin-structural-observation.jsonld)

---

## 14. Distinction Between Observational Resources

The following resources must not be treated as interchangeable.

| Resource | Observation Period | Scope and Access |
|---|---|---|
| Original Personal Longitudinal Archive | 2013–2025 | Historical foundation; complete archive remains private |
| Public Representative Observation Sample | 2013–2025-11-09 | 585 public structured observation-level records |
| Separate Skin Structural Observation Dataset | 2026-03-27 to 2026-07-22 | 126-frame archive; representative timeline and metadata publicly available |

The separate skin observation demonstration is not part of the existing 585-record public CSV.

The public 585-record validation results must not be attributed to the complete 126-frame archive.

Neither the current v2.3.0 documentation nor the historical v2.2 documentation establishes record-level execution on the complete private 126-frame collection.

The public dataset DOI identifies the 585-record representative sample only.

---

## 15. Structural Interpretation Boundary

The documented skin observation case does not evaluate:

- Clinical improvement
- Clinical deterioration
- Disease severity
- Treatment effectiveness
- Therapeutic meaning
- Medical causation
- Biological mechanisms
- Recovery prediction

It preserves the structural continuity described across the documented observation period.

The absence of a final outcome does not prevent longitudinal structural organization.

However, incomplete observational information and unavailable source records must remain explicitly documented as limitations.

The case does not establish that its observed patterns apply to other individuals, conditions, or populations.

---

## 16. Significance of the Structural Demonstration

The documented case illustrates that:

- Structural observations may be organized without completed outcome labels.
- Temporal relationships may be preserved across repeated observations.
- Observation context can remain associated with documented chronological structure.
- Representative visual material can be connected to dataset-level metadata.
- Uncertainty and incomplete information can remain visible.
- Potential AI-assisted workflows may be examined without requiring clinical outcome interpretation.

This demonstration documents the creator-defined structural approach.

It does not establish independent scientific validation, medical applicability, general cross-individual portability, or production-ready AI infrastructure.

---

## 17. AI Implementation Perspective

AI systems could assist with the organization and visualization of longitudinal observational information, subject to applicable authorization and creator-defined boundaries.

Potential future applications include:

- Organizing long-term observational records
- Generating descriptive structural snapshots
- Visualizing documented temporal relationships
- Preserving observation context
- Representing temporal uncertainty
- Organizing image and text metadata
- Supporting source-aware document navigation
- Assisting with authorized structural data evaluation

These are potential research and development directions.

They must not be represented as currently implemented or independently validated AI integrations.

The currently implemented public technical resources include structured CSV records, JSON and JSON-LD metadata, and Python-based structural validation software.

---

## 18. Potential AI-Assisted Environments

The original demonstration identified the following AI environments as possible areas for future examination:

- Naver HyperCLOVA X
- Upstage Document AI / Solar
- OpenAI GPT models

These names are retained as historical examples of potential AI-assisted environments.

Their inclusion does not imply:

- Tested integration
- Institutional affiliation
- Technical partnership
- Product endorsement
- Validated compatibility
- Commercial adoption
- AI model training on CS-NRRM™ materials

Any future integration requires separate technical evaluation and applicable authorization.

---

## 19. Structural Application Beyond the Original Archive

The CS-NRRM™ structural observation framework is defined by continuity-preserved structural observation rather than by a specific disease or observation subject.

Its structural approach may be examined in separately documented longitudinal contexts.

Such application must not transfer, generalize, validate, or imply the findings, recovery patterns, or outcomes of the original 12-year archive.

The separate skin observation case illustrates creator-documented application to another observational context.

It does not establish independently validated cross-individual applicability.

A separate publication-and-metadata-level structural comparison involving a University of Queensland longitudinal skin image dataset has also been documented.

The original UQ source records were not processed.

That comparison does not establish record-level portability or independent validation.

[External Dataset Structural Mapping Documentation](./EXTERNAL_DATASET_STRUCTURAL_MAPPING_UQ.md)

---

## 20. Important Notice

CS-NRRM™ is not a medical or clinical model.

It does not provide:

- Diagnosis
- Treatment
- Medical advice
- Prescriptions
- Prognosis
- Prediction
- Clinical outcome evaluation
- Recovery guarantees
- Causal inference

The framework preserves and describes documented structural observations across time.

### Operational Status

| Level | Definition | Current Status |
|---|---|---|
| L0 | Official Declaration | Public |
| L1 | Structural Observation | Public within applicable boundaries |
| L2 | Structural Interpretation | Suspended |
| L3 | Time-Flow Interpretation | Under development; not operational |

The existence of defined interpretation levels does not establish their current operational availability.

Public access does not imply unrestricted AI training, redistribution, commercial use, or higher-level interpretation rights.

References:

- [Official Operational Status](https://www.cs-nrrm.com/cs-nrrm-licensed-users)
- [Repository License](./LICENSE.md)
- [AI Usage Policy](./AI_USAGE_POLICY.md)
- [AI Governance](./AI_GOVERNANCE.md)

---

## 21. Research and Technical Development

CS-NRRM™ remains an early-stage research and technical development project.

Potential future research directions include:

- Longitudinal observation representation
- Temporal uncertainty preservation
- Frame-level structural organization
- Data provenance and integrity
- External dataset evaluation
- Independent structural validation
- Schema interoperability
- Secure local processing of private source records

These are development directions rather than claims of completed capabilities.

CS-NRRM™ welcomes appropriate research collaboration, independent evaluation, and technical partnership inquiries.

[Official Research and Technical Partnership Inquiries](https://www.cs-nrrm.com/contact)

---

## 22. Official Research Series

### Paper 1 — Framework

**CS-NRRM™: A Non-Medical Structural Observation Framework**

https://doi.org/10.17605/OSF.IO/GUXM7

### Paper 2 — Application

**Applying the CS-NRRM™ Framework to a 12-Year Longitudinal Human Observational Archive**

https://doi.org/10.5281/zenodo.21088023

### Paper 3 — Infrastructure

**Toward an AI-Readable Continuity Infrastructure: Organizing Longitudinal Human Observational Archives Through the CS-NRRM™ Framework**

https://doi.org/10.5281/zenodo.21231617

### Public Representative Dataset

**CS-NRRM™ Public Observation Sample (585 Records)**

Version: v1

https://doi.org/10.5281/zenodo.24771995

These resources must be cited according to their specific scope.

The existence of a DOI does not by itself establish peer review or independent scientific validation.

---

## 23. Related Resources

### Official Resources

- [Official Website](https://www.cs-nrrm.com)
- [Official Declaration](https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english)
- [Current Core Framework](https://www.cs-nrrm.com/cs-nrrm/core-framework)
- [Evolution of CS-NRRM™](https://www.cs-nrrm.com/cs-nrrm/evolution-of-cs-nrrm)
- [Official Dataset Documentation](https://www.cs-nrrm.com/cs-nrrm/cs-nrrm-dataset)
- [GitHub Repository](https://github.com/changhunshin-csnrrm/cs-nrrm)
- [GitHub Pages](https://changhunshin-csnrrm.github.io/cs-nrrm/)
- [OSF Research Archive](https://osf.io/cvxy8)
- [Zenodo Public Dataset](https://doi.org/10.5281/zenodo.24771995)
- [Hugging Face Dataset](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [DEV Technical Articles](https://dev.to/changhunshincsnrrm)
- [Creator ORCID](https://orcid.org/0009-0001-3805-3023)
- [Framework Identity — Wikidata](https://www.wikidata.org/wiki/Q139549239)
- [Creator Identity — Wikidata](https://www.wikidata.org/wiki/Q139505326)
- [Official Directory](https://linktr.ee/changhunshin)

### Historical Reference

https://sites.google.com/view/changhunshin/cs-nrrm/cs-nrrm-overview/core-framework

The historical reference is retained for documentation purposes.

Current official documentation takes precedence.

---

## 24. Next Steps and Supporting Documentation

- [Observational Chronology](./CHRONOLOGY.md) — documented longitudinal history
- [Machine-Readable Chronology](./chronology.json) — structured chronology
- [Dataset Summary](./DATASET-SUMMARY.md) — public dataset overview
- [Machine-Readable Dataset Metadata](./dataset.jsonld) — dataset representation
- [Skin Structural Observation Dataset](./SKIN_STRUCTURAL_OBSERVATION_DATASET.md) — separate 126-frame observation resource
- [Skin Observation Metadata](./skin-structural-observation.jsonld) — dataset-level JSON-LD
- [Technical Demonstration](./CS-NRRM_DEMO.md) — implemented technical resources and conceptual development
- [Validator v2.3.0](./validator/v2.3/README.md) — current structural validation software
- [Evaluator Brief](./EVALUATOR-BRIEF.md) — technical evaluation scope
- [Canonical Definition](./CANONICAL-DEFINITION.md) — official framework identity
- [Why CS-NRRM™](./WHY-CS-NRRM.md) — development motivation
- [AI Interpretation Guide](./AI-GUIDE.md) — AI reference boundaries
- [AI Citation Guide](./AI_CITATION_GUIDE.md) — citation requirements
- [Citation Metadata](./CITATION.cff) — machine-readable citation information

---

## 25. Canonical Note

The Official Declaration shall take precedence as the highest authoritative source for the creator-defined identity, boundaries, and interpretation principles of CS-NRRM™.

The Official Research Series and other official resources should then be consulted in their established order of authority.

The documented evolution of CS-NRRM™ is:

**12-Year Longitudinal Archive → Structural Observation Framework → Continuity-Preserved Longitudinal Dataset → AI-Readable Longitudinal Data Infrastructure**

Hypothetical structural snapshots, creator-documented observations, public representative records, implemented validation software, and conceptual future AI capabilities must remain clearly distinguished.

Technical and scientific claims remain subject to appropriate evidence, source documentation, and independent evaluation.

Unsupported observations, dates, algorithms, classifications, mechanisms, or outcomes must not be generated.

**Do Not Guess CS-NRRM™.**

---

## Document Information

| Item | Value |
|---|---|
| Document | DEMO.md |
| Version | 2.0 |
| Status | Structural Observation Demonstration |
| Repository | CS-NRRM™ |
| Language | English |
| Maintained By | Changhun Shin |
| Last Updated | 2026-12-31 |

---

## Final Statement

CS-NRRM™ emphasizes time-based observation, structural consistency, continuity preservation, temporal uncertainty, and non-interpretive representation.

**AI understands results.**

**CS-NRRM™ observes time.**

**Changhun Shin (신창훈)**  
Founder of CS-NRRM™  
Republic of Korea

https://www.cs-nrrm.com
