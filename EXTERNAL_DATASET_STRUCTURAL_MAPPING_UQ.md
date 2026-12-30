# CS-NRRM™ External Dataset Structural Mapping — UQ Longitudinal Skin Image Dataset

**Creator of Structural Mapping:** Changhun Shin (신창훈)

**Framework:** CS-NRRM™ (Changhun Shin Natural Recovery Pattern Model)

**Documentation Revision:** December 31, 2026

---

## 1. Status and Evidence Level

**Current Status:** Publication-Level External Dataset Structural Mapping

**Evidence Level:** Publication-level and metadata-level structural comparison

This document presents a creator-led structural comparison between the CS-NRRM™ continuity-preserved structural observation approach and the publicly documented organization of an independently created longitudinal dataset.

The purpose is to examine whether existing longitudinal relationships described in an external source can be conceptually represented using CS-NRRM™ structural observation principles.

The original dataset files, complete CSV metadata, and source-level longitudinal records were not downloaded or processed.

This demonstration does not constitute:

- Record-level portability testing
- Software-based validation of the external dataset
- Independent scientific validation of CS-NRRM™
- Institutional endorsement or research collaboration
- Clinical or medical validation

The University of Queensland, Scientific Data, and the original dataset authors are independent of this CS-NRRM™ demonstration.

---

## 2. External Data Source

This demonstration references the source publication and publicly documented metadata describing an independently created longitudinal skin-image dataset.

**Ghahari, N., Caffery, L., Betz-Stablein, B., et al. (2025).**

*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers.*

**Dataset Publisher:** The University of Queensland

**Dataset DOI:** https://doi.org/10.48610/a13deaf

**Publication:** Scientific Data, Volume 12, Article 1602 (2025)

**Publication DOI:** https://doi.org/10.1038/s41597-025-05880-2

The source dataset and publication were created independently of CS-NRRM™.

CS-NRRM™ was not involved in the creation, collection, labeling, publication, or validation of the source dataset.

The dataset is referenced solely for publication-level structural comparison.

The medical research objectives of the original dataset are distinct from the non-medical structural observation purpose of CS-NRRM™.

---

## 3. Source Dataset Structure

The University of Queensland dataset is organized around repeated observations of skin lesions across multiple study visits.

The source publication describes longitudinal structures involving:

- Participant identifiers
- Lesion identifiers
- Repeated visit identifiers
- Dermoscopic image identifiers
- Tile image identifiers
- Anatomical location metadata
- Capture-device information
- Longitudinal observations across multiple timepoints
- Metadata relationships connecting images and observation context

The source dataset already contains longitudinal relationships.

CS-NRRM™ does not claim to create, discover, or independently verify those relationships.

The purpose of this demonstration is to examine how the documented source relationships correspond to CS-NRRM™ structural observation principles.

---

## 4. CS-NRRM™ Structural Mapping

The following table presents a conceptual correspondence between documented source elements and CS-NRRM™ structural elements.

| UQ Source Element | CS-NRRM™ Structural Element | Intended Structural Role |
|---|---|---|
| Participant ID | Subject Reference | Retain the documented observation subject reference |
| Lesion ID | Observation Target | Represent continuity of the documented observation target |
| Visit ID | Timepoint | Represent the documented temporal position |
| Dermoscopic Image ID | Observation Reference | Associate an observation artifact with its documented timepoint |
| Tile Image ID | Observation Reference | Represent corresponding visual context |
| Anatomical Location | Observation Context | Retain documented spatial and anatomical context |
| Capture Device / Camera | Capture Context | Retain documented acquisition context |
| Repeated Visits | Chronology | Represent the original documented temporal ordering |
| Same Lesion Across Visits | Continuity Relationship | Represent repeated observations of the same documented target |
| Dataset DOI / Publication DOI | Provenance | Preserve external source attribution |
| Diagnostic / Clinical Metadata | Source Metadata | Retain source information without CS-NRRM™ medical interpretation |
| CS-NRRM™ Boundary Rules | Interpretation Boundary | Define exclusions involving diagnosis, treatment, prediction, and causal interpretation |

This table documents a proposed structural correspondence.

It is not an executed transformation of the original source records.

Actual field-level mapping, identifier validation, relationship integrity, and information preservation require direct source-record processing.

---

## 5. Conceptual Structural Flow

**Published UQ Longitudinal Dataset Documentation**

↓

**Participant → Lesion → Visit → Image / Metadata**

↓

**CS-NRRM™ Conceptual Structural Mapping**

↓

**Chronology + Continuity + Observation Context + Capture Context + Provenance + Interpretation Boundary**

↓

**Proposed Continuity-Preserved Machine-Readable Representation**

This flow describes the conceptual mapping architecture.

It does not represent a completed software pipeline or an externally validated machine-readable output.

---

## 6. Mapping Principles

The proposed CS-NRRM™ structural mapping is designed to retain:

- Original source identity
- Source provenance
- Participant-level references
- Observation-target relationships
- Visit-level chronology
- Observation context
- Capture context
- Original source metadata
- Available temporal precision
- Explicit non-medical interpretation boundaries

Missing temporal information must not be artificially completed.

Nominal study visit intervals must not be treated as exact individual observation dates unless supported by the original source records.

No unsupported participant identifiers, observation dates, elapsed intervals, or source relationships should be invented.

This publication-level demonstration does not establish that these properties have been preserved through an executed source-record transformation.

---

## 7. External Longitudinal Sequence Demonstration

Figure 3 of the Scientific Data publication describes longitudinal image availability across a study visit structure extending from baseline through 36 months.

The published visit structure includes:

**Visit 1 — Baseline**

↓

**Visit 2 — 6 months**

↓

**Visit 3 — 12 months**

↓

**Visit 4 — 18 months**

↓

**Visit 5 — 24 months**

↓

**Visit 6 — 30 months**

↓

**Visit 7 — 36 months**

These are documented study visit positions.

The seven-position structure does not imply that every participant or lesion has observations at every visit.

Actual observation availability and temporal precision must be established from the corresponding source records.

Source figure:

[Scientific Data — Figure 3](https://www.nature.com/articles/s41597-025-05880-2/figures/3)

---

## 8. Proposed CS-NRRM™ Representation of the Sequence

The published visit structure can be conceptually represented as follows:

| Structural Element | Proposed External Sequence Representation |
|---|---|
| Observation Target | Documented lesion identity across available visits |
| Timepoint 1 | Baseline |
| Timepoint 2 | Nominal 6-month visit |
| Timepoint 3 | Nominal 12-month visit |
| Timepoint 4 | Nominal 18-month visit |
| Timepoint 5 | Nominal 24-month visit |
| Timepoint 6 | Nominal 30-month visit |
| Timepoint 7 | Nominal 36-month visit |
| Chronology | Documented visit ordering |
| Continuity | Repeated observation of the same documented target |
| Observation Context | Longitudinal skin-lesion observation |
| Imaging Context | Dermoscopic and tile-image representations |
| Temporal Uncertainty | Actual observation dates and intervals remain unverified |
| Provenance | UQ dataset and associated Scientific Data publication |
| Interpretation Boundary | Non-medical structural representation only |

This representation is based on published documentation.

It is not a reconstructed individual lesion timeline derived from the original source records.

---

## 9. Relationship to the CS-NRRM™ Public Observation Dataset

CS-NRRM™ currently provides a separate public representative observation dataset derived from its original personal longitudinal archive.

**CS-NRRM™ Public Observation Sample (585 Records)**

The public sample includes:

- 585 unique observation-level records
- 34 records with year-only dates
- Original available date precision
- Explicit observation sequence
- Previous and next observation identifiers
- Machine-readable CSV metadata

Public resources:

- [CS-NRRM™ Representative CSV](./representative_observation_sample.csv)
- [Zenodo Public Observation Sample](https://doi.org/10.5281/zenodo.24771995)
- [Hugging Face Public Observation Sample](https://huggingface.co/datasets/changhunshin/cs-nrrm-observation-sample)
- [Machine-Readable Dataset Metadata](./dataset.jsonld)

The CS-NRRM™ public representative sample and the University of Queensland dataset are separate data resources with different origins, structures, observation subjects, and research purposes.

No UQ source records are included in the CS-NRRM™ 585-record public sample.

---

## 10. Relationship to CS-NRRM™ Validator v2.2 (historical)

The [current release v2.3.0](./validator/v2.3/README.md) was published on December 31, 2026 (KST). This does not change the scope or results of the original UQ mapping demonstration; no record-level execution on the UQ source records is established by the new release.

CS-NRRM™ Validator v2.2 (version 2.2.0) is a Python-based structural validation tool for longitudinal observation records.

The documented public implementation supports checks involving:

- Observation identifiers and sequence order
- Previous and next observation relationships
- Definite chronological inversions
- Temporal ambiguity
- Overlapping temporal intervals
- Required CSV fields
- Selected record metadata

Developer-executed validation of the CS-NRRM™ public representative sample reported 585 records and zero structural validation issues under the implemented rules.

However:

**CS-NRRM™ Validator v2.2 has not been executed on the original UQ source records as part of this demonstration.**

The validation results of the CS-NRRM™ public sample must not be transferred to the UQ dataset.

The current validator uses a defined representative CSV structure. Application to external datasets may require an appropriate mapping layer, schema adaptation, and additional validation rules.

Technical references:

- [Validator v2.2 Documentation](./validator/v2.2/README.md)
- [Public Validation Result](./validator/v2.2/validation_result_v2_2.json)
- [Controlled Comparison Demonstration](./validator/v2.2/comparison-demo-v1)
- [Evaluator Brief](./EVALUATOR-BRIEF.md)

---

## 11. What This Demonstration Shows

This demonstration documents a conceptual correspondence between CS-NRRM™ structural observation principles and published longitudinal data relationships that:

- Were created independently of CS-NRRM™
- Were documented by an external research group
- Include repeated observations of documented targets
- Include temporal ordering and observation relationships
- Include contextual information
- Include independently identifiable source attribution

The documented correspondence provides initial publication-level evidence of structural compatibility.

It identifies a possible direction for subsequent source-record-level implementation and external dataset evaluation.

It does not establish demonstrated record-level portability.

---

## 12. What This Demonstration Does Not Show

This demonstration does not establish:

- Independent validation of CS-NRRM™
- Endorsement by the University of Queensland or the original authors
- Successful processing of original UQ source records
- Record-level structural portability
- Completeness or integrity of an executed data transformation
- Clinical validity
- Diagnostic accuracy
- Treatment-effect evaluation
- Causal interpretation
- Predictive performance
- Population-level generalization
- General technical superiority
- Large-scale software scalability
- Operational API or production infrastructure
- Commercial value

The demonstration remains limited to publication-level structural mapping.

---

## 13. Source Attribution and Independence

### Source Dataset

Ghahari, N., Caffery, L., Betz-Stablein, B., et al. (2025).

*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers.*

**Publisher:** The University of Queensland

**Dataset DOI:**

https://doi.org/10.48610/a13deaf

### Source Publication

Ghahari, N., Caffery, L., Betz-Stablein, B., et al. (2025).

*A longitudinal dataset of tile and corresponding dermoscopic images with metadata for identifying skin cancers.*

**Scientific Data, 12, 1602 (2025)**

**Publication DOI:**

https://doi.org/10.1038/s41597-025-05880-2

**Figure 3:**

https://www.nature.com/articles/s41597-025-05880-2/figures/3

The original dataset and research publication remain the work of their respective creators and publisher.

---

## 14. Attribution, Licensing, and Re-use

Any future use of original UQ dataset materials must comply with the applicable terms specified by the original data provider.

The licensing terms governing the source dataset and the associated publication must be examined separately where applicable.

This CS-NRRM™ document does not redistribute the original dataset, source images, metadata files, labels, or research findings.

CS-NRRM™ does not claim ownership of the original source materials.

Public accessibility does not imply unrestricted use or authorization to create derivative materials.

All future research must respect source attribution, applicable licensing terms, privacy requirements, research ethics, and intellectual property.

---

## 15. Independence Statement

The University of Queensland, Scientific Data, and the original dataset authors are not affiliated with CS-NRRM™ through this demonstration.

No endorsement, institutional approval, independent review, or collaboration is claimed.

The structural mapping was prepared by Changhun Shin using publicly documented external longitudinal data relationships.

The independence of the source dataset must not be confused with independent validation of the CS-NRRM™ framework.

---

## 16. Future Record-Level Evaluation

A future source-record-level evaluation may be conducted subject to the applicable dataset access conditions, licensing terms, and research requirements.

A proposed evaluation would include:

1. Confirm applicable source-data usage terms.
2. Obtain the relevant original metadata and data documentation.
3. Inventory the documented source fields and identifiers.
4. Examine participant, observation-target, visit, and image relationships.
5. Define a traceable structural mapping specification.
6. Preserve original temporal precision and missing information.
7. Develop or adapt an appropriate structural validation layer.
8. Execute validation on the mapped records.
9. Compare mapped records against their original source relationships.
10. Document errors, ambiguities, information loss, and limitations.
11. Preserve source provenance and reproducible execution evidence.
12. Seek independent technical evaluation where possible.

These are proposed research steps.

They have not been completed as part of the current publication-level demonstration.

### Potential Evaluation Questions

- Can source chronology be retained without unsupported date imputation?
- Can repeated observation-target relationships be preserved?
- Can contextual metadata remain traceable to the original source?
- Can temporal ambiguity be represented without being incorrectly classified as an ordering error?
- What structural adaptations are required for external datasets?
- What additional validation rules are necessary?
- How does the approach compare with existing data-engineering methods?

---

## 17. Research and Technical Collaboration

CS-NRRM™ remains an early-stage research and technical development project.

Independent evaluation and direct external dataset testing are important directions for further research.

Potential collaboration areas include:

- Longitudinal data engineering
- External dataset structural mapping
- Temporal uncertainty preservation
- Source provenance and data integrity
- Schema interoperability
- Independent structural validation
- Comparative benchmarking
- Secure data-processing pipelines

No research partnership with the University of Queensland or the original authors is implied.

Official research and technical partnership inquiries:

https://www.cs-nrrm.com/contact

---

## 18. Demonstration Status Summary

| Evaluation Dimension | Current Status |
|---|---|
| External source publication | Referenced |
| External dataset DOI | Documented |
| Publication-level structural mapping | Documented |
| Representative visit structure | Conceptually mapped |
| Original UQ dataset files | Not processed |
| Complete source CSV metadata | Not processed |
| Record-level transformation | Not performed |
| Validator execution on UQ records | Not performed |
| Record-level portability | Not established |
| Independent validation | Not established |
| Clinical validation | Outside scope |
| Institutional endorsement | Not claimed |
| Future record-level evaluation | Proposed |

---

## 19. Conclusion

This demonstration provides a documented example of conceptual structural mapping between the CS-NRRM™ continuity-preserved structural observation approach and the published organization of an independently created longitudinal dataset.

The mapping identifies initial publication-level structural compatibility involving chronology, continuity, observation context, and source provenance.

It provides a foundation for investigating whether the CS-NRRM™ structural approach can be implemented in separately documented longitudinal data environments.

However, record-level portability, source-data integrity after transformation, independent validation, and broader practical applicability remain unestablished.

Further source-record processing, technical evaluation, and collaborative research are required.

---

## Boundary Statement

CS-NRRM™ is a non-medical, non-clinical structural observation framework.

It does not provide diagnosis, treatment, prescription, medical advice, prediction, causal inference, clinical interpretation, or outcome evaluation.

The original personal archive and the independently created UQ dataset must remain distinct.

No findings, recovery patterns, medical conclusions, or outcomes may be transferred between them.

The Official Declaration remains the authoritative source defining CS-NRRM™ and its interpretation boundaries.

https://www.cs-nrrm.com/official-documents/official-declaration/official-declaration-english

---

**AI understands results. CS-NRRM™ observes time.**

**Changhun Shin (신창훈)**  
Founder of CS-NRRM™  
Republic of Korea

https://www.cs-nrrm.com
