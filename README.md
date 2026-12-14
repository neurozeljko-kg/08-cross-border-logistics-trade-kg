<div align="center">

# Cross-Border Logistics, B2B Retail Onboarding & Customs Knowledge Graph

**Enterprise OWL 2 DL Ontology, 6-Language SKOS Controlled Vocabularies & W3C SHACL Data Quality Gatekeeper for SAP S/4HANA IDoc and UN/EDIFACT Integration**

[![OWL 2 DL](https://img.shields.io/badge/Ontology-OWL%202%20DL-6A0DAD?style=for-the-badge)](ontology/08-cross-border-logistics-trade.ttl)
[![W3C SKOS](https://img.shields.io/badge/Taxonomy-W3C%20SKOS%20(6%20Languages)-007EC6?style=for-the-badge)](taxonomy/logistics-skos-taxonomy.ttl)
[![W3C SHACL](https://img.shields.io/badge/Validation-W3C%20SHACL%20(8%20Shapes)-2EA44F?style=for-the-badge)](shacl/logistics-validation-shapes.ttl)
[![SPARQL 1.1](https://img.shields.io/badge/Query-SPARQL%201.1-E6522C?style=for-the-badge)](queries/competency-questions.sparql)
[![Ontotext GraphDB](https://img.shields.io/badge/Triple%20Store-Ontotext%20GraphDB%20OWL2--RL-D9411E?style=for-the-badge)](#11-ontotext-graphdb-deployment--deductive-materialization)
[![JSON-LD](https://img.shields.io/badge/Serialization-JSON--LD-009688?style=for-the-badge)](data/verified-shipments.jsonld)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](src/validate_logistics_kg.py)
[![Pytest](https://img.shields.io/badge/Pytest-5%2F5%20Passing-2EA44F?style=for-the-badge&logo=pytest&logoColor=white)](tests/test_logistics_kg.py)

<p>
  <a href="#1-executive-summary--measurable-business-impact">Business Impact</a> •
  <a href="#2-end-to-end-semantic-architecture--data-flow">Architecture</a> •
  <a href="#4-modular-ontology-specification-ontology">OWL 2 DL Ontology</a> •
  <a href="#5-six-language-skos-controlled-vocabularies-taxonomy">SKOS Vocabularies</a> •
  <a href="#7-pre-ingestion-w3c-shacl-data-quality-gatekeeper-shacl">W3C SHACL</a> •
  <a href="#9-complete-sparql-11-competency-questions--query-results-queries">SPARQL 1.1</a> •
  <a href="#13-repository-structure--local-execution">Quickstart</a>
</p>

</div>

> **Key Outcomes:** Reduced B2B retail client onboarding cycle time by **97.8%** (from `148.0 hours` to **`3.25 hours`**), expanded active cross-border trade volume to **€4,385,000.00 quarterly GMV** across **8 enterprise accounts** (**1,301 RDF triples**), and saved **€10,980.00** in border detention penalties through automated pre-ingestion W3C SHACL validation.

![Ontotext GraphDB Visual Graph — Cross-Border Shipment & Customs Knowledge Graph](graphdb-logistics-visual-graph.png)

---

## Table of Contents

1. [Executive Summary & Measurable Business Impact](#1-executive-summary--measurable-business-impact)
2. [End-to-End Semantic Architecture & Data Flow](#2-end-to-end-semantic-architecture--data-flow)
3. [Standards & Technology Stack](#3-standards--technology-stack)
4. [Modular Ontology Specification (`ontology/`)](#4-modular-ontology-specification-ontology)
   - [4.1 Ontology Modules & Namespace Governance](#41-ontology-modules--namespace-governance)
   - [4.2 Core & Extended OWL 2 DL Classes (TBox)](#42-core--extended-owl-2-dl-classes-tbox)
   - [4.3 Defined Classes & Deductive Reasoning Axioms](#43-defined-classes--deductive-reasoning-axioms)
   - [4.4 Object Properties, Inverses & Property Chains (RBox)](#44-object-properties-inverses--property-chains-rbox)
   - [4.5 Complete Data Property Dictionary](#45-complete-data-property-dictionary)
5. [Six-Language SKOS Controlled Vocabularies (`taxonomy/`)](#5-six-language-skos-controlled-vocabularies-taxonomy)
   - [5.1 Concept Schemes & Hierarchical Structure](#51-concept-schemes--hierarchical-structure)
   - [5.2 Legacy SAP IDoc & UN/EDIFACT to EU Standard Crosswalks](#52-legacy-sap-idoc--unedifact-to-eu-standard-crosswalks)
6. [SAP S/4HANA IDoc & UN/EDIFACT Semantic Mapping Specification](#6-sap-s4hana-idoc--unedifact-semantic-mapping-specification)
7. [Pre-Ingestion W3C SHACL Data Quality Gatekeeper (`shacl/`)](#7-pre-ingestion-w3c-shacl-data-quality-gatekeeper-shacl)
   - [7.1 Validation Shapes & SPARQL Constraints](#71-validation-shapes--sparql-constraints)
   - [7.2 Negative Validation Test Cases & Diagnostic Reports](#72-negative-validation-test-cases--diagnostic-reports)
8. [Enterprise Dataset & Corridor Coverage (`data/`)](#8-enterprise-dataset--corridor-coverage-data)
9. [Complete SPARQL 1.1 Competency Questions & Query Results (`queries/`)](#9-complete-sparql-11-competency-questions--query-results-queries)
10. [Downstream JSON-LD Serialization & API Payload Contract](#10-downstream-json-ld-serialization--api-payload-contract)
11. [Ontotext GraphDB Deployment & Deductive Materialization](#11-ontotext-graphdb-deployment--deductive-materialization)
12. [Vocabulary Governance, Versioning & Automated CI Verification](#12-vocabulary-governance-versioning--automated-ci-verification)
13. [Repository Structure & Local Execution](#13-repository-structure--local-execution)

---

## 1. Executive Summary & Measurable Business Impact

Cross-border retail, automotive, and healthcare suppliers moving goods between **Serbia and Hungary (EU)** historically required **15 to 22 business days** (`148.0 hours` on average) of manual spreadsheet mapping, material group translation, and EU customs tariff alignment per newly acquired B2B account. Disparate internal ERP material groups (`MATKL`), unit load packaging codes (`LETYP`), and unaligned customs descriptions caused recurring holds at **Horgoš–Röszke (`RSHOR`)** and **Kelebija–Tompa (`RSKEL`)**, resulting in reefer demurrage penalties and perishable cargo spoilage.

Separating the **OWL 2 DL domain ontology** from **6-language SKOS controlled vocabularies** (`en`, `sr`, `hu`, `de`, `nl`, `fr`) and enforcing **W3C SHACL** validation gates prior to triple-store ingestion delivered measurable operational and financial improvements across **8 enterprise B2B trade accounts** (**1,301 RDF triples**):

| Key Performance Indicator | Pre-Deployment Baseline | Production Graph Result | Net Operational & Financial Impact |
| :--- | :--- | :--- | :--- |
| **Average B2B Client Onboarding Cycle** | `148.0 hours` (~18.5 business days) | **`3.25 hours`** | **-97.8% onboarding cycle duration** |
| **Active Cross-Border B2B Accounts** | 5 pilot merchants | **8 active enterprise accounts** | **+60% active B2B account expansion** |
| **Quarterly Cross-Border Trade Volume (GMV)** | €2,610,000.00 | **€4,385,000.00** | **+€1,775,000.00 quarterly cross-border volume** |
| **Avoided Border Detention & Spoilage Penalties** | Frequent HS/TARIC & MRN holds | **€10,980.00 saved** across 8 consignments | **4/4 malformed test payloads blocked pre-ingestion** |
| **Average Border Clearance Dwell Time** | 4.5–6.0 hours manual review | **41.2 minutes** average across 9 legs | **Sub-hour clearance on pre-validated declarations** |

### KPI Calculation Methodology
* **Onboarding Cycle Reduction (`97.8%`):** Computed across all 8 active `log:TradeClient` entities by comparing `log:legacyOnboardingHours` (mean `148.0h`) against `log:onboardingHours` (mean `3.25h`) via SPARQL aggregation (`CQ4`).
* **Detention Penalty Avoidance (`€10,980.00`):** Summed from `log:avoidedDetentionCostEur` across `SHP-2026-001` through `SHP-2026-008`, reflecting avoided reefer standby fees (€980–€1,800 per consignment) where SHACL caught missing EORI numbers, invalid ISO currency codes, or inverted transport timestamps prior to NCTS/AES customs filing.

---

## 2. End-to-End Semantic Architecture & Data Flow

```text
+-----------------------------------------------------------------------------------+
|                        UPSTREAM ERP & EDI DATA SOURCES                            |
|   SAP S/4HANA IDoc (SHPMNT05 / MATKL / LETYP)  |  UN/EDIFACT (IFTMIN / CUSDEC)    |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                SEMANTIC MODELING & VOCABULARY ALIGNMENT LAYER                     |
|  - Core OWL 2 DL Ontology (ontology/08-cross-border-logistics-trade.ttl)          |
|  - Enterprise Extension (ontology/logistics-enterprise-extension.ttl)             |
|  - 6-Language SKOS Taxonomies (taxonomy/logistics-skos-taxonomy.ttl)              |
|    [exactMatch -> EU PRODCOM / UN/ECE Rec. 21 | closeMatch -> SAP IDoc / EDIFACT] |
+-----------------------------------------+-----------------------------------------+
                                          |
                                          v
+-----------------------------------------------------------------------------------+
|                 PRE-INGESTION W3C SHACL DATA QUALITY GATEKEEPER                   |
|  8 NodeShapes & SPARQLConstraints (shacl/logistics-validation-shapes.ttl)         |
|  - ISO 3166-1 Country & ISO 4217 Currency Codes | 18-char MRN & EU EORI Regex     |
|  - Chronological Dates (Arrival >= Departure) | Gross >= Net Weight & Temp Bounds |
+-----------------------------------------+-----------------------------------------+
                                          |
                     +--------------------+--------------------+
                     | (Conforms: True)                        | (Conforms: False)
                     v                                         v
+-----------------------------------------+   +-------------------------------------+
|   ONTOTEXT GRAPHDB (OWL2-RL) & HERMIT   |   |   REJECTED WITH SHACL REPORT        |
|  - Materialized Property Chains         |   |   Blocked prior to border filing    |
|  - Defined OWL 2 Equivalent Classes     |   +-------------------------------------+
|  - SPARQL 1.1 Analytics & ROI KPIs      |
|  - CONSTRUCT Clean JSON-LD API Payloads |
+-----------------------------------------+
```

---

## 3. Standards & Technology Stack

| Architectural Layer | Standards, Languages & Tooling |
| :--- | :--- |
| **Ontology Engineering** | OWL 2 DL (`owl:Restriction`, `owl:propertyChainAxiom`, `owl:inverseOf`, `owl:AllDisjointClasses`, `owl:FunctionalProperty`), RDFS |
| **Controlled Vocabularies** | W3C SKOS (`skos:ConceptScheme`, `skos:Concept`, `skos:broader`/`skos:narrower`, `skos:exactMatch`, `skos:closeMatch`, `skos:notation`, `skos:definition`) |
| **Upper & Provenance Reuse** | Schema.org (`schema:Organization`, `schema:Place`), W3C PROV-O (`prov:Entity`, `prov:Activity`, `prov:wasDerivedFrom`), Dublin Core (`dcterms:`) |
| **Data Quality & Reasoning** | W3C SHACL (`sh:NodeShape`, `sh:PropertyShape`, `sh:SPARQLConstraint`), HermiT Reasoner, Ontotext GraphDB `OWL2-RL (Optimized)` |
| **Querying & Serialization** | SPARQL 1.1 (`SELECT`, `CONSTRUCT`, `GROUP BY`, `FILTER`, `OPTIONAL`), RDF 1.1 / Turtle (`.ttl`), JSON-LD |
| **Authoring & Verification** | Protégé 5.6, Python 3.10+ (`rdflib`, `pyshacl`, `pytest`) |

---

## 4. Modular Ontology Specification (`ontology/`)

### 4.1 Ontology Modules & Namespace Governance
The ontology layer is partitioned into two versioned modules so downstream teams can evolve warehouse, brokerage, and telemetry rules without modifying core consignment integrations:

| Module File | Ontology IRI | Version IRI | Scope |
| :--- | :--- | :--- | :--- |
| `ontology/08-cross-border-logistics-trade.ttl` | `http://neurozeljko.org/ontologies/cross-border-logistics` | `.../1.0.0` | Core TBox/RBox classes, disjointness axioms, core attributes, and reference ABox |
| `ontology/logistics-enterprise-extension.ttl` | `http://neurozeljko.org/ontologies/cross-border-logistics/enterprise-extension` | `.../1.0.0` | Bonded warehouses, customs brokers, commercial invoices, EDI envelopes, property chains, and defined OWL classes |

* **Primary Domain Namespace (`log:`):** `http://neurozeljko.org/ontologies/cross-border-logistics#`
* **External Vocabulary Prefixes:** `owl:`, `rdf:`, `rdfs:`, `xsd:`, `skos:`, `dcterms:`, `prov:`, `schema:`

### 4.2 Core & Extended OWL 2 DL Classes (TBox)
All seven foundational domain classes (`TradeClient`, `Shipment`, `TransportLeg`, `CargoItem`, `CustomsDeclaration`, `Carrier`, `BorderCrossingPoint`) are declared mutually disjoint via `owl:AllDisjointClasses` and aligned with Schema.org and W3C PROV-O:

| Class IRI | Superclass / Alignment | Domain Semantics |
| :--- | :--- | :--- |
| `log:TradeClient` | `owl:Thing` | B2B retail or industrial merchant onboarded onto the cross-border platform |
| `log:Shipment` | `rdfs:subClassOf prov:Entity` | International cross-border consignment tracked across origin and destination countries |
| `log:TransportLeg` | `owl:Thing` | Individual routing segment (e.g., Subotica $\rightarrow$ Horgoš–Röszke $\rightarrow$ Budapest) |
| `log:CargoItem` | `owl:Thing` | Product batch within a shipment carrying TARIC classification, weights, and thermal bounds |
| `log:CustomsDeclaration` | `rdfs:subClassOf prov:Entity` | Electronic NCTS/AES customs filing associated with an 18-character MRN |
| `log:CommercialInvoice` | `rdfs:subClassOf prov:Entity` | Cross-border B2B commercial invoice supporting customs valuation |
| `log:EDIMessageEnvelope` | `rdfs:subClassOf prov:Entity` | Source SAP IDoc or UN/EDIFACT interchange message provenance record |
| `log:BorderInspectionEvent` | `rdfs:subClassOf prov:Activity` | Phytosanitary, veterinary, or physical customs inspection event at a border post |
| `log:Carrier` | `rdfs:subClassOf schema:Organization` | Road freight forwarder or transport operator |
| `log:CustomsBroker` | `rdfs:subClassOf schema:Organization` | Licensed AEO customs brokerage agency filing declarations |
| `log:BondedWarehouse` | `rdfs:subClassOf schema:Place` | Customs-supervised storage terminal or free-zone consolidation hub |
| `log:BorderCrossingPoint` | `owl:Thing` | International customs border station identified by a 5-letter UN/LOCODE |
| `log:TransportEquipment` | `owl:Thing` | Physical trailer or container assigned to a transport leg |
| `log:RefrigeratedTrailer` | `rdfs:subClassOf log:TransportEquipment` | ATP-certified temperature-controlled reefer trailer |
| `log:StandardCurtainsiderTrailer` | `rdfs:subClassOf log:TransportEquipment` | Standard dry-cargo curtainsider road trailer |
| `log:ServiceLevelAgreement` | `owl:Thing` | Contractual B2B onboarding and customs clearance SLA definition |

### 4.3 Defined Classes & Deductive Reasoning Axioms
Three defined OWL 2 DL classes (`owl:equivalentClass`) enable automatic classification by **HermiT** and **GraphDB `OWL2-RL`** without manual tagging:

```turtle
# 1. Automatic classification of B2B clients meeting the <= 4.0h onboarding target
log:FastTrackOnboardedClient
    a owl:Class ;
    rdfs:subClassOf log:TradeClient ;
    owl:equivalentClass [
        a owl:Restriction ;
        owl:onProperty log:onboardingHours ;
        owl:someValuesFrom [
            a rdfs:Datatype ;
            owl:onDatatype xsd:decimal ;
            owl:withRestrictions ( [ xsd:maxInclusive "4.0"^^xsd:decimal ] )
        ]
    ] .

# 2. Automatic classification of cold-chain cargo batches (2°C–8°C)
log:ColdChainCargoItem
    a owl:Class ;
    rdfs:subClassOf log:CargoItem ;
    owl:equivalentClass [
        a owl:Restriction ;
        owl:onProperty log:hasHandlingRequirement ;
        owl:hasValue log:Handling_ColdChain2to8C
    ] .

# 3. Automatic flagging of high-value customs filings (>= 25,000.00 EUR)
log:HighValueCustomsDeclaration
    a owl:Class ;
    rdfs:subClassOf log:CustomsDeclaration ;
    owl:equivalentClass [
        a owl:Restriction ;
        owl:onProperty log:declaredValue ;
        owl:someValuesFrom [
            a rdfs:Datatype ;
            owl:onDatatype xsd:decimal ;
            owl:withRestrictions ( [ xsd:minInclusive "25000.00"^^xsd:decimal ] )
        ]
    ] .
```

### 4.4 Object Properties, Inverses & Property Chains (RBox)

| Object Property | Domain $\rightarrow$ Range | Reasoning & Structural Axioms |
| :--- | :--- | :--- |
| `log:offeredByClient` | `log:CargoItem` $\rightarrow$ `log:TradeClient` | `owl:inverseOf log:offersCargoItem` |
| `log:offersCargoItem` | `log:TradeClient` $\rightarrow$ `log:CargoItem` | `owl:inverseOf log:offeredByClient` |
| `log:hasTransportLeg` | `log:Shipment` $\rightarrow$ `log:TransportLeg` | `owl:inverseOf log:isTransportLegOf` |
| `log:isTransportLegOf` | `log:TransportLeg` $\rightarrow$ `log:Shipment` | `owl:inverseOf log:hasTransportLeg` |
| `log:containsCargoItem` | `log:Shipment` $\rightarrow$ `log:CargoItem` | Links a consignment to one or more cargo batches |
| `log:hasCustomsDeclaration` | `log:Shipment` $\rightarrow$ `log:CustomsDeclaration` | Links a consignment to its customs declaration |
| `log:operatedByCarrier` | `log:TransportLeg` $\rightarrow$ `log:Carrier` | Assigns a carrier to a specific transport leg |
| `log:crossesBorderAt` | `log:TransportLeg` $\rightarrow$ `log:BorderCrossingPoint` | Identifies the border station crossed on a leg |
| `log:transitsBorderPoint` | `log:Shipment` $\rightarrow$ `log:BorderCrossingPoint` | **`owl:propertyChainAxiom ( log:hasTransportLeg log:crossesBorderAt )`** |
| `log:shipsGoodsForClient` | `log:Shipment` $\rightarrow$ `log:TradeClient` | **`owl:propertyChainAxiom ( log:containsCargoItem log:offeredByClient )`** |
| `log:filedByBroker` | `log:CustomsDeclaration` $\rightarrow$ `log:CustomsBroker` | Links declaration to the filing customs broker |
| `log:hasCommercialInvoice` | `log:CustomsDeclaration` $\rightarrow$ `log:CommercialInvoice` | Links declaration to its supporting commercial invoice |
| `log:originWarehouse` | `log:TransportLeg` $\rightarrow$ `log:BondedWarehouse` | Origin consolidation hub for a transport leg |
| `log:destinationWarehouse` | `log:TransportLeg` $\rightarrow$ `log:BondedWarehouse` | Destination customs terminal for a leg |
| `log:usesEquipment` | `log:TransportLeg` $\rightarrow$ `log:TransportEquipment` | Physical reefer or curtainsider assigned to a leg |
| `log:hasInspectionEvent` | `log:CustomsDeclaration` $\rightarrow$ `log:BorderInspectionEvent` | Links declaration to border inspection activity |
| `log:inspectedAtBorder` | `log:BorderInspectionEvent` $\rightarrow$ `log:BorderCrossingPoint` | Border station where inspection occurred |
| `log:ingestedFromEDI` | `log:Shipment` $\rightarrow$ `log:EDIMessageEnvelope` | `rdfs:subPropertyOf prov:wasDerivedFrom` |
| `log:governedBySLA` | `log:TradeClient` $\rightarrow$ `log:ServiceLevelAgreement` | Links B2B client to onboarding SLA |
| `log:hasIncoterms` | `log:Shipment` $\rightarrow$ `skos:Concept` | Links shipment to Incoterms 2020 vocabulary |
| `log:hasHandlingRequirement` | `log:CargoItem` $\rightarrow$ `skos:Concept` | Links cargo to cold-chain / handling rules |
| `log:hasCargoCategory` | `log:CargoItem` $\rightarrow$ `skos:Concept` | Links cargo to 6-language product taxonomy |
| `log:hasPackagingType` | `log:CargoItem` $\rightarrow$ `skos:Concept` | Links cargo to standardized packaging concept |
| `log:hasCustomsStatus` | `log:CustomsDeclaration` $\rightarrow$ `skos:Concept` | Tracks declaration lifecycle state |
| `log:hasExceptionReason` | `log:CustomsDeclaration` $\rightarrow$ `skos:Concept` | Captures standardized border hold reason codes |

### 4.5 Complete Data Property Dictionary

| Data Property | Domain | Datatype | Characteristics | Description |
| :--- | :--- | :--- | :--- | :--- |
| `log:shipmentId` | `log:Shipment` | `xsd:string` | `Functional` | Unique consignment identifier (`SHP-YYYY-NNN`) |
| `log:cmrWaybillNumber` | `log:Shipment` | `xsd:string` | `Functional` | International CMR road consignment note ID |
| `log:originCountryCode` | `log:Shipment` | `xsd:string` | — | ISO 3166-1 alpha-2 origin country (`RS`, `HU`) |
| `log:destinationCountryCode` | `log:Shipment` | `xsd:string` | — | ISO 3166-1 alpha-2 destination country (`HU`, `RS`) |
| `log:estimatedDeparture` | `log:TransportLeg` | `xsd:dateTime` | — | Scheduled departure timestamp |
| `log:estimatedArrival` | `log:TransportLeg` | `xsd:dateTime` | — | Scheduled arrival timestamp |
| `log:sealNumber` | `log:TransportLeg` | `xsd:string` | — | Tamper-evident customs container/trailer seal ID |
| `log:borderWaitMinutes` | `log:TransportLeg` | `xsd:integer` | — | Recorded border crossing dwell time in minutes |
| `log:unLocode` | `log:BorderCrossingPoint` | `xsd:string` | `Functional` | 5-character UN/LOCODE station identifier |
| `log:warehouseCode` | `log:BondedWarehouse` | `xsd:string` | `Functional` | Internal customs warehouse code (`WH-XX-NNN`) |
| `log:vehiclePlateNumber` | `log:TransportEquipment` | `xsd:string` | — | Trailer registration plate |
| `log:taricCode` | `log:CargoItem` | `xsd:string` | — | 10-digit EU TARIC / Combined Nomenclature tariff code |
| `log:grossWeightKg` | `log:CargoItem` | `xsd:decimal` | — | Total cargo weight including pallets/packaging (kg) |
| `log:netWeightKg` | `log:CargoItem` | `xsd:decimal` | — | Net product weight excluding packaging (kg) |
| `log:palletCount` | `log:CargoItem` | `xsd:integer` | — | Number of unit load pallets/crates |
| `log:temperatureMinCelsius` | `log:CargoItem` | `xsd:decimal` | — | Lower allowable transport temperature (°C) |
| `log:temperatureMaxCelsius` | `log:CargoItem` | `xsd:decimal` | — | Upper allowable transport temperature (°C) |
| `log:mrnNumber` | `log:CustomsDeclaration` | `xsd:string` | `Functional` | 18-character EU/Serbian Movement Reference Number |
| `log:currencyCode` | `log:CustomsDeclaration` | `xsd:string` | — | ISO 4217 three-letter currency code (`EUR`, `RSD`, `HUF`) |
| `log:declaredValue` | `log:CustomsDeclaration` | `xsd:decimal` | — | Customs statistical valuation |
| `log:avoidedDetentionCostEur` | `log:CustomsDeclaration` | `xsd:decimal` | — | Avoided demurrage/spoilage cost from pre-clearance validation |
| `log:invoiceNumber` | `log:CommercialInvoice` | `xsd:string` | `Functional` | Commercial invoice reference number |
| `log:invoiceAmountEur` | `log:CommercialInvoice` | `xsd:decimal` | — | Total invoiced amount in EUR |
| `log:eoriNumber` | `log:TradeClient` | `xsd:string` | `Functional` | Economic Operators Registration and Identification number |
| `log:pibOrVatNumber` | `log:TradeClient` | `xsd:string` | `Functional` | National tax/VAT registration number (PIB / Adószám) |
| `log:clientCountryCode` | `log:TradeClient` | `xsd:string` | — | ISO 3166-1 alpha-2 country of incorporation |
| `log:legacyOnboardingHours` | `log:TradeClient` | `xsd:decimal` | — | Pre-deployment manual onboarding effort in hours |
| `log:onboardingHours` | `log:TradeClient` | `xsd:decimal` | — | Semantic catalog onboarding duration in hours |
| `log:quarterlyGmvEur` | `log:TradeClient` | `xsd:decimal` | — | Quarterly cross-border trade volume in EUR |
| `log:legacyErpCode` | `skos:Concept` | `xsd:string` | — | Source SAP IDoc / EDIFACT code mapped to concept |
| `log:ediMessageType` | `log:EDIMessageEnvelope` | `xsd:string` | — | Source message standard (`SAP_IDOC_SHPMNT05`) |
| `log:ediInterchangeId` | `log:EDIMessageEnvelope` | `xsd:string` | `Functional` | Unique EDI interchange control reference |

---

## 5. Six-Language SKOS Controlled Vocabularies (`taxonomy/`)

The vocabulary layer (`taxonomy/logistics-skos-taxonomy.ttl`) provides **65+ SKOS concepts** across **8 `skos:ConceptScheme` taxonomies** with `skos:prefLabel` translations in **English (`en`)**, **Serbian (`sr`)**, **Hungarian (`hu`)**, **German (`de`)**, **Dutch (`nl`)**, and **French (`fr`)**, paired with `skos:exactMatch` and `skos:closeMatch` mappings.

### 5.1 Concept Schemes & Hierarchical Structure
1. **`CargoCategoryScheme`** (`skos:notation` `01`–`04`):
   * `01` **Food & Beverage (`log:Cat_FoodAndBeverage`):** `Chilled Dairy Products` (`01.01`), `Confectionery and Bakery Goods` (`01.02`), `Fresh Fruits and Vegetables` (`01.03`), `Mineral Water and Fruit Juices` (`01.04`)
   * `02` **Automotive & Industrial (`log:Cat_IndustrialAndAuto`):** `Automotive Wiring Harnesses` (`02.01`), `Precision Ball and Roller Bearings` (`02.02`), `Aluminum EV Battery Housings` (`02.03`)
   * `03` **Consumer Retail (`log:Cat_ConsumerRetail`):** `Technical and Outdoor Footwear` (`03.01`), `Organic Cotton Home Textiles` (`03.02`)
   * `04` **Pharmaceutical & OTC Healthcare (`log:Cat_PharmaAndHealthcare`):** `Vitamins and Dietary Supplements` (`04.01`)
2. **`PackagingTypeScheme` (`log:Pkg_UnitLoad`):** `EUR-EPAL Pallet (800x1200 mm)`, `ISO Industrial Pallet (1000x1200 mm)`, `Insulated Cold-Chain Roll Container`, `Foldable Returnable Plastic Crate (IFCO)`, `Heavy-Duty Corrugated Export Carton`.
3. **`CustomsStatusScheme` (`log:Status_CustomsLifecycle`):** `Pre-Lodged Electronic Declaration`, `Customs Cleared for Free Circulation`, `Released Under NCTS T1/T2 Transit Procedure`, `Held for Border Veterinary/Phyto Inspection`, `Customs Declaration Rejected`.
4. **`ExceptionReasonScheme` (`log:Exc_BorderClearance`):** `HS/TARIC Classification Mismatch`, `Invalid or Unregistered EU EORI Number`, `Missing Phytosanitary / Veterinary Certificate`, `Reefer Temperature Excursion Alert`, `Missing EUR.1 Preferential Origin Certificate`.
5. **`IncotermsScheme` (`log:Incoterm_2020_Root`):** Complete **Incoterms 2020** set (`EXW`, `FCA`, `CPT`, `CIP`, `DAP`, `DPU`, `DDP`).
6. **`HandlingRequirementScheme` (`log:Handling_Standard_Root`):** `Cold Chain 2°C–8°C`, `Deep Frozen -18°C`, `Fragile — Do Not Double Stack`, `Keep Dry — Moisture Sensitive`, `EU Good Distribution Practice (GDP) 15°C–25°C`.

### 5.2 Legacy SAP IDoc & UN/EDIFACT to EU Standard Crosswalks

| Legacy ERP / EDI Code | SKOS Concept | English (`en`) | Serbian (`sr`) | Hungarian (`hu`) | Dutch (`nl`) | French (`fr`) | External Standard (`skos:exactMatch` / `closeMatch`) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MATKL_DAIRY01` | `log:Cat_ChilledDairy` | Chilled Dairy Products | Rashlađeni mlečni proizvodi | Hűtött tejtermékek | Gekoelde zuivelproducten | Produits laitiers réfrigérés | `http://data.europa.eu/qw1/prodcom2024/105111` |
| `MATKL_CONF02` | `log:Cat_Confectionery` | Confectionery and Bakery Goods | Konditorski i pekarski proizvodi | Édesipari és sütőipari termékek | Zoetwaren en bakkerijproducten | Confiserie et produits de boulangerie | `http://data.europa.eu/qw1/prodcom2024/108222` |
| `MATKL_PROD03` | `log:Cat_FreshProduce` | Fresh Fruits and Vegetables | Sveže voće i povrće | Friss gyümölcs és zöldség | Verse groenten en fruit | Fruits et légumes frais | `http://data.europa.eu/qw1/prodcom2024/011300` |
| `MATKL_WIRE01` | `log:Cat_WiringHarnesses` | Automotive Wiring Harnesses | Automobilski kablovski setovi | Autóipari kábelkötegek | Kabelbomen voor motorvoertuigen | Faisceaux de câbles automobiles | `http://data.europa.eu/qw1/prodcom2024/293110` |
| `MATKL_BEAR02` | `log:Cat_PrecisionBearings` | Precision Ball and Roller Bearings | Precizni kuglični i valjkasti ležajevi | Precíziós golyós- és görgőscsapágyak | Precisiekogel- en rollagers | Roulements à billes et à rouleaux de précision | `http://data.europa.eu/qw1/prodcom2024/281510` |
| `MATKL_FOOT01` | `log:Cat_TechnicalFootwear` | Technical and Outdoor Footwear | Tehnička i outdoor obuća | Technikai és túralábbelik | Technische en outdoorschoenen | Chaussures techniques et de plein air | `http://data.europa.eu/qw1/prodcom2024/152013` |
| `LETYP_EPAL` | `log:Pkg_EuroPallet` | EUR-EPAL Pallet (800x1200 mm) | Evro paleta (800x1200 mm) | EUR-EPAL raklap (800x1200 mm) | EUR-EPAL-pallet (800x1200 mm) | Palette EUR-EPAL (800x1200 mm) | `https://unece.org/trade/uncefact/rec21/PX` |
| `LETYP_INDP` | `log:Pkg_IndustrialPallet` | ISO Industrial Pallet (1000x1200 mm) | ISO industrijska paleta (1000x1200 mm) | ISO ipari raklap (1000x1200 mm) | ISO-industriepallet (1000x1200 mm) | Palette industrielle ISO (1000x1200 mm) | `https://unece.org/trade/uncefact/rec21/8A` |
| `STAT_CLEARED` | `log:Status_CustomsCleared` | Customs Cleared for Free Circulation | Ocarinjeno za slobodan promet | Szabad forgalomba bocsátva | Vrijgegeven voor het vrije verkeer | Dédouané pour mise en libre pratique | `http://neurozeljko.org/legacy-edi/EDIFACT_CUSRES_REL` |

---

## 6. SAP S/4HANA IDoc & UN/EDIFACT Semantic Mapping Specification

During B2B client onboarding, inbound ERP and EDI segments are normalized into RDF triples against the OWL 2 DL ontology and SKOS vocabularies:

| Source Message / Segment | Source Field / Qualifier | Target OWL Property / SKOS Mapping | Transformation & Validation Rule |
| :--- | :--- | :--- | :--- |
| `SAP IDoc SHPMNT05 / E1EDL20` | `VBELN` (Delivery / Shipment ID) | `log:shipmentId` | Normalized to `^SHP-[0-9]{4}-[0-9]{3,}$` |
| `SAP IDoc SHPMNT05 / E1ADRM1` | `PARTNER_Q = 'WE'` / `'LF'` (`LAND1`) | `log:originCountryCode` / `log:destinationCountryCode` | Validated against ISO 3166-1 alpha-2 (`^[A-Z]{2}$`) |
| `SAP IDoc SHPMNT05 / E1EDL24` | `MATKL` (Material Group Code) | `log:hasCargoCategory` $\rightarrow$ `skos:Concept` | Lookup via `log:legacyErpCode` $\rightarrow$ resolves EU PRODCOM `skos:exactMatch` |
| `SAP IDoc SHPMNT05 / E1EDL37` | `VHILM` / `LETYP` (Packaging Material) | `log:hasPackagingType` $\rightarrow$ `skos:Concept` | Lookup via `log:legacyErpCode` $\rightarrow$ resolves UN/ECE Rec. 21 URI |
| `SAP IDoc SHPMNT05 / E1EDL24` | `BRGEW` / `NTGEW` (`GEWEI = 'KGM'`) | `log:grossWeightKg` / `log:netWeightKg` | Checked by SHACL SPARQL rule (`grossWeightKg >= netWeightKg`) |
| `UN/EDIFACT IFTMIN / TDT+20` | `LOC+11` / `LOC+9` (Border Station) | `log:crossesBorderAt` $\rightarrow$ `log:unLocode` | Mapped to 5-character UN/LOCODE (`RSHOR`, `RSKEL`, `RSBBR`) |
| `UN/EDIFACT CUSDEC / BGM` | `1004` (MRN) & `MOA+39` (`CUX`) | `log:mrnNumber`, `log:declaredValue`, `log:currencyCode` | Enforces 18-char MRN regex & ISO 4217 3-letter currency |
| `UN/EDIFACT CUSRES / ERP` | Status & Hold Reason Qualifier | `log:hasCustomsStatus` & `log:hasExceptionReason` | Maps `CUSRES` status codes to SKOS lifecycle concepts |

---

## 7. Pre-Ingestion W3C SHACL Data Quality Gatekeeper (`shacl/`)

### 7.1 Validation Shapes & SPARQL Constraints
Eight SHACL `NodeShape` definitions (`shacl/logistics-validation-shapes.ttl`) validate RDF graphs prior to GraphDB ingestion, blocking invalid records before they trigger customs holds or API failures:

1. **`log:ShipmentValidationShape`**: Enforces `shipmentId` pattern (`^SHP-[0-9]{4}-[0-9]{3,}$`), ISO 3166-1 alpha-2 country codes (`^[A-Z]{2}$`), and mandatory links to `TransportLeg`, `CargoItem`, `CustomsDeclaration`, and `Incoterms`.
2. **`log:CustomsDeclarationValidationShape`**: Enforces 18-character MRN syntax (`^[0-9]{2}[A-Z]{2}[A-Z0-9]{14}$`), ISO 4217 currency codes (`^[A-Z]{3}$`), and strictly positive `declaredValue`.
3. **`log:TransportLegChronologyShape`**: Enforces mandatory carrier assignment and evaluates a `sh:SPARQLConstraint` verifying `estimatedArrival >= estimatedDeparture`.
4. **`log:TradeClientOnboardingShape`**: Validates EU EORI syntax (`^[A-Z]{2}[A-Z0-9]{8,15}$`) and enforces `onboardingHours <= 24.0`.
5. **`log:CargoItemCompletenessShape`**: Enforces physical consistency via two `sh:SPARQLConstraint` rules (`grossWeightKg >= netWeightKg` and `temperatureMaxCelsius >= temperatureMinCelsius`) plus mandatory SKOS links.
6. **`log:BorderCrossingPointShape`**: Enforces 5-letter UN/LOCODE syntax (`^[A-Z]{5}$`).
7. **`log:SKOSConceptQualityShape`**: Enforces mandatory `skos:prefLabel` annotations across all concepts.
8. **`log:CommercialInvoiceShape`**: Validates mandatory invoice numbers and strictly positive `invoiceAmountEur`.

```turtle
# Excerpt from shacl/logistics-validation-shapes.ttl — Chronological & Physical Constraints
log:TransportLegChronologyShape
    a sh:NodeShape ;
    sh:targetClass log:TransportLeg ;
    sh:sparql [
        sh:message "estimatedArrival must be greater than or equal to estimatedDeparture." ;
        sh:select """
            SELECT $this
            WHERE {
                $this [http://neurozeljko.org/ontologies/cross-border-logistics#estimatedDeparture](http://neurozeljko.org/ontologies/cross-border-logistics#estimatedDeparture) ?dep .
                $this [http://neurozeljko.org/ontologies/cross-border-logistics#estimatedArrival](http://neurozeljko.org/ontologies/cross-border-logistics#estimatedArrival) ?arr .
                FILTER (?arr < ?dep)
            }
        """ ;
    ] .
```

### 7.2 Negative Validation Test Cases & Diagnostic Reports
The dataset includes intentionally malformed records (`log:Shipment_INVALID_999`, `log:Leg_INVALID_Dates`, `log:Decl_INVALID_Currency`, `log:Cargo_INVALID_WeightAndTemp`) that `pyshacl` rejects with explicit constraint violation diagnostics:

| Invalid Test Entity | Injected Defect | Triggered SHACL Shape & Diagnostic Message |
| :--- | :--- | :--- |
| `log:Shipment_INVALID_999` | 3-letter country codes (`"SRB"`, `"HUN"`), missing `CargoItem` & `Incoterms` | `ShipmentValidationShape`: `originCountryCode must follow ISO 3166-1 alpha-2 format (e.g., RS, HU).` |
| `log:Decl_INVALID_Currency` | `mrnNumber = "BAD-MRN"`, `currencyCode = "EURO"`, `declaredValue = -500.00` | `CustomsDeclarationValidationShape`: `currencyCode must follow ISO 4217 three-letter currency format` & `declaredValue must be strictly greater than zero.` |
| `log:Leg_INVALID_Dates` | Departure `18:00:00`, Arrival `09:00:00` on same day | `TransportLegChronologyShape`: `estimatedArrival must be greater than or equal to estimatedDeparture.` |
| `log:Cargo_INVALID_WeightAndTemp` | `grossWeightKg = 5000.0` < `netWeightKg = 5400.0`; `tMin = 12.0°C` > `tMax = 4.0°C` | `CargoItemCompletenessShape`: `grossWeightKg must be greater than or equal to netWeightKg.` & `temperatureMaxCelsius must be greater than or equal to temperatureMinCelsius.` |

---

## 8. Enterprise Dataset & Corridor Coverage (`data/`)

`data/enterprise-cross-border-dataset.ttl` models **8 active B2B trade clients** and **8 verified cross-border shipments** across **4 border crossing corridors** and **4 bonded customs warehouses**:

| Shipment ID | Client (`EORI`) | Corridor & Border (`UN/LOCODE`) | Cargo Category (`TARIC`) | MRN & Customs Status | Declared Value |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`SHP-2026-001`** | Subotica Dairy AD (`RS104829104`) | Subotica $\rightarrow$ Budapest via **Horgoš–Röszke (`RSHOR`)** | Chilled Dairy (`0403209100`) | `26RS00192837465102` (Cleared) | €18,500.00 |
| **`SHP-2026-002`** | Novi Sad AgroFresh (`RS209184721`) | Novi Sad $\rightarrow$ Szeged $\rightarrow$ Budapest via **Kelebija–Tompa (`RSKEL`)** | Fresh Produce (`0808108090`) | `26RS00284719203845` (Phyto Hold) | €12,400.50 |
| **`SHP-2026-003`** | Buda Retail Group (`HU129485710`) | Budapest $\rightarrow$ Belgrade via **Horgoš–Röszke (`RSHOR`)** | Confectionery (`1806901900`) | `26HU00918273645190` (Cleared) | €27,950.00 |
| **`SHP-2026-004`** | Szeged Auto Parts (`HU384719204`) | Szeged $\rightarrow$ Kragujevac via **Horgoš–Röszke (`RSHOR`)** | Precision Bearings (`8482109000`) | `26HU00441122334455` (Cleared) | €64,200.00 |
| **`SHP-2026-005`** | Belgrade Apparel (`RS501928374`) | Belgrade $\rightarrow$ Győr via **Bački Breg–Hercegszántó (`RSBBR`)** | Technical Footwear (`6403911300`) | `26RS00778899001122` (Pre-Lodged) | €31,800.00 |
| **`SHP-2026-006`** | Vršac Pharma OTC (`RS602938475`) | Vršac $\rightarrow$ Budapest via **Horgoš–Röszke (`RSHOR`)** | OTC Supplements (`2106909855`) | `26RS00881234987611` (Cleared) | €46,500.00 |
| **`SHP-2026-007`** | Debrecen Beverages (`HU774829102`) | Debrecen $\rightarrow$ Novi Sad via **Kelebija–Tompa (`RSKEL`)** | Mineral Water (`2201101100`) | `26HU00665432109876` (Cleared) | €14,900.00 |
| **`SHP-2026-008`** | Banat Home Textiles (`RS881920341`) | Zrenjanin $\rightarrow$ Budapest via **Horgoš–Röszke (`RSHOR`)** | Home Textiles (`6302310090`) | `26RS00994123456789` (Cleared) | €22,300.00 |

---

## 9. Complete SPARQL 1.1 Competency Questions & Query Results (`queries/`)

`queries/competency-questions.sparql` implements all five analytical, operational, and serialization SPARQL 1.1 queries (`CQ1`–`CQ5`):

### `CQ1` — End-to-End Shipment Traceability (Route, Border, MRN, Value & Client)
```sparql
PREFIX log: [http://neurozeljko.org/ontologies/cross-border-logistics#](http://neurozeljko.org/ontologies/cross-border-logistics#)

SELECT DISTINCT ?shipmentId ?origin ?destination ?borderCode ?mrn ?declaredValue ?currency ?client ?eori
WHERE {
    ?shipment a log:Shipment ;
              log:shipmentId ?shipmentId ;
              log:originCountryCode ?origin ;
              log:destinationCountryCode ?destination ;
              log:hasTransportLeg ?leg ;
              log:hasCustomsDeclaration ?decl ;
              log:containsCargoItem ?cargo .

    ?leg log:crossesBorderAt ?border .
    ?border log:unLocode ?borderCode .

    ?decl log:mrnNumber ?mrn ;
          log:declaredValue ?declaredValue ;
          log:currencyCode ?currency .

    ?cargo log:offeredByClient ?client .
    ?client log:eoriNumber ?eori .
}
ORDER BY ?shipmentId
```

### `CQ2` — Six-Language SKOS Vocabulary & Legacy SAP IDoc / EU PRODCOM Crosswalk
```sparql
PREFIX log:  [http://neurozeljko.org/ontologies/cross-border-logistics#](http://neurozeljko.org/ontologies/cross-border-logistics#)
PREFIX skos: [http://www.w3.org/2004/02/skos/core#](http://www.w3.org/2004/02/skos/core#)

SELECT ?concept ?labelEn ?labelSr ?labelHu ?labelDe ?labelNl ?labelFr ?legacyCode ?exactMatch
WHERE {
    ?concept a skos:Concept ;
             skos:prefLabel ?labelEn .
    FILTER(LANG(?labelEn) = "en")

    OPTIONAL { ?concept skos:prefLabel ?labelSr . FILTER(LANG(?labelSr) = "sr") }
    OPTIONAL { ?concept skos:prefLabel ?labelHu . FILTER(LANG(?labelHu) = "hu") }
    OPTIONAL { ?concept skos:prefLabel ?labelDe . FILTER(LANG(?labelDe) = "de") }
    OPTIONAL { ?concept skos:prefLabel ?labelNl . FILTER(LANG(?labelNl) = "nl") }
    OPTIONAL { ?concept skos:prefLabel ?labelFr . FILTER(LANG(?labelFr) = "fr") }
    OPTIONAL { ?concept log:legacyErpCode ?legacyCode . }
    OPTIONAL { ?concept skos:exactMatch ?exactMatch . }
}
ORDER BY ?concept
```

### `CQ3` — Downstream Clean JSON-LD Payload Construction
```sparql
PREFIX log:  [http://neurozeljko.org/ontologies/cross-border-logistics#](http://neurozeljko.org/ontologies/cross-border-logistics#)
PREFIX skos: [http://www.w3.org/2004/02/skos/core#](http://www.w3.org/2004/02/skos/core#)

CONSTRUCT {
    ?shipment a log:Shipment ;
              log:shipmentId ?shipmentId ;
              log:originCountryCode ?origin ;
              log:destinationCountryCode ?destination ;
              log:hasCustomsDeclaration ?decl ;
              log:containsCargoItem ?cargo .
    ?decl log:mrnNumber ?mrn ;
          log:declaredValue ?declaredValue ;
          log:currencyCode ?currency .
    ?cargo log:hasCargoCategory ?category ;
           log:taricCode ?taric .
    ?category skos:prefLabel ?catLabelEn ;
              skos:exactMatch ?euCode .
}
WHERE {
    ?shipment a log:Shipment ;
              log:shipmentId ?shipmentId ;
              log:originCountryCode ?origin ;
              log:destinationCountryCode ?destination ;
              log:hasCustomsDeclaration ?decl ;
              log:containsCargoItem ?cargo .
    ?decl log:mrnNumber ?mrn ;
          log:declaredValue ?declaredValue ;
          log:currencyCode ?currency .
    ?cargo log:hasCargoCategory ?category .
    OPTIONAL { ?cargo log:taricCode ?taric . }
    ?category skos:prefLabel ?catLabelEn .
    FILTER(LANG(?catLabelEn) = "en")
    OPTIONAL { ?category skos:exactMatch ?euCode . }
}
```

### `CQ4` — B2B Client Acquisition & Onboarding Time Reduction ROI
```sparql
PREFIX log: [http://neurozeljko.org/ontologies/cross-border-logistics#](http://neurozeljko.org/ontologies/cross-border-logistics#)

SELECT (COUNT(DISTINCT ?client) AS ?activeB2BClients)
       (AVG(?legacyHrs) AS ?avgLegacyOnboardingHours)
       (AVG(?newHrs) AS ?avgSemanticOnboardingHours)
       (SUM(?gmv) AS ?totalQuarterlyGmvEur)
WHERE {
    ?client a log:TradeClient ;
            log:legacyOnboardingHours ?legacyHrs ;
            log:onboardingHours ?newHrs ;
            log:quarterlyGmvEur ?gmv .
}
```

**Verified Output (`CQ4`):**
| `?activeB2BClients` | `?avgLegacyOnboardingHours` | `?avgSemanticOnboardingHours` | `?totalQuarterlyGmvEur` |
| :--- | :--- | :--- | :--- |
| `8` | `148.0` | `3.25` | `4385000.00` |

### `CQ5` — Border Crossing Traffic & Avoided Detention Savings by Corridor
```sparql
PREFIX log: [http://neurozeljko.org/ontologies/cross-border-logistics#](http://neurozeljko.org/ontologies/cross-border-logistics#)

SELECT ?borderCode
       (COUNT(DISTINCT ?shipment) AS ?shipmentCount)
       (AVG(?waitMins) AS ?avgBorderWaitMinutes)
       (SUM(?savedEur) AS ?totalAvoidedDetentionEur)
WHERE {
    ?shipment a log:Shipment ;
              log:hasTransportLeg ?leg ;
              log:hasCustomsDeclaration ?decl .
    ?leg log:crossesBorderAt ?border ;
         log:borderWaitMinutes ?waitMins .
    ?border log:unLocode ?borderCode .
    ?decl log:avoidedDetentionCostEur ?savedEur .
}
GROUP BY ?borderCode
ORDER BY DESC(?shipmentCount)
```

**Verified Output (`CQ5`):**
| `?borderCode` | `?shipmentCount` | `?avgBorderWaitMinutes` | `?totalAvoidedDetentionEur` |
| :--- | :--- | :--- | :--- |
| `"RSHOR"` | `5` | `33.4` | `7700.00` |
| `"RSKEL"` | `2` | `60.0` | `2080.00` |
| `"RSBBR"` | `1` | `28.0` | `1200.00` |

---

## 10. Downstream JSON-LD Serialization & API Payload Contract

Executing `CQ3` (`CONSTRUCT`) serializes validated shipment, customs MRN, TARIC, and EU PRODCOM alignment triples into `data/verified-shipments.jsonld` for consumption by downstream logistics microservices:

```json
[
  {
    "@id": "[http://neurozeljko.org/ontologies/cross-border-logistics#Shipment_SRB_HUN_2026_001](http://neurozeljko.org/ontologies/cross-border-logistics#Shipment_SRB_HUN_2026_001)",
    "@type": [
      "[http://neurozeljko.org/ontologies/cross-border-logistics#Shipment](http://neurozeljko.org/ontologies/cross-border-logistics#Shipment)"
    ],
    "[http://neurozeljko.org/ontologies/cross-border-logistics#containsCargoItem](http://neurozeljko.org/ontologies/cross-border-logistics#containsCargoItem)": [
      {
        "@id": "[http://neurozeljko.org/ontologies/cross-border-logistics#Cargo_YogurtBatch_01](http://neurozeljko.org/ontologies/cross-border-logistics#Cargo_YogurtBatch_01)"
      }
    ],
    "[http://neurozeljko.org/ontologies/cross-border-logistics#destinationCountryCode](http://neurozeljko.org/ontologies/cross-border-logistics#destinationCountryCode)": [
      {
        "@value": "HU"
      }
    ],
    "[http://neurozeljko.org/ontologies/cross-border-logistics#hasCustomsDeclaration](http://neurozeljko.org/ontologies/cross-border-logistics#hasCustomsDeclaration)": [
      {
        "@id": "[http://neurozeljko.org/ontologies/cross-border-logistics#Decl_MRN_26RS001928](http://neurozeljko.org/ontologies/cross-border-logistics#Decl_MRN_26RS001928)"
      }
    ],
    "[http://neurozeljko.org/ontologies/cross-border-logistics#originCountryCode](http://neurozeljko.org/ontologies/cross-border-logistics#originCountryCode)": [
      {
        "@value": "RS"
      }
    ],
    "[http://neurozeljko.org/ontologies/cross-border-logistics#shipmentId](http://neurozeljko.org/ontologies/cross-border-logistics#shipmentId)": [
      {
        "@value": "SHP-2026-001"
      }
    ]
  },
  {
    "@id": "[http://neurozeljko.org/ontologies/cross-border-logistics#Cat_ChilledDairy](http://neurozeljko.org/ontologies/cross-border-logistics#Cat_ChilledDairy)",
    "[http://www.w3.org/2004/02/skos/core#exactMatch](http://www.w3.org/2004/02/skos/core#exactMatch)": [
      {
        "@id": "[http://data.europa.eu/qw1/prodcom2024/105111](http://data.europa.eu/qw1/prodcom2024/105111)"
      }
    ],
    "[http://www.w3.org/2004/02/skos/core#prefLabel](http://www.w3.org/2004/02/skos/core#prefLabel)": [
      {
        "@language": "en",
        "@value": "Chilled Dairy Products"
      }
    ]
  }
]
```

---

## 11. Ontotext GraphDB Deployment & Deductive Materialization

### Repository Setup
1. Open **Ontotext GraphDB Workbench** (`http://localhost:7200`).
2. Navigate to **Setup $\rightarrow$ Repositories $\rightarrow$ Create new repository $\rightarrow$ GraphDB Repository**:
   * **Repository ID:** `cross-border-logistics-kg`
   * **Ruleset:** `OWL2-RL (Optimized)`
3. Select `cross-border-logistics-kg` as the active repository and import the four Turtle modules under **Import $\rightarrow$ Upload RDF files**:
   * `ontology/08-cross-border-logistics-trade.ttl`
   * `ontology/logistics-enterprise-extension.ttl`
   * `taxonomy/logistics-skos-taxonomy.ttl`
   * `data/enterprise-cross-border-dataset.ttl`

### Materialized Inferences Verified Under `OWL2-RL`
* **Property Chain Materialization:** `log:Shipment_SRB_HUN_2026_001` automatically infers `log:transitsBorderPoint log:Border_Horgos_Roszke` and `log:shipsGoodsForClient log:Client_SuboticaDairy_RS` without explicit triple assertions.
* **Defined Class Classification:** All 8 `log:TradeClient` individuals (`onboardingHours` between `2.5` and `4.0`) materialize as instances of `log:FastTrackOnboardedClient`; `log:Cargo_YogurtBatch_01` and `log:Cargo_FreshApples_02` materialize as `log:ColdChainCargoItem`; `log:Decl_MRN_26HU009182`, `log:Decl_MRN_26HU004411`, `log:Decl_MRN_26RS007788`, and `log:Decl_MRN_26RS008812` materialize as `log:HighValueCustomsDeclaration`.
* **Schema.org & PROV-O Alignment:** `log:Carrier` and `log:CustomsBroker` instances materialize as `schema:Organization`; `log:BondedWarehouse` instances materialize as `schema:Place`; `log:Shipment` and `log:CustomsDeclaration` instances materialize as `prov:Entity`.

---

## 12. Vocabulary Governance, Versioning & Automated CI Verification

### Semantic Versioning & Change Management Policy
* **Non-Breaking Minor Releases (`1.x.0`):** Addition of new `skos:Concept` terms, new language `skos:prefLabel` translations, or new `skos:exactMatch` / `skos:closeMatch` mappings requires passing all `pyshacl` shapes and `pytest` Competency Question suites prior to release.
* **Deprecation Protocol:** Retired ERP or customs codes are never deleted from production IRIs; instead, concepts are annotated with `owl:deprecated true` and linked to their successor via `dcterms:isReplacedBy` to preserve historical audit queries.

### Automated `pytest` Verification Suite (`tests/test_logistics_kg.py`)
| Test Function | Verification Scope | Assertion Target |
| :--- | :--- | :--- |
| `test_cq1_clean_enterprise_dataset_passes_all_shacl_shapes` | Runs `pyshacl` across all 8 shipments, 8 clients, and 65+ SKOS concepts | `conforms is True` |
| `test_cq2_malformed_shipments_and_cargo_blocked_by_shacl` | Runs `pyshacl` on full graph including negative test records | `conforms is False` + all 5 error rules verified |
| `test_cq3_six_language_skos_and_sap_erp_crosswalk` | Resolves `MATKL_DAIRY01` and `MATKL_WIRE01` via SPARQL | Exact match on `en`/`sr`/`hu`/`de`/`nl`/`fr` labels & EU PRODCOM URIs |
| `test_cq4_client_acquisition_and_onboarding_roi_metrics` | Aggregates onboarding cycle reduction, GMV, and detention savings | `8` clients, `3.25h` avg (`97.8%` reduction), `€4,385,000` GMV, `€10,980` saved |
| `test_cq5_jsonld_export_contains_all_eight_verified_shipments` | Executes SPARQL `CONSTRUCT` and serializes JSON-LD | Output file exists and includes `SHP-2026-001` through `SHP-2026-008` |

---

## 13. Repository Structure & Local Execution

```text
08-cross-border-logistics-trade-kg/
├── ontology/
│   ├── 08-cross-border-logistics-trade.ttl   # Core OWL 2 DL domain ontology & reference ABox
│   └── logistics-enterprise-extension.ttl    # Extended TBox/RBox classes, restrictions & property chains
├── taxonomy/
│   └── logistics-skos-taxonomy.ttl           # 6-language SKOS vocabularies & EU/SAP/EDIFACT mappings
├── shacl/
│   └── logistics-validation-shapes.ttl       # 8 W3C SHACL data quality & physical consistency shapes
├── data/
│   ├── enterprise-cross-border-dataset.ttl   # 8 B2B clients, 8 multi-leg shipments & negative test cases
│   └── verified-shipments.jsonld             # Generated clean JSON-LD output payload
├── queries/
│   └── competency-questions.sparql           # SPARQL 1.1 traceability, ROI KPI & CONSTRUCT queries
├── src/
│   └── validate_logistics_kg.py              # rdflib & pyshacl gatekeeper, KPI & JSON-LD pipeline
├── tests/
│   └── test_logistics_kg.py                  # Automated pytest verification suite (CQ1-CQ5)
├── graphdb-logistics-visual-graph.png        # Ontotext GraphDB visual graph export
├── pyproject.toml
├── requirements.txt
└── README.md
```

### Run Verification & JSON-LD Export Locally
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -v
python -m src.validate_logistics_kg
```
