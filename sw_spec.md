# Software Design Specification: Enterprise Architecture Platform (MyEA)
> Current project name: MyEA (formerly EAFlow). The name was changed for communication purposes, and the original v2.1 specification is kept. See the [additional note](MyEA_Advisor_Reference_Update_G13.md) for document status, usage rights and Exchange testing.

**ArchiMate® 4 File-First + TOGAF® 10 ADM & Templates + LLM MCP Synthesis Platform**

> **Document version:** 2.1 (Phase 1 Focus: TOGAF 10 ADM-Driven Data Collection, Analysis & Complete ArchiMate 4 Synthesis)  
> **Main reference standards in the Workspace:**
> - **Main database and model language:** **ArchiMate® 4 Specification** (folder `Archimate4/`)
> - **Standard steps and techniques for EA development:** **TOGAF® 10 ADM & ADM Techniques** (folder `TOGAF10/ADMTechnique/`, with details of each phase in `TOGAF10/EADeveopment/`)
> - **Supporting content of the TOGAF® 10 standard:** the structure of Architecture Content, Partitioning, Landscape, Repository, Capability & Governance and Core Concepts (folders `TOGAF10/ArchContent/`, `TOGAF10/ArchCapabilityGov/`, `TOGAF10/Concept/`)
> - **Templates for data collection and deliverables:** **TOGAF® Standard, 10th Edition Template Deliverables** (folder `TOGAF Standard, 10th Edition Template Deliverables/`)
> - **Architecture for AI synthesis:** **Model Context Protocol (MCP)** for working with an LLM in a structured and safe way

---

## Part 1: Vision, Scope and Design Principles (Vision, Scope & Core Design Pillars)

### 1.1 Problem and goals of the software
Large organizations face 4 main challenges when they develop their Enterprise Architecture (EA):
1. **The data is large in volume, scattered and complex.** It is held in documents (strategic plans, SOPs, TORs, security/PDPA policies), Inventory/CMDB tables, existing diagrams and the knowledge of individual people.
2. **Experts from many fields are needed (Multi-Disciplinary Experts).** They range from executives/strategists, Business Analysts, Data Architects, Application Architects and Infrastructure/Cloud Engineers to Security/Compliance Officers. Each group uses different language and has a different point of view.
3. **The Modeling language is a technical barrier (Notation Barrier).** Most experts are not familiar with the symbols and Metamodel rules of ArchiMate. Entering data directly into traditional Modeling tools is therefore slow and leads to errors.
4. **The domains are not consistent with each other (Cross-Domain Inconsistency).** Data from the different groups often has duplicate names (Synonyms), missing relationships (Orphan Elements) or conflicts.

### 1.2 Main concepts of the software design (4 Core Design Pillars)
1. **The ArchiMate® 4 File is the main database (File-First Single Source of Truth):**
   - Store the EA model of the whole organization as a standard **ArchiMate® 4 Model Exchange File (XML)**, following the Metamodel structure in the folder `Archimate4/`. This follows an international standard (Interoperability), avoids Vendor Lock-in and supports Git-style version control (Branch / Diff / PR / Audit Trail).
2. **The steps are driven by the TOGAF® 10 ADM & ADM Techniques standard (Phase 1 focus: Complete Baseline Synthesis):**
   - Use the **TOGAF® 10 Architecture Development Method (ADM)** process and the set of standard techniques in the folder `TOGAF10/ADMTechnique/` (with supporting content in `TOGAF10/`) as the **Workflow Engine** of the software. Software Phase 1 focuses on the **Architecture Capability Iteration** (Preliminary ↔ Phase A) and the **Baseline-First Architecture Development Iteration** (Phase B ↔ Phase C Data/App ↔ Phase D), together with **Requirements Management**.
   - Use the set of templates in the folder `TOGAF Standard, 10th Edition Template Deliverables/` as the standard structure for data collection. The aim is to synthesize the data into an ArchiMate 4 Baseline (As-Is) file that is complete and passes 100% of the Appendix B rules.
3. **The software is designed to be easy to understand (Intuitive, No-Jargon UX):**
   - Follow **ArchiMate 4 Principle 4 (*People over Tools*)** and **Principle 5 (*Communicating Architecture*)**. The complexity of the ArchiMate Notation is hidden in the background. Experts in each field work through Smart Forms, familiar table-style Catalogs/Matrices or an interactive conversation. The system then converts the input into ArchiMate 4 Concepts and creates Viewpoint Diagrams automatically.
4. **The system works with an LLM through MCP within controlled limits (Guardrailed LLM + MCP Synthesis):**
   - Design a **MyEA MCP Server** that connects the LLM to the ArchiMate 4 Core Engine. It helps to extract data from large numbers of documents, match duplicate entities, find conflicts between groups, create specific interview questions to collect missing data, and propose structures into a data staging area (**Staging-First + Human-in-the-Loop**). **The LLM must not overwrite the main ArchiMate file directly unless the change has passed the Metamodel rule check and has been approved by an expert.**

### 1.3 Scope of work by phase (Phased Scope Overview)

```mermaid
flowchart LR
    subgraph P1["Software Phase 1: TOGAF 10 ADM Baseline-First Synthesis (Main scope)"]
        A1["Architecture Capability Iteration\n(Preliminary ↔ Phase A)\nTailoring, Principles, Stakeholders, Vision"] --> A2["Architecture Development Iteration\n(Phase B ↔ C1 Data ↔ C2 App ↔ D Tech)\nBaseline-First Collection + ADM Techniques"]
        A2 --> A3["LLM + MCP Synthesis\n& Multi-Expert Review\n(Staging, Dedupe, Reconcile)"]
        A3 --> A4["Completeness Audit\n& Certified ArchiMate 4 File\n(Complete As-Is Baseline Plateau)"]
    end

    subgraph P2["Software Phase 2 (Future): Target & Transition Planning Iteration"]
        B1["ADM Phase B–D (Target & Gap)\n& Alternatives/Trade-Offs"] --> B2["ADM Phase E–F\nTransition Plateaus, Work Packages\n& Migration Plan"]
    end

    subgraph P3["Software Phase 3 (Future): Architecture Governance Iteration"]
        C1["ADM Phase G–H\nCompliance Review & Change Mgmt"] --> C2["Live CMDB / CI-CD Sync\n& Continuous EA"]
    end

    A4 --> B1
    B2 --> C1
```

---

## Part 2: Main Database Architecture on the ArchiMate® 4 File (ArchiMate 4 File-as-Database)

### 2.1 Storage structure of files and indexes (File-First Storage Architecture)
The ArchiMate 4 file must work as a real **main database (Single Source of Truth)**. It must also support large organizational data and fast queries from both the UI and the LLM MCP. For this reason, the system separates storage into 4 clear parts:

| Storage layer | File format / technology | Role |
| :--- | :--- | :--- |
| **1. Master Model Store (SSOT)** | **ArchiMate® 4 Exchange XML** (`.archimate4.xml`) + Git Version Control | The main database of the EA model for the whole organization (Elements, Relationships, Junctions, Multiplicity, Profiles, Views, Organizations). Every change must pass Validation and be Committed as a Snapshot whose Diff can be viewed later |
| **2. Derived Local Query Index (Ephemeral)** | Embedded Graph/SQLite + FTS5 + Vector Index (100% Rebuildable from the XML) | A fast-read index used to search, trace relationships as a Graph (k-hop / Impact Analysis), check Appendix B and send limited-scope context to MCP. **It is not the main data source** (it can be deleted and rebuilt from the XML at any time) |
| **3. Staging & Evidence Workspace** | JSON/SQLite Staging Queue + Document Store (PDF, DOCX, XLSX, Transcript) | The staging area for raw data, source documents, proposals extracted by the LLM (Draft Changesets), the list of Conflicts and the review history, before approval to write to the Master XML |
| **4. Template & Profile Registry** | JSON Schema (Mapping Rules between TOGAF 10 Templates ↔ ArchiMate 4) | Stores the structure of the data collection forms based on TOGAF 10, the list of Custom Profiles (Ch.14), the Specialization rules and the Appendix B Relationship Matrix rules |

### 2.2 ArchiMate® 4 Metamodel structure (refers to `Archimate4/`, covering all 7 Domains)
The software must support the new structure of **ArchiMate® 4 ("ArchiMate Hexagonion")**. This version changes from the earlier Layer system to **7 Domains** and brings Behavior/Role/Collaboration/Path together in the **Common Domain**. The main elements are as follows:

| ArchiMate 4 Domain | Color / code | Concrete Elements in the ArchiMate 4 standard | Role in Phase 1 EA data collection |
| :--- | :--- | :--- | :--- |
| **1. Motivation Domain** *(center of the Hexagonion)* | Purple (`M`) | `Stakeholder`, `Driver`, `Assessment`, `Goal`, `Outcome`, `Principle`, `Requirement`, `Meaning`, `Value` | Stores stakeholders, drivers, goals, outcomes, EA principles, requirements/constraints and the results of weakness/risk assessments |
| **2. Strategy Domain** | Orange (`S`) | `Resource`, `Capability`, `Value Stream`, `Course of Action` | Stores strategic plans, organizational Capabilities, value chains (Value Streams) and main resources |
| **3. Common Domain** *(new in ArchiMate 4)* | Warm gray (`C`) | **Active:** `Role`, `Collaboration`, `Path`<br>**Behavior:** `Service`, `Process`, `Function`, `Event`<br>**Composite:** `Grouping`, `Location` | **The key part of v4:** brings together behavior (`Service`, `Process`, `Function`, `Event`), `Role`, `Collaboration` and `Path` as shared elements that can be used across all domains (Specialization is used to show the specific type) |
| **4. Business Domain** | Yellow (`B`) | `Business Actor`, `Business Interface`, `Business Object`, `Product` | Stores the structure of organizational units/people/partners, business contact channels, business data (Conceptual) and the organization's products/services |
| **5. Application Domain** | Blue (`A`) | `Application Component`, `Application Interface`, `Data Object` | Stores information systems/applications, API/GUI Interfaces and logical data structures (Logical Data) |
| **6. Technology Domain** *(includes Physical)* | Green (`T`) | **Active:** `Node`, `Technology Interface`, `Device`, `System Software`, `Equipment`, `Facility`, `Communication Network`, `Distribution Network`<br>**Passive:** `Artifact`, `Material` | Stores IT infrastructure (Server, Cloud, OS, DBMS, Network, Software Artifact) and physical assets (buildings, IoT/OT devices, materials) |
| **7. Implementation & Migration Domain** | Pink (`I`) | `Work Package`, `Deliverable`, `Plateau` | In Phase 1, `Plateau` is used to identify the **Baseline (As-Is)** state and the projects now in progress (`Work Package` / `Deliverable`), in preparation for Phase 2 |

> [!IMPORTANT]
> **Important requirements that changed from ArchiMate 3.2 to ArchiMate 4 (refers to Appendix E.4):**
> The software must **not create Elements that have been removed** in ArchiMate 4 (`Business/App/Tech Interaction`, `Constraint`, `Contract`, `Gap`, `Representation`, `Implementation Event` and the separate types of `Business/App/Tech Process/Service/Function/Role/Collaboration`). It must replace them with a **Generic Element in the Common Domain** or a **Specialization Profile (Chapter 14)**, following the table below. It must also support **Multiplicity on relationships** (Section 5.6).

### 2.3 Relationships, Junctions, Multiplicity and Relationship Derivation (Chapter 5 & Appendix B)
1. **All 11 types of Relationships:**
   - **Structural:** `Composition`, `Aggregation`, `Assignment`, `Realization`
   - **Dependency:** `Serving`, `Access` (supports Access Type: Read / Write / Read-Write), `Influence` (supports Strength `+/-`), `Association` (supports Directed/Undirected)
   - **Dynamic:** `Triggering`, `Flow`
   - **Other:** `Specialization`
2. **Junctions:** Support `And-Junction` and `Or-Junction` to connect relationships of the same type (for example, a Process Flow with a conditional choice of path, or several Functions working together).
3. **Multiplicity (a new ArchiMate 4 feature — Section 5.6):** Every relationship (except at a Junction) supports Multiplicity at both ends (`n`, `*`, `n..m`). For example, `1` Application Component has `0..*` Data Objects. This is used to analyze the dependency load and the strictness of the data.
4. **Normative Validation & Derivation Engine (Section 5.8 & Appendix B):**
   - The system includes the complete **Appendix B Normative Relationship Matrix** to check that every relationship is valid before it is saved.
   - The system has a **Relationship Derivation Engine** that calculates indirect relationships automatically (for example, `Application Component` → `Assignment` → `Function` → `Realization` → `Service` → `Serving` → `Process` can be Derived as `Application Component` —*Serving*→ `Process`). This is used to create executive summary views and to do **Impact / Blast-Radius Analysis**.

### 2.4 Language Customization Mechanisms (Chapter 14)
The software uses the standard mechanisms of ArchiMate 4 Chapter 14 to extend the data without breaking the compatibility of the XML file:

#### A. Standard Predefined Profiles (Typed Attributes — Section 14.1)
All standard Data Types are supported (`String`, `Integer`, `Real`, `Boolean`, `Currency`, `Date`, `URL`, `Structure`, `List`). The system defines 5 basic Profile sets:

| Profile name | Linked Concepts | Main Attributes stored | Purpose |
| :--- | :--- | :--- | :--- |
| **`ProvenanceProfile`** *(required for every Concept)* | Every Element and Relationship | `source_docs` (List), `evidence_quote` (String), `togaf_template_ref` (String), `extracted_by` (`human`/`llm-mcp`), `confidence_score` (Real 0–1), `verified_by` (String), `verified_at` (Date), `approval_status` (`staging`/`verified`/`disputed`) | Traces the source of every piece of data created by the LLM or an expert |
| **`PrincipleProfile`** | `Principle` | `domain` (`Business`/`Data`/`App`/`Tech`), `statement` (String), `rationale` (String), `implications` (String) | Supports the standard fields from `TOGAF® Template - Architecture Principles.docx` |
| **`CapabilityAssessmentProfile`** | `Capability`, `Assessment` | `baseline_maturity` (Integer 1–5), `target_maturity` (Integer 1–5), `baseline_performance` (String), `future_aspiration` (String), `capacity_status` (String) | Supports the data from `TOGAF® Template - Capability Assessment.docx` |
| **`PortfolioHealthNFRProfile`** | `Application Component`, `Node`, `Device`, `System Software`, `Service` | `owner_unit` (String), `lifecycle_status` (`Active`/`Legacy`/`Retiring`/`Planned`), `criticality` (`Tier1`–`Tier4`), `sla_availability` (Real), `rto_hours` (Real), `rpo_hours` (Real), `fixed_cost` (Currency), `variable_cost` (Currency), `tech_debt_score` (Integer 1–5) | Stores system health, cost and NFR data for creating Heatmaps and analyzing the As-Is |
| **`RiskSecurityComplianceProfile`** | `Assessment`, `Requirement`, `Event`, `Data Object`, `Application Component` | `pdpa_classification` (`Public`/`Internal`/`Confidential`/`Sensitive-PII`), `severity` (Integer 1–5), `likelihood` (Integer 1–5), `compliance_frameworks` (List: `ISO27001`, `NIST-CSF`, `PDPA`, `Cybersecurity-Act`), `mitigation_owner` (String) | Supports analysis for cybersecurity and the personal data protection law |

#### B. Standard Concept Specializations (`«stereotype»` — Section 14.2)
To be consistent with ArchiMate 4, TOGAF 10 and the Risk & Security Overlay, the system defines the following standard set of Specializations:
- **Common Domain:** `Role` → `«Business Role»`; `Service` → `«Business Service»`, `«Application Service»`, `«Technology Service»`; `Process` → `«Business Process»`, `«Application Process»`, `«Technology Process»`; `Function` → `«Business Function»`, `«Application Function»`, `«Technology Function»`; `Event` → `«Business Event»`, `«Application Event»`, `«Technology Event»`, `«Threat Event»`, `«Loss Event»`
- **Business Domain:** `Business Actor` → `«Organization»`, `«Organizational Unit»`, `«Individual»`, `«Threat Agent»`; `Business Object` → `«Contract»`
- **Application & Technology Domains (TOGAF ABB/SBB):** `Application Component` → `«Logical Application Component»` (ABB), `«Physical Application Component»` (SBB); `Application Interface` → `«GUI»`, `«Application-to-Application Interface»`; `Node` → `«Logical Technology Component»` (ABB), `«Physical Technology Component»` (SBB); `Data Object`/`Artifact`/`Material` → `«Representation»`
- **Motivation & Migration:** `Driver` → `«Metric»`; `Goal` → `«Business Objective»`; `Assessment` → `«Risk»`, `«Vulnerability»`, `«Gap»`; `Principle` → `«Control Objective»`, `«Business Policy»`; `Requirement` → `«Constraint»`, `«Control Measure»`, `«Business Rule»`; `Deliverable` → `«Gap»`; `Work Package` → `«Program»`, `«Project»`; `Grouping` → `«Risk Domain»`, `«Data Store»`

### 2.5 Example of the Canonical ArchiMate 4 XML structure (Master File Snippet)
> **Team note (31 December 2026):** The example below is kept as in the original for reference. It cannot yet be used to exchange files with other tools because:
> - It does not declare `xmlns:xsi`, so an XML parser cannot read it.
> - No official XSD has been found yet for the namespace `archimate/4.0/`, and Arkidor rejects this namespace ([check result](EAFlow_Arkidor_Check_G13.md)).
> - `<profiles>`, `<profileRef>`, `sourceMultiplicity` and `targetMultiplicity` do not exist in Exchange XSD 3.1.
>
> The export file that passed the test with Archi uses the namespace `http://www.opengroup.org/xsd/archimate/3.0/` and stores ArchiMate 4 data in `<properties>`. See the [test results](MyEA_Evaluation_Toolkit_Update_G13.md).

```xml
<?xml version="1.0" encoding="UTF-8"?>
<model xmlns="http://www.opengroup.org/xsd/archimate/4.0/"
       identifier="id-model-org-ea-baseline">
  <name xml:lang="th">Enterprise Architecture Baseline — ชื่อองค์กร</name>
  <metadata>
    <schema>ArchiMate 4.0</schema>
    <togafAlignment>TOGAF Standard, 10th Edition</togafAlignment>
  </metadata>

  <elements>
    <!-- Common Domain Behavior + Specialization + Provenance Profile -->
    <element identifier="id-proc-001" xsi:type="Process">
      <name xml:lang="th">กระบวนการอนุมัติจัดซื้อจัดจ้าง</name>
      <profiles>
        <profileRef ref="prof-spec-business-process"/>
        <profileRef ref="prof-provenance">
          <attribute name="togaf_template_ref">Phase B - Process/Event/Control/Product Catalog</attribute>
          <attribute name="source_docs">["SOP-PROC-2026.pdf#p12"]</attribute>
          <attribute name="confidence_score">0.94</attribute>
          <attribute name="approval_status">verified</attribute>
          <attribute name="verified_by">ba.somchai@org.th</attribute>
        </profileRef>
      </profiles>
    </element>

    <!-- Application Component (SBB) + Health/NFR Profile -->
    <element identifier="id-app-001" xsi:type="ApplicationComponent">
      <name xml:lang="th">ระบบ ERP จัดซื้อจัดจ้าง (e-Procurement)</name>
      <profiles>
        <profileRef ref="prof-spec-physical-app-component"/>
        <profileRef ref="prof-portfolio-health">
          <attribute name="lifecycle_status">Active</attribute>
          <attribute name="criticality">Tier1</attribute>
          <attribute name="sla_availability">99.5</attribute>
        </profileRef>
      </profiles>
    </element>

    <!-- Baseline Plateau Aggregating As-Is Architecture -->
    <element identifier="id-plat-baseline" xsi:type="Plateau">
      <name xml:lang="th">Baseline Architecture (As-Is 2026)</name>
    </element>
  </elements>

  <relationships>
    <!-- ArchiMate 4 Serving Relationship with Multiplicity -->
    <relationship identifier="id-rel-001" xsi:type="Serving"
                  source="id-app-001" target="id-proc-001"
                  sourceMultiplicity="1" targetMultiplicity="1..*">
      <name xml:lang="th">รองรับกระบวนการจัดซื้อ</name>
    </relationship>
  </relationships>
</model>
```

---

## Part 3: Mapping TOGAF® 10 Data Collection Templates to ArchiMate® 4 (Data Collection Mapping Blueprint)

This part refers to all the templates in the folder `TOGAF Standard, 10th Edition Template Deliverables/`. The software will convert the structure of the Word documents (`.docx`) and the list of standard Artifacts into **Digital Intake Templates & Smart Catalogs/Matrices**. Experts can fill these in, or the LLM can extract data into them directly. The guiding principle is **"Just enough for the purpose"** (from `README.txt`): enable only the Templates that are needed for the organization's scope.

### 3.1 Mapping table: Phase 1 TOGAF 10 templates → ArchiMate 4 Concepts

| Template group / ADM Phase | Reference templates in `TOGAF Standard, 10th Edition Template Deliverables/` | Main data/tables to collect | Conversion into the ArchiMate® 4 Master File | Responsible experts |
| :--- | :--- | :--- | :--- | :--- |
| **1. Scope, Team and Principles**<br>*(Preliminary Phase)* | • `Request for Architecture Work.docx`<br>• `Business Principles, Goals, and Drivers.docx`<br>• `Architecture Principles.docx`<br>• `Organizational Model for Enterprise Architecture.docx`<br>• `Tailored Architecture Framework.docx`<br>• `Architecture Repository.docx` | • Sponsors, Mission, Business Goals, Drivers, Strategic Plans, Time Limits<br>• **Architecture Principles** table (Business/Data/App/Tech: Name, Statement, Rationale, Implications)<br>• Scope of Organizations, Maturity Assessment, **RACI Matrix**, Constraints Table (Severity/Likelihood/Mitigation)<br>• Scope of the selected Artifacts/Tools/Libraries | • `Stakeholder`, `Driver`, `Goal`, `Course of Action`<br>• `Principle` + `PrincipleProfile`<br>• `Business Actor «Organizational Unit»`<br>• `Role` + `Assignment «Responsibilities Assignment»` (RACI)<br>• `Assessment`, `Requirement «Constraint»`<br>• `Grouping` (Repository Libraries) | Executive Sponsor,<br>Chief Enterprise Architect |
| **2. Vision, Stakeholders and Readiness**<br>*(Phase A: Vision)* | • `Architecture Vision.docx`<br>• `Capability Assessment.docx`<br>• `Statement of Architecture Work.docx`<br>• `Communications Plan.docx`<br>• `Architecture Definition.docx` *(Baseline part)* | • **Stakeholder Map Matrix** (Stakeholders, Concerns, Viewpoints)<br>• Issues/Scenarios, Value Chain & Solution Concept<br>• **Business/IT/Architecture Capability Assessment** (Baseline vs Aspiration, Maturity, Capacity)<br>• **Metrics & KPIs Table**, Communication Matrix | • `Stakeholder`, `Driver`, `Assessment`, `Value Stream`, `Capability` + `CapabilityAssessmentProfile`<br>• `Driver «Metric»`, `Outcome`, `Requirement`<br>• `Plateau` ("Baseline As-Is") is the main Container of the model | Chief EA,<br>Strategy & Business Leads |
| **3. Business Architecture**<br>*(Phase B: Business)* | • `Architecture Deliverables Phases C and D.docx` *(Phase B Artifacts table)*<br>• `Architecture Requirements Specification.docx` | • **Catalogs:** Organization/Actor, Driver/Goal/Objective, Role, Business Service/Function, Location, Process/Event/Control/Product, Contract/Measure, Business Capabilities, Value Stream & Stages<br>• **Matrices:** Business Interaction, Actor/Role, Value Stream/Capability, Strategy/Capability, Capability/Organization | • `Business Actor`, `Business Interface`, `Business Object` (`«Contract»`), `Product`<br>• Common Domain: `Role «Business Role»`, `Service «Business Service»`, `Function «Business Function»`, `Process «Business Process»`, `Event «Business Event»`, `Location`, `Collaboration`<br>• `Capability`, `Value Stream`, `Requirement «Control Measure»`<br>• Relationships: `Assignment`, `Serving`, `Flow`, `Triggering`, `Realization`, `Composition` | Business Analyst,<br>Process Owners |
| **4. Data Architecture**<br>*(Phase C1: Data)* | • `Architecture Deliverables Phases C and D.docx` *(Phase C Data table)* | • **Catalog:** Data Entity / Data Component Catalog (with Data Classification / PDPA)<br>• **Matrices:** Data Entity/Business Function Matrix, Application/Data Matrix (CRUD)<br>• Conceptual/Logical Data, Data Dissemination, Data Security, Data Lifecycle | • `Business Object` (Conceptual) ←*Realization*— `Data Object` (Logical) ←*Realization*— `Artifact` (Physical)<br>• Relationships: `Access` (Read/Write/CRUD + Multiplicity), `Flow`, `Association`<br>• `RiskSecurityComplianceProfile` (PDPA / Sensitivity) | Data Architect,<br>Data Steward / DPO |
| **5. Application Architecture**<br>*(Phase C2: Application)* | • `Architecture Deliverables Phases C and D.docx` *(Phase C App table)*<br>• `Architecture Requirements Specification.docx` *(App Service Contracts, Interoperability)* | • **Catalogs:** Application Portfolio Catalog (Owner, Lifecycle, Criticality, Cost, SLA), Interface Catalog (API, Protocol, Format, Auth)<br>• **Matrices:** Application/Organization, Role/Application, Application/Function, Application Interaction | • `Application Component` (`«Logical»`/`«Physical»`) + `PortfolioHealthNFRProfile`<br>• `Application Interface` (`«GUI»`/`«A2A»`), `Service «Application Service»`, `Function «Application Function»`, `Process «Application Process»`<br>• Relationships: `Serving`, `Flow`, `Assignment`, `Realization`, `Composition` | Application / Solution Architect |
| **6. Technology and Physical Architecture**<br>*(Phase D: Technology)* | • `Architecture Deliverables Phases C and D.docx` *(Phase D Tech table)* | • **Catalogs:** Technology Standards Catalog, Technology Portfolio Catalog (Compute, OS, Middleware, DB, Cloud, Network, OT/Physical)<br>• **Matrix:** Application/Technology Matrix<br>• Environments & Locations (Prod/DR/Cloud/On-Prem), Platform Decomposition, Network & Communications | • `Node` (`«Logical»`/`«Physical»`), `Device`, `System Software`, `Communication Network`, `Technology Interface`, `Artifact`, `Equipment`, `Facility`, `Distribution Network`, `Material`<br>• Common Domain: `Path`, `Location`, `Service «Technology Service»`, `Function «Technology Function»`<br>• Relationships: `Realization` (`Artifact`/`Node` → `Application Component`), `Serving`, `Assignment`, `Composition` | Infrastructure / Cloud / Network Engineer |
| **7. Requirements, Security and Governance**<br>*(Requirements Mgmt + Security Overlay)* | • `Architecture Requirements Specification.docx`<br>• `Compliance Assessment.docx` *(8 Technical & Security Checklists for assessing the Baseline)* | • Requirements Catalog (Success Measures, Business/App Contracts, Interoperability, ITSM, Constraints, Assumptions)<br>• Security Checklists (IAM, Data Protection, Network Security, Risk Register) | • `Requirement` (`«Constraint»`, `«Control Measure»`), `Principle «Control Objective»`, `Assessment` (`«Risk»`, `«Vulnerability»`), `Event «Threat Event»`, `Grouping «Risk Domain»`<br>• `RiskSecurityComplianceProfile` | Security Architect,<br>Compliance / PDPA Officer |

> [!NOTE]
> **TOGAF 10 templates for Phase 2 and Phase 3 (support extension on the same ArchiMate 4 file):**
> `Architecture Roadmap.docx`, `Implementation and Migration Plan.docx`, `Architecture Building Blocks.docx`, `Solution Building Blocks.docx`, `Architecture Contract.docx`, `Implementation Governance Model.docx`, `Change Request.docx`, and `Requirements Impact Assessment.docx` will be enabled in Phase 2–3. They will build on the Baseline Plateau that is completed in Phase 1.

---

## Part 4: Overall Software System Architecture (High-Level System Architecture)

```mermaid
flowchart TB
    subgraph UX["1. Presentation & Intuitive Role-Based UX Layer"]
        U1["Guided Intake & Smart Import\n(TOGAF 10 Forms + Doc Upload)"]
        U2["Plain-Language Catalogs\n& Cross-Domain Matrices"]
        U3["AI Synthesis & Conflict\nReview Workbench (HITL)"]
        U4["Completeness Dashboard\n& Auto Viewpoint Explorer"]
    end

    subgraph COLLAB["2. Multi-Expert Collaboration & Workflow Layer"]
        C1["Role-Based Workspace\n& RBAC per Domain"]
        C2["Staging & Approval Gate\n(Draft → Review → Commit)"]
        C3["Smart Questionnaire &\nSME Assignment Tracker"]
    end

    subgraph MCP["3. MyEA MCP Server & LLM Synthesis Layer"]
        M1["MCP Resources\n(Scoped Subgraphs & Schema)"]
        M2["MCP Tools\n(Extract, Validate, Resolve, Audit)"]
        M3["MCP Prompts\n(6 Domain Expert Personas)"]
        M4["LLM Gateway\n(Private/Local or Cloud LLM\n+ PII Redaction)"]
    end

    subgraph CORE["4. ArchiMate 4 Core Engine"]
        E1["ArchiMate 4 XML\nParser & Atomic Writer"]
        E2["Appendix B Metamodel\n& Multiplicity Validator"]
        E3["Entity Resolution &\nConflict Detector"]
        E4["Derivation, Completeness\n& Impact Engine"]
        E5["Template-to-ArchiMate\nBi-Directional Mapper"]
    end

    subgraph STORE["5. Storage & Integration Layer"]
        S1[("Master ArchiMate 4 XML\n+ Git Version History\n(Single Source of Truth)")]
        S2[("Derived Local Index\nGraph / SQLite FTS / Vector")]
        S3[("Staging & Evidence Store\n(Docs, Drafts, Audit Logs)")]
        S4["Import/Export Connectors\n(Archi XML, DOCX, XLSX,\nCMDB, OpenAPI, SQL)"]
    end

    UX --> COLLAB
    UX <--> MCP
    COLLAB --> CORE
    MCP <--> M4
    MCP --> CORE
    CORE --> S1
    CORE <--> S2
    COLLAB <--> S3
    CORE <--> S4
    S1 -.->|"Deterministic Rebuild"| S2
```

---

## Part 5: Design for Working with an LLM through MCP (LLM + MCP Synthesis Architecture)

An organization's EA data is large, complex and spread among experts in many fields. Uploading files directly to a general LLM often leads to problems: a full Context Window, Hallucination that creates relationships that break the standard, duplicate entity names, and existing data being overwritten without anyone noticing. The **MyEA MCP Server** is therefore designed with a **Guardrailed & Staging-First** architecture.

### 5.1 Key design principles of the MyEA MCP Server
1. **Staging-First, Never Direct Blind Write:** The LLM can propose creating/editing Elements and Relationships only in the **Staging Area**. It must attach `evidence_quote`, `source_doc` and `confidence_score` every time. Writing to the main ArchiMate 4 file requires confirmation by an expert (Human-in-the-Loop) or passing a defined Automated Policy Gate.
2. **Deterministic Metamodel Guardrails:** Every `propose_element` and `propose_relationship` command that the LLM calls through MCP is checked immediately by the **Appendix B Validator**. If the LLM proposes a relationship that breaks the ArchiMate 4 rules (or uses an old v3.2 Element that has been removed), the MCP Server rejects it. It also returns an Error Hint that suggests the correct ArchiMate 4 form, so that the LLM can correct itself (Self-Correction Loop).
3. **Context Window Optimization for large organizations:** The LLM does not load the whole ArchiMate XML file into the Prompt. It gets data through MCP by **Scoped Retrieval**:
   - **Domain Slice:** Get only the Elements in the domain being worked on.
   - **k-Hop Subgraph Traversal:** Get only the surrounding nodes that are linked to the system/process being analyzed (for example, a 2-hop neighborhood).
   - **Semantic Similarity Search:** Search for Elements with a similar name or meaning before proposing a new one, to prevent duplicate data (Deduplication).
4. **LLM-Agnostic & Open MCP Standard:** Connections can come from the **Built-in Web AI Co-pilot** inside the software and from **External MCP Clients** (such as Claude Desktop, Cursor, Antigravity, Enterprise Internal AI Agent), using the same RBAC permissions.

### 5.2 MCP Resources specification (providing data context as Read-Only)

| Resource URI | Data returned to the LLM | Purpose of use |
| :--- | :--- | :--- |
| `archimate://model/overview` | Overview of the model: number of Elements/Relationships in each Domain, Completeness Score, list of Plateaus | Lets the LLM understand the context and current state of the organization's EA with as few Tokens as possible |
| `archimate://model/domain/{domain}` | List of Elements, Specializations and relationships within the given domain (`motivation`, `strategy`, `common`, `business`, `application`, `technology`, `implementation`) | Used when a domain expert wants to synthesize data in their own domain |
| `archimate://model/element/{id}/neighborhood?hops=2` | Element details with Profile Attributes, Evidence Citations and the surrounding relationships within `k` hops | Used to check impact, check for conflicts and fill in cross-domain relationships |
| `archimate://model/partition/{partition_id}` | The scope and Elements of one defined Architecture Partition only (following `TOGAF10/ArchContent/4. Architecture Partitioning`), for example by business line or organizational unit | Helps several teams and the LLM do synthesis work in parallel in a large organization without conflicts |
| `archimate://schema/archimate4-rules` | ArchiMate 4 Metamodel rules, the list of Concrete Elements, the Specializations enabled by the organization and the Appendix B rules | Prevents the LLM from confusing ArchiMate 3.2 with 4.0 |
| `togaf://adm/phase/{phase_id}` | Standard steps, Inputs/Outputs and the set of ADM techniques (`TOGAF10/ADMTechnique/`) for the current ADM phase | Guides the LLM Co-pilot to follow the standard TOGAF 10 ADM steps systematically |
| `archimate://templates/togaf10/{template_id}` | Field structure, tables and definitions of the selected TOGAF 10 data collection template | Used to guide the LLM to extract data from raw documents for every field in the template |
| `archimate://staging/pending` | List of Draft Changesets waiting for approval, list of Conflicts and list of data that is still missing (Missing Links) | Lets the Chief EA or a Reconciler Agent help to analyze and close the gaps |

### 5.3 MCP Tools specification (a set of Deterministic tools)

| Category | MCP Tool name | Main parameters (Inputs) | Operation and Guardrails (Outputs) |
| :--- | :--- | :--- | :--- |
| **1. Ingestion & Extraction** | `ingest_source_document` | `file_path`, `doc_type`, `domain_hint`, `owner_role` | Extracts text/tables from PDF, DOCX, XLSX, CSV, OpenAPI, SQL, and creates a Chunk Index and Citation numbers (`doc_id#page/row`) |
| | `parse_togaf_template_input` | `template_id`, `structured_payload` | Converts data from a Smart Form / Excel file filled in from a TOGAF 10 template, so that it is ready to be extracted into ArchiMate 4 |
| **2. Entity Resolution & Reconciliation** | `search_existing_elements` | `query`, `domain?`, `element_type?`, `top_k` | Runs a Hybrid search (Keyword + Semantic) for an existing entity that may be the same one, before a new one is created (for example, "SAP accounting system" vs "SAP ERP") |
| | `detect_duplicates_and_conflicts` | `staging_batch_id` | Detects different names for the same thing (Synonyms) and data that conflicts between documents/experts (for example, the business side says system A is no longer used, but the IT side says it is still Active), and creates a Conflict Ticket |
| | `propose_entity_merge` | `source_ids[]`, `canonical_id`, `rationale` | Proposes merging duplicate entities and moving all their relationships and Evidence to the main entity (waits for approval) |
| **3. Guardrailed Staging & Commit** | `propose_element` | `type`, `name`, `specialization?`, `profiles`, `evidence_refs[]`, `confidence` | Checks that it is a valid ArchiMate 4 Concrete Element + checks the Profile Attribute Types → saves it to the Staging Queue (returns a `staging_id` or a Validation Error) |
| | `propose_relationship` | `rel_type`, `source_id`, `target_id`, `source_mult?`, `target_mult?`, `access_type?`, `evidence_refs[]` | **Checks the Appendix B Normative Matrix + Multiplicity Syntax** immediately. If a rule is broken, it returns the list of Relationship Types allowed between this pair so that the LLM can correct it |
| | `commit_approved_changeset` | `changeset_id`, `approver_id`, `commit_message` | *(Can be called only after passing the Human Approval Gate)* Checks the consistency of the whole set → makes an Atomic write to the Master ArchiMate 4 XML → creates a Git Commit → updates the Local Index |
| **4. Completeness, ADM Techniques & Analysis** | `run_adm_technique` | `technique` (`principles_check`, `stakeholder_power_grid`, `btep_readiness`, `risk_assessment`, `interoperability_audit`, `pattern_match`), `scope` | Runs an analysis based on the standard techniques in `TOGAF10/ADMTechnique/` on the data in the model, such as assessing initial/residual risk, checking Interoperability between systems or grouping stakeholders in the Stakeholder Power Grid |
| | `run_completeness_audit` | `scope_domain?`, `adm_phase?`, `quality_gate_profile` | Runs the completeness rules in every dimension: Orphan Elements, Missing Cross-Domain Links, Uncited Elements, Unresolved Conflicts → returns a Score Card and a list of gaps |
| | `generate_sme_followup_questions` | `audit_report_id`, `target_role` | Analyzes where data is missing or conflicting, then creates a set of specific questions in simple language (Plain Thai) to send to the experts in each group |
| | `derive_relationships_and_impact` | `element_id`, `direction`, `max_depth` | Uses the **ArchiMate 4 Section 5.8 Derivation** rules to calculate indirect relationships and analyze the Blast Radius across domains |
| **5. View & Export** | `generate_viewpoint_projection` | `viewpoint_id`, `plateau_id`, `heatmap_attr?` | Creates a View definition (Layout + Filter based on the Appendix C Viewpoints), such as Layered, Capability Map, Application Cooperation |
| | `export_deliverables` | `format` (`archimate4_xml`, `togaf_docx`, `excel_catalogs`, `asis_markdown`) | Exports a standard ArchiMate 4 file, or creates TOGAF 10 template documents / an As-Is report from the data in the Master File |

### 5.4 MCP Prompts for experts in several fields (Multi-Expert Synthesis Personas)
The software provides specialized **MCP Prompt Templates** for 6 roles. Their purpose is to let the LLM act as a Co-pilot that synthesizes data accurately together with the experts in each field:

1. **`prompt_strategy_motivation_synthesizer` (for executives / the strategy team):** Extracts `Stakeholder`, `Driver`, `Goal`, `Outcome`, `Principle`, `Capability`, `Value Stream` from the organization's strategic plan, and helps with interviews to assess Capability Maturity.
2. **`prompt_business_analyst_synthesizer` (for the Business Analyst / Process Owner):** Extracts `Business Actor`, `Role «Business Role»`, `Process «Business Process»`, `Service «Business Service»`, `Business Object`, `Product` from SOP manuals and organization charts, and matches Actor/Role and Value Stream/Capability.
3. **`prompt_app_data_synthesizer` (for the Application & Data Architect):** Extracts `Application Component`, `Application Interface`, `Data Object`, `Access` (CRUD) and `Flow` from the Application Inventory, OpenAPI/Swagger, ER Diagrams and Integration documents.
4. **`prompt_tech_physical_synthesizer` (for the Infrastructure / Cloud / OT Engineer):** Extracts `Node`, `Device`, `System Software`, `Communication Network`, `Facility`, `Equipment`, `Artifact` and `Path` from the CMDB, Cloud IaC (Terraform/K8s) and Network Diagrams, and makes the Application-to-Technology links.
5. **`prompt_security_compliance_synthesizer` (for the Security / PDPA Officer):** Extracts `Assessment «Risk»/«Vulnerability»`, `Event «Threat Event»`, `Principle «Control Objective»`, `Requirement «Control Measure»`, and assigns PDPA data confidentiality levels to `Data Object` and `Application Component`.
6. **`prompt_chief_ea_reconciler` (for the Chief Enterprise Architect):** Checks the overall picture across domains (Cross-Domain Traceability), proposes solutions to conflicts between groups, manages Entity Deduplication and summarizes the plan for the next round of data collection until the Definition of Done is met.

### 5.5 How the experts, the LLM and the MCP Server work together (Sequence Flow)

```mermaid
sequenceDiagram
    actor SME as Domain Expert (SME)
    participant UI as MyEA Web UI
    participant LLM as LLM Co-pilot
    participant MCP as MyEA MCP Server
    participant Core as ArchiMate 4 Core Engine
    participant XML as Master ArchiMate 4 XML

    SME->>UI: 1. Upload documents (SOP/CMDB/Excel) or fill in a Smart Form
    UI->>MCP: 2. Call ingest_source_document + select a Domain Prompt
    MCP->>LLM: 3. Send document content + Scoped Context (from Resources)
    LLM->>MCP: 4. Call search_existing_elements (check for duplicates before creating)
    MCP-->>LLM: Return a list of similar existing Elements
    LLM->>MCP: 5. Call propose_element / propose_relationship (attach Evidence)
    MCP->>Core: 6. Check ArchiMate 4 rules (Appendix B + Multiplicity + Profile)
    alt Breaks ArchiMate 4 rules
        Core-->>MCP: Validation Error + the correct rule
        MCP-->>LLM: Return an Error Hint so that the LLM corrects it automatically (Self-Correction)
    else Valid under the standard
        Core-->>MCP: Save to the Staging Queue + check for Conflicts
        MCP-->>UI: Show the Draft Changeset with Evidence Citation & Diff
    end
    SME->>UI: 7. Review, edit and click Approve (Human-in-the-Loop)
    UI->>MCP: 8. Call commit_approved_changeset
    MCP->>Core: 9. Atomic Patch + Git Commit + Refresh Local Index
    Core->>XML: Save the ArchiMate 4 Master File
    Core-->>UI: Update the Completeness Score & Auto-Generated Views
```

---

## Part 6: User Experience Design That Is Easy to Understand (Intuitive UX/UI & Multi-Expert Collaboration)

Experts in each field do not know the ArchiMate language. To solve this problem, the software uses **Progressive Disclosure (complexity is shown according to the user's level)**. The interface has 3 levels, and all of them read and write the same ArchiMate 4 file:

### 6.1 Levels of user experience (3-Tier Progressive UX)

| User level | Target group | What users see and interact with (No-Jargon vs Expert) | Conversion to ArchiMate 4 in the background |
| :--- | :--- | :--- | :--- |
| **Tier 1: Guided Intake & Conversational Mode** | Executives, Process Owners, system owners, legal/PDPA team | • **Question forms in plain language** based on the TOGAF 10 templates (no ArchiMate technical terms)<br>• **AI Interview Chat:** Answer questions in natural Thai, or upload Word/PDF/Excel files so that the AI helps to fill in the form<br>• **One-Click Fact Check:** Click "Correct / Edit / Incorrect" on cards that summarize the data extracted by the AI | The system and MCP convert the answers into Elements, Specializations, Relationships and Provenance Attributes automatically |
| **Tier 2: Smart Catalogs, Matrices & Viewpoints** | Business Analyst, Data / App / Tech / Security Architect | • **Smart Catalog Grid (similar to Excel/Airtable):** Filter, search and edit data in sets (Bulk Edit), with warning colors on fields that are still missing<br>• **Interactive Cross-Domain Matrix:** A table with tick boxes for matching relationships (such as App vs Data CRUD, App vs Tech, Actor vs Role), with AI Auto-Suggest<br>• **Auto-Generated Viewpoint Gallery:** View standard diagrams that are created automatically, and switch between Heatmaps (Cost, Tech Debt, Criticality, PDPA Risk) | Each row in a Catalog = Element; each cell in a Matrix = Relationship (Appendix B is checked in Real-time) |
| **Tier 3: Chief EA Workbench & Model Inspector** | Chief Enterprise Architect, Lead EA Modeler | • **Interactive ArchiMate 4 Graph Canvas** (shows the standard ArchiMate 4 symbols for every domain, Multiplicity, Nesting)<br>• **Conflict Resolution & Diff Console** (compares conflicting data between groups + Git History)<br>• **Schema / Appendix B Audit Console & Raw XML Inspector** | Controls the Master ArchiMate 4 XML and Tailoring Profiles/Specializations, and approves the Baseline Freeze |

### 6.2 Main screens and features of the software in Phase 1 (5 Core Screens)
1. **Project Setup & Tailoring Wizard:** Select the organization's scope, turn on/off the sets of TOGAF 10 templates and ArchiMate 4 Profiles to use ("Just enough for the purpose"), and assign the expert team for each domain.
2. **Smart Import & AI Interview Hub:** An area to drag and drop existing document/table/diagram files, or to open conversation mode so that the AI collects data by interview, one topic at a time. Progress is shown as a Checklist.
3. **Synthesis & Conflict Review Workbench (HITL Center):**
   - Shows the proposal cards from the AI in 3 tabs: **New Proposals**, **Potential Duplicates**, and **Cross-Domain Conflicts**.
   - When the user clicks an item, the system opens the **Side-by-Side Evidence Viewer**. It highlights the sentences/rows in the source document that the AI cites, so that the expert can check and approve the item within a few seconds.
4. **Completeness Dashboard & Targeted Follow-up Queue:**
   - Shows a completeness gauge for each domain (Motivation, Strategy, Business, Data, Application, Technology, Security) and the Cross-Domain Traceability score.
   - The **"Create a question set to collect more data"** button: the system uses MCP to create a list of specific questions (for example, *"The Billing Core system has no data yet on which Server/Cloud it is installed on and which parts of the customer data it accesses"*). It then Assigns them to the relevant experts, who answer through a link to a short form.
5. **Auto-Generated Viewpoint & Visual Explorer (refers to Chapter 13 & Appendix C):**
   - Creates views automatically from the ArchiMate 4 file, so they do not have to be redrawn by hand every time. It covers the main views in Phase 1:
     - *Motivation & Strategy:* Stakeholder View, Motivation View, Capability Map View, Value Stream View
     - *Business:* Organization View, Business Process Cooperation View, Product View
     - *Application & Data:* Application Structure View, Application Usage View, Application Cooperation View, Information Structure View
     - *Technology & Cross-Domain:* Technology View, Technology Usage View, Physical View, **Layered Overview View** (an overview that links every domain on one page)

---

## Part 7: EA Development Steps Based on the TOGAF® 10 ADM Standard, ADM Techniques and Completeness Criteria

The software uses the **TOGAF® 10 Architecture Development Method (ADM)** process, together with the set of standard techniques in the folder `TOGAF10/ADMTechnique/` and the supporting documents in the folder `TOGAF10/`, as the **core of the Workflow Engine**. The aim is for the organization's EA development to be systematic, checkable and repeatable in practice (Iterative).

### 7.1 Using ADM Iteration Cycles and Architecture Partitioning in Phase 1
This section refers to the documents `TOGAF10/ADMTechnique/2. Applying Iteration to the ADM` and `TOGAF10/ArchContent/3–4` (Architecture Landscape & Partitioning):
1. **Dividing the work into cycles (ADM Iteration Cycles):**
   - **Cycle 1 — Architecture Capability Iteration (Preliminary ↔ Phase A):** Define the organization's scope, the EA team, Architecture Principles, Stakeholder Map, Capability/Readiness Assessment and Architecture Vision.
   - **Cycle 2 — Baseline-First Architecture Development Iteration (Phase B ↔ Phase C1 Data ↔ Phase C2 App ↔ Phase D Tech):** Collect data and synthesize the current architecture (Baseline Architecture). Repeat this and link across domains until the result is complete and consistent *(Software Phase 1 stops at Baseline Freeze & Certification. Target/Gap will be added in Software Phase 2)*.
   - **Requirements Management (center of the ADM):** Runs in parallel through every phase to record requirements, constraints and the impact of changes.
2. **Dividing the scope for large organizations (Architecture Partitioning & Landscape Levels):**
   - Supports dividing the model into **Partitions** (for example, by business line, Capability group or organizational unit). It also classifies the level of detail by the 3 levels of the **Architecture Landscape** (**Strategic**, **Segment**, **Capability**). This lets several expert teams and the LLM MCP synthesize data in parallel and then merge it (Integrate) into the same ArchiMate 4 Master File without conflicts.

```mermaid
flowchart TD
    subgraph RM["Requirements Management (control center through every phase)"]
        REQ["Requirements Catalog & Impact Tracker\n(continuously collects requirements, constraints, Assumptions)"]
    end

    subgraph ITER1["Iteration 1: Architecture Capability Cycle"]
        PRE["Preliminary Phase (6 Steps)\nScope, EA Team/RACI, Principles, Tailoring, Tools"]
        PHA["Phase A: Architecture Vision (11 Steps)\nStakeholders, Goals/Drivers, Capability & BTEP Readiness,\nInitial Risk, Vision, Statement of Architecture Work"]
        PRE <--> PHA
    end

    subgraph ITER2["Iteration 2: Architecture Development Cycle (Baseline-First in Software Phase 1)"]
        PHB["Phase B: Business Architecture\n(Steps 1, 2, 6–9 Baseline)"]
        PHC1["Phase C1: Data Architecture\n(Steps 1, 2, 6–9 Baseline)"]
        PHC2["Phase C2: Application Architecture\n(Steps 1, 2, 6–9 Baseline)"]
        PHD["Phase D: Technology Architecture\n(Steps 1, 2, 6–9 Baseline)"]
        PHB <--> PHC1
        PHC1 <--> PHC2
        PHC2 <--> PHD
        PHB <--> PHC2
    end

    subgraph SYNTH["LLM + MCP Synthesis & HITL Audit Loop"]
        MCP_S["Extract from documents/TOGAF Templates → Staging\nEntity Resolution + Conflict Detection + Appendix B Check"]
        GATE{"Does it pass the 5 completeness\nQuality Gates?"}
        ASK["MCP creates Targeted Follow-up Questions\nand sends them to SMEs for more answers"]
        CERT["Baseline Freeze & Certification\nCertified ArchiMate 4 File + TOGAF 10 Deliverables"]
    end

    PHA --> PHB
    ITER2 <--> MCP_S
    ITER1 <--> REQ
    ITER2 <--> REQ
    MCP_S --> GATE
    GATE -->|"Not complete yet"| ASK --> ITER2
    GATE -->|"Passes all criteria"| CERT
```

### 7.2 Workflow details by ADM phase for Software Phase 1 (refers to `TOGAF10/EADeveopment/`)

| ADM phase | Standard TOGAF 10 ADM steps supported in Software Phase 1 | ADM Techniques (`TOGAF10/ADMTechnique/`) used by the software | Role of LLM + MCP & results in the ArchiMate 4 File |
| :--- | :--- | :--- | :--- |
| **Preliminary Phase**<br>*(6 Steps)* | 1. Scope Enterprise Organizations Impacted<br>2. Confirm Governance & Support Frameworks<br>3. Define & Establish EA Team & Organization (RACI)<br>4. Identify & Establish Architecture Principles<br>5. Tailor TOGAF Framework & Templates<br>6. Develop Strategy & Plan for Tools & Techniques | • **Architecture Principles** (checks the 5 qualities of a Principle: Understandable, Robust, Complete, Consistent, Stable)<br>• **Architecture Partitioning** (divides the organization into Partitions) | • A Wizard to set up the Project + select the TOGAF 10 templates that are needed<br>• MCP helps to extract Draft Principles from the organization's policies into `Principle` + `PrincipleProfile`, and creates the `Business Actor` / `Role` (RACI) structure |
| **Phase A: Architecture Vision**<br>*(11 Steps)* | 1. Establish Architecture Project<br>2. Identify Stakeholders, Concerns & Requirements<br>3. Confirm Business Goals, Drivers & Constraints<br>4. Evaluate Capabilities (Business/IT/EA)<br>5. Assess Readiness for Business Transformation<br>6. Define Scope & 7. Confirm Principles<br>8. Develop Architecture Vision & 9. Value Propositions/KPIs<br>10. Identify Transformation Risks & Mitigation<br>11. Develop Statement of Architecture Work & Approval | • **Stakeholder Management** (Power/Interest Grid & Engagement Approach)<br>• **Business Transformation Readiness Assessment (BTEP)**<br>• **Risk Management** (Classification & Initial Risk Assessment)<br>• **Architecture Principles** | • MCP extracts `Stakeholder`, `Driver`, `Goal`, `Outcome`, `Capability`, `Value Stream`, `Assessment «Risk»` from the strategic plan<br>• Creates a `Plateau` ("Baseline As-Is") and matches each Stakeholder → the Viewpoints that must be shown |
| **Phase B: Business Architecture**<br>*(Baseline-First: Steps 1, 2, 6, 7, 8, 9)* | • **Step 1:** Select Reference Models, Viewpoints & Tools<br>• **Step 2:** Develop Baseline Business Architecture Description (Catalogs, Matrices, Diagrams)<br>• **Step 6:** Resolve Impacts Across Architecture Landscape<br>• **Step 7–9:** Conduct Formal Stakeholder Review, Finalize & Update Architecture Definition *(Steps 3–5 Target/Gap/Candidate Roadmap will be added in Phase 2)* | • **Stakeholder Management** (review by Viewpoint)<br>• **Architecture Patterns** (refers to Reference Patterns)<br>• **Interoperability Requirements** (Business/Org Operating Model) | • MCP extracts `Business Actor`, `Role`, `Process`, `Function`, `Service`, `Event`, `Business Object`, `Product`, `Location` from SOPs/organization charts/Phase B forms<br>• Checks the Actor/Role and Value Stream/Capability links and sends them to the BA/Process Owner for review |
| **Phase C1: Data Architecture**<br>*(Baseline-First: Steps 1, 2, 6–9)* | • **Step 1:** Select Reference Data Models & Viewpoints<br>• **Step 2:** Develop Baseline Data Architecture (Data Catalog, Data/Function & App/Data Matrices)<br>• **Step 6–9:** Resolve Impacts, Stakeholder Review, Finalize & Update Document | • **Interoperability Requirements** (Information Interoperability & Data Exchange)<br>• **Risk Management** (Data Security / PDPA Classification) | • MCP extracts `Data Object` and `Access` (CRUD + Multiplicity) from ER/SQL/Data Catalog, and links `Realization` to `Business Object`<br>• Checks for Orphan Data Entities that no system creates or uses |
| **Phase C2: Application Architecture**<br>*(Baseline-First: Steps 1, 2, 6–9)* | • **Step 1:** Select Reference Models & Viewpoints<br>• **Step 2:** Develop Baseline Application Architecture (App Portfolio, Interface Catalog, App Matrices)<br>• **Step 6–9:** Resolve Impacts, Stakeholder Review, Finalize & Update Document | • **Interoperability Requirements** (Application Interfaces & Service Contracts)<br>• **Architecture Patterns** (detects Patterns such as Monolith/API/Event-driven)<br>• **Risk Management** (Tech Debt / Criticality) | • MCP extracts `Application Component` (`«Logical»`/`«Physical»`), `Application Interface`, `Service`, `Flow` from Inventory/OpenAPI<br>• Checks for Duplicate Apps and links `Serving` to Business Processes |
| **Phase D: Technology Architecture**<br>*(Baseline-First: Steps 1, 2, 6–9)* | • **Step 1:** Select Reference Models & Viewpoints<br>• **Step 2:** Develop Baseline Technology Architecture (Tech Standards & Portfolio, App/Tech Matrix, Network/Environments)<br>• **Step 6–9:** Resolve Impacts, Stakeholder Review, Finalize & Update Document | • **Interoperability Requirements** (Technical/Protocol Interoperability)<br>• **Architecture Patterns** (Cloud/On-Prem/Hybrid/DR Patterns)<br>• **Risk Management** (Single Point of Failure, EOL/EOSL) | • MCP extracts `Node`, `Device`, `System Software`, `Communication Network`, `Artifact`, `Facility`, `Equipment`, `Path` from CMDB/IaC<br>• Links `Realization`/`Serving` up to Application Components and runs the Derivation Engine to check the Blast Radius |
| **Requirements Management**<br>*(Continuous)* | 1. Identify & Record Requirements / Constraints / Assumptions<br>2. Monitor Baseline Requirements & Prioritize<br>3. Assess Impact of Changed Requirements Across Phases & Update Repository | • **Stakeholder Management**<br>• **Risk Management** | • MCP links every `Requirement` (`«Constraint»`, `«Control Measure»`) to Elements in every domain to make the Requirements Traceability Matrix automatically |

### 7.3 Turning the ADM Techniques (`TOGAF10/ADMTechnique/`) into software features

| Document in `TOGAF10/ADMTechnique/` | Design as a software capability (Software Capability & MCP Support) | Main period of use |
| :--- | :--- | :--- |
| **1. Applying Iteration to the ADM** (`2. Applying Iteration...`) | **Iterative Workflow & Engagement Mode Selector:** Supports work in repeated cycles across phases (Capability / Development / Transition / Governance Iteration) and flexible switching between **Baseline-First** mode (Phase 1) and **Target-First** mode (Phase 2) | Phase 1–3 |
| **2. Architecture Principles** (`2. Architecture Principles`) | **Principle Authoring & Compliance Checker:** A standard form with 4 parts (Name, Statement, Rationale, Implications). MCP checks that the model is consistent with the organization's principles | Phase 1 (Preliminary, A–D) |
| **3. Stakeholder Management** (`3. Stakeholder Management`) | **Stakeholder Power/Interest Grid & Viewpoint Matcher:** Groups stakeholders (Keep Satisfied / Manage Closely / Monitor / Keep Informed) and links Viewpoints to them automatically | Phase 1 (Phase A, B–D Review) |
| **4. Architecture Patterns** (`4. Architecture Patterns`) | **Pattern Library & AI Pattern Tagging:** A library of architecture patterns (Context, Problem, Solution). The AI uses it to identify the Patterns that exist in the Baseline (for example, Legacy Point-to-Point vs API Hub) | Phase 1 (Analysis) & Phase 2 (Design) |
| **5. Gap Analysis** (`5. Gap Analysis`) | **Automated Matrix Gap Engine:** Compares Plateaus in different states (Retained / Introduced / Modified / Eliminated) — in Phase 1 it is used to check the **Capability/Maturity Gap** and the **Data Completeness Gap**, before it is extended to its full form in Phase 2 | Phase 1 (Capability) & Phase 2 (Full Gap) |
| **6. Interoperability Requirements** (`6. Interoperability Requirements`) | **Cross-Domain Interoperability Auditor:** Analyzes the Operating Model and checks the compatibility of data, API Interfaces, Protocols and SLAs between systems in Application/Data/Tech | Phase 1 (Phase B–D) & Phase 2 |
| **7. Business Transformation Readiness Assessment** (`7. Business Transformation...`) | **BTEP Readiness Assessment Module:** An assessment form for Readiness Factors (Vision, Maturity Rating, Risks & Actions), with a Radar chart and a summary of risk issues that goes into the ArchiMate `Assessment` | Phase 1 (Phase A) & Phase 2 (Phase E–F) |
| **8. Risk Management** (`8. Risk Management`) | **Risk & Security Overlay Engine:** Records Risk Classification, Initial Risk vs Mitigation & Residual Risk, linked to Assets in ArchiMate 4 (`Assessment «Risk»`, `Requirement «Control Measure»`) | Phase 1 (Phase A–D Baseline Risk) & Phase 2–3 |
| **9. Architecture Alternatives & Trade-Offs** (`9. Architecture Alternatives...`) | **Trade-Off Scoring Workbench:** Compares Target Architecture options using weighted criteria (Cost, Risk, Business Value, Strategic Fit) | Phase 2 (Target Design & Phase E–F) |

### 7.4 Use of the supporting content of the TOGAF® 10 standard in the folder `TOGAF10/`
The other subfolders in `TOGAF10/` are used as the structural reference framework of the software, as follows:
- **`TOGAF10/EADeveopment/`**: Defines the list of standard Steps, Inputs and Outputs for every ADM phase (Preliminary, A, B, C Data, C App, D, E, F, G, H and Requirements Management) in the Workflow Engine.
- **`TOGAF10/ArchContent/`**: Defines the structure of the **Content Framework & Enterprise Metamodel**, **Catalogs/Matrices/Diagrams**, **Architecture Partitioning**, **Architecture Landscape (Strategic/Segment/Capability)**, **Building Blocks (ABB/SBB)**, **Enterprise Continuum** and **Architecture Repository** (stored and classified through ArchiMate 4 `Grouping` + Profiles).
- **`TOGAF10/ArchCapabilityGov/`**: Defines the structure of **Architecture Capability**, **Architecture Governance**, **Architecture Board**, **Architecture Contracts** and **Architecture Compliance** (used to set up RACI/RBAC/Approval Gate in Phase 1 and extended to its full form in Phase 3).
- **`TOGAF10/Concept/`**: Used as the **Enterprise Glossary & Controlled Vocabulary**, so that the plain-language UI screens and the LLM MCP use the same definitions of EA terms across the whole organization.

### 7.5 Criteria for checking the completeness of the ArchiMate 4 file (Automated Completeness & Quality Gates)
Before the organization's ArchiMate 4 file in Phase 1 is declared **complete and ready for use (Certified Baseline)**, the system must run an Automated Audit and the file must pass the criteria in all 5 dimensions:

| Check dimension | Automatic check rules (Automated Validation Rules) | Standard pass criteria (Target Gate) |
| :--- | :--- | :--- |
| **1. ArchiMate 4 Conformance (Syntax & Semantics)** | • All Elements must be Concrete Concepts in ArchiMate 4 (no Elements that were removed in v4)<br>• Every Relationship must pass the **Appendix B Normative Matrix** table<br>• Multiplicity and Profile Attribute Types must be correct according to the Schema | **100% Pass** *(0 Critical Errors — mandatory)* |
| **2. Cross-Domain Traceability (No Orphans)** | • Every `Business Process` must have a responsible `Business Actor`/`Role` and be linked to a `Capability` or `Goal`<br>• Every `Application Component` must Serve at least 1 `Business Process`/`Function` and be Realized/Served by a `Node`/`Artifact` in the Technology Domain<br>• Every `Data Object` must be accessed by an `Application Component` (`Access` Read/Write) and be linked to a `Business Object`<br>• Every `Assessment «Risk»` rated high must be linked to the affected Asset and state a `Requirement «Control Measure»` (if any) | **≥ 90–95% Connected**<br>*(any remaining Orphans must have a stated reason for the exception)* |
| **3. Entity Hygiene & Conflict-Free** | • No Staging Proposals or Cross-Domain Conflicts remain in the `disputed` status<br>• No Duplicate Candidates with high similarity (`similarity > 0.85`) remain without a decision | **0 Unresolved Conflicts** |
| **4. Evidence & Provenance Coverage** | • Important Elements and Relationships (Tier 1–2) must have `source_docs` or `verified_by` from an expert who has confirmed them | **100% Verified** for Critical Assets<br>**≥ 85% Verified** for the whole model |
| **5. TOGAF 10 Template Coverage** | • The Catalogs and Matrices enabled in the `Tailored Architecture Framework` have complete data for the defined scope and can be Exported as Deliverable documents | **100% of the selected Template set** |

---

## Part 8: Security, Privacy and Performance Requirements (Security, Privacy & NFRs)

1. **Enterprise Data Privacy for LLM & MCP:**
   - **Pluggable LLM Deployment:** Supports both an **On-Premise / Private VPC LLM** (for government agencies/banks/hospitals that must not send data outside the organization) and an **Enterprise Cloud LLM** with Zero-Data-Retention.
   - **PII & Secret Redaction Layer:** The system filters and masks personal data (national ID numbers, personal names, internal IPs, Credentials) before it sends document content to an external LLM.
   - **IP & Standard Compliance:** The structure of the data collection forms in the software is developed as Clean Digital Schemas that are conceptually consistent with TOGAF 10 and ArchiMate 4. Copyrighted text of The Open Group is not used to train an LLM or given to an LLM as content for synthesis without permission (only the organization's real data is sent into the synthesis process).
2. **Access Control & Governance:**
   - **Domain-Scoped RBAC:** Sets the rights to Read / Propose changes / Approve separately for each domain (for example, an Infra Engineer can approve only the Technology Domain, while the Chief EA approves across domains and Freezes the Baseline).
   - **Immutable Audit Trail:** Records the full history of every change through the Git History of the ArchiMate 4 file. A Log also records which document each piece of data came from, when the AI proposed it and which expert approved it.
3. **Performance & Scalability:**
   - Supports EA models of large organizations with at least **10,000+ Elements** and **50,000+ Relationships**. A query through the Local Query Index takes `< 200 ms`, and the Appendix B check for 1 edit takes `< 50 ms`.
4. **Standards Interoperability:**
   - Exports and imports files in the **Open Group ArchiMate Model Exchange File Format** that can be opened in external standard tools (such as Archi, BiZZdesign, Sparx Enterprise Architect), without losing the Profile Attributes and the domain structure.

---

## Part 9: Summary of Software Modules and Long-Term Extension Plan (Software Modules & Future Phases)

### 9.1 Structure of the 6 main software modules in Phase 1 (Phase 1 Core Modules)

| Module | Main responsibilities |
| :--- | :--- |
| **1. ADM Orchestration, Tailoring & Setup Module** | Manages the TOGAF 10 ADM work cycles (Iteration Cycles & Phase Checklist), sets the scope and Architecture Partitioning, creates the Baseline Plateau, selects the set of TOGAF 10 templates, defines Custom Profiles/Specializations and sets up RBAC/RACI |
| **2. Smart Data Collection & Ingestion Hub** | Plain-language form screens based on the TOGAF 10 templates + ADM Techniques forms (Principles, Stakeholder Power Grid, BTEP Readiness, Risk Register), an import system for documents/tables/CMDB/OpenAPI/SQL, and the Smart Catalog/Matrix Grid |
| **3. MyEA MCP Server & AI Synthesis Engine** | Manages the MCP Resources, Tools (including `run_adm_technique`) and 6 Domain Expert Prompts, performs Scoped Graph Retrieval, Entity Resolution and Conflict Detection, and creates follow-up questions for SMEs |
| **4. Staging, Review & Approval Workbench (HITL)** | Manages the data staging area (Staging Queue), shows the cited evidence next to the original source, manages conflicts between groups and approves the Commit to the main file |
| **5. ArchiMate® 4 Core & Validation Engine** | Manages the Master ArchiMate 4 XML + Git Versioning, Ephemeral Graph/FTS Index, Appendix B Relationship Validator, Multiplicity Check, Derivation Engine and Completeness Audit |
| **6. Auto-Viewpoint & Deliverable Export Module** | Creates diagrams of the standard Viewpoints (Appendix C) with Heatmaps automatically, exports ArchiMate 4 XML files and creates the TOGAF 10 document set / As-Is EA report |

### 9.2 Extension plan for Phases 2 and 3 (Roadmap Beyond Phase 1)
Once the ArchiMate 4 Baseline file from Phase 1 is complete, the software can be extended immediately on the same file database, without changing the main structure:
- **Phase 2: Target Architecture, Gap Analysis & Migration Planning (TOGAF ADM Phase B–F):**
  - Create a **Target Plateau** and **Transition Plateaus** in the same ArchiMate 4 file.
  - Use a tool that compares the Baseline vs. Target Plateau to create `Assessment «Gap»` / `Deliverable «Gap»` automatically, and classify the status (`Retained`, `Introduced`, `Modified`, `Eliminated`).
  - Create the *Consolidated Gaps, Solutions, and Dependencies Matrix*, group the `Work Package` elements (`«Program»`/`«Project»`), set priorities (Value vs Risk Scoring) and export the *Architecture Roadmap* and the *Implementation & Migration Plan*.
- **Phase 3: Implementation Governance & Continuous EA (TOGAF ADM Phase G–H):**
  - Manage *Architecture Contracts* and *Compliance Assessments* (8 Checklists).
  - The system receives *Change Requests* and does the *Requirements Impact Assessment* automatically through the Relationship Derivation Engine.
  - Connect by Automated Sync to the CMDB, Cloud APIs (AWS/Azure/GCP) and CI/CD Pipelines, so that the ArchiMate 4 file is a **Living Enterprise Architecture** at all times.
