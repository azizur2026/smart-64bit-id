# QDH Testing and Qualification Procedure

## Document Control Information

| Field | Value |
|---|---|
| **Filename** | `QDH-TESTING-AND-QUALIFICATION-DR1.md` |
| **Owner** | Md. Azizur Rahman |
| **Email** | contact@samara.com.bd |
| **Date of Creation** | 2026-12-20* |
| **Date of Last Update** | 2026-12-27 |
| **License** | GNU Affero General Public License v3.0 (AGPL-3.0) |

\* The creation date is based on the timestamp of the supplied source file. Confirm it against the original authoring history before treating it as definitive.

## Release Information

| Field | Value |
|---|---|
| **Document version** | 0.1 |
| **Revision** | 0001 |
| **Release** | Draft Release 1 (DR1) |
| **Status** | Public Draft — Open for Review |
| **Target specification** | SMART 64-Bit ID v1.42 RC2.2 |
| **Document type** | Testing, qualification, operational workflow and lifecycle procedure |

## Copyright and Licence

Copyright (C) 2026 Md. Azizur Rahman.

This document is licensed under the **GNU Affero General Public License, Version 3 (AGPL-3.0)**. You may copy, redistribute, and modify it subject to the terms of that licence. The applicable source-sharing obligations depend on the circumstances described in the licence; AGPL-3.0 does not mean that every private modification must automatically be published.

The complete licence text should be provided in the repository's root-level `LICENSE` file. Official licence text: <https://www.gnu.org/licenses/agpl-3.0.html>.

If this document is placed in a repository that already has a `LICENSE` file, verify that the repository-level licence is consistent with this document's stated licence and that the owner has the rights needed to license all included material.

## Release Notes — DR1

- Prepared a clean public-release edition from the supplied `S64 ID QDH Test protocol.txt`.
- Added the requested document-control fields, release metadata, and licence notice.
- Excluded preliminary planning material and exported diagram/CSS rendering residue from the public release body.
- Retained the detailed twelve-stage workflow and step-level material present in the source.
- This is a public draft for review; proposed timings and operational procedures are not independently validated.

## Important Status and Authority Notice

This document is a proposed test and operational procedure for public technical review. It is not a certification, implementation report, independent audit, or proof that an implementation has passed the procedures described here.

This procedure is subordinate to the applicable SMART 64-Bit ID specification, QDH specification, error-code registries, lifecycle/logging specification, and approved database schemas. It must not silently amend or override those documents.

Where a procedure conflicts with a controlling specification, the controlling specification takes precedence. Record the conflict as a defect or change request; do not invent a new lifecycle transition, error code, identity-allocation rule, or database invariant to resolve it.

Before an execution is treated as reproducible, record the exact repository commit or release revision of every controlling companion document used. A moving branch name alone is not a reproducible baseline.

## Provisional Timing Notice

Time limits and service targets reproduced from the source are proposed operational targets. They must be validated against the actual hardware, deployment environment, dependencies, and implementation. A timeout must never be interpreted as successful completion; the defined safe failure, suspension, quarantine, escalation, or retry path applies.

## Terminology and Governance Clarification

In the SMART 64-Bit ID v1.42 specification, QDH is defined as Quarantine, Database Engineering, and Hardware Engineering. This document uses QDH in that technical-programme sense. Legal ownership, physical custody, operational responsibility, and technical QDH authority are separate concepts and must be recorded separately by the implementing organization.

## Normative References and Baseline Documents

- SMART 64-Bit ID v1.42 RC2.2 — `SPECIFICATION.md`
- SMART 64-Bit ID v1.42 RC2.2 — `ERROR-CODES.md`
- SMART 64-Bit ID v1.42 RC2.2 — `ARCHITECTURE.md`
- SMART 64-Bit ID v1.42 RC2.2 — `diagrams/bit-layout.md`
- SMART 64-Bit ID v1.42 RC2.2 — `QDH-SPECIFICATION.md`
- SMART 64-Bit ID v1.42 RC2.2 — `QDH-ERROR-CODES.md`
- SMART 64-Bit ID v1.42 RC2.2 — `QDH-LOGGING-AND-LIFECYCLE.md`
- SMART 64-Bit ID v1.42 RC2.2 — `qdh_schema_mysql.sql`
- SMART 64-Bit ID v1.42 RC2.2 — `qdh_schema_postgresql.sql`

The exact commit hashes for these documents must be recorded in each qualification record.

---

## Procedure Content

Stage 01 — Process Initiation and Authorization
Foundational procedure
 Proposed time limits

1.1 Purpose
The purpose of this stage is to:
1. Create a unique process execution record.
2. Identify why the process is being initiated.
3. Identify the physical asset or engine concerned, where already known.
4. Establish the applicable SMART and QDH specification versions.
5. Determine which qualification or lifecycle workflow is required.
6. Assign the responsible automation and human authorities.
7. Establish initial deadlines and audit requirements.
8. Prevent unauthorized assets or requests from entering subsequent stages.
1.2 Scope
This stage applies to the following process types:
Process type	Description
INITIAL_QUALIFICATION	New hardware entering the QDH environment
ENGINE_COMMISSIONING	Establishment of a new physical engine
VIRTUAL_ENGINE_PROVISIONING	Creation of a QDH-managed virtual engine
REQUALIFICATION	Reassessment of an existing asset or engine
POST_REMEDIATION	Verification after corrective maintenance
LIFECYCLE_RECOVERY	Controlled return following quarantine
PERIODIC_REVIEW	Scheduled qualification or compliance review
A request must identify one primary process type. Additional related activities may be linked to the same process record, but they must not obscure the primary workflow.
1.3 Responsible actors
Actor	Responsibility
Requesting System or Authorized Operator	Initiates the process
QDH Controller	Validates and creates the workflow
Qualification Agent	Checks request completeness and applicable protocol
Infrastructure Engineer	Confirms physical asset information when required
Release Authority	Approves exceptional or restricted process initiation
Auditor	Reviews process initiation records
The QDH Controller owns workflow orchestration. It does not automatically acquire authority to approve exceptions or override qualification requirements.
1.4 Required input information
The initiation request must contain the following information.
Field	Required	Description
request_id	Yes	Unique request identifier
process_type	Yes	One of the defined process types
requester_id	Yes	Authorized requesting identity
request_timestamp_utc	Yes	Request creation timestamp
reason	Yes	Reason for initiating the process
asset_id	Conditional	Existing physical asset identifier
class_id	Conditional	Intended SMART class
engine_id	Conditional	Existing engine coordinate, if applicable
generation_epoch	Conditional	Existing engine generation
target_environment	Yes	Intended environment
priority	Yes	Approved workflow priority
specification_version	Yes	Applicable SMART specification
qdh_protocol_version	Yes	Applicable QDH protocol
supporting_reference	Conditional	Related maintenance, incident, or authorization record
Conditional fields must be required whenever the selected process type depends on them.

A request must not invent or prematurely assign a SMART ID, engine coordinate, or generation epoch merely to complete the initiation form.
1.5 Detailed execution procedure
The following is the proposed execution sequence.
Step	Action	Responsible actor	Initial time limit
01.01	Receive a process initiation request	Requesting System	30 seconds
01.02	Generate a unique request identifier	QDH Controller	5 seconds
01.03	Record the request and initial timestamp	QDH Controller	5 seconds
01.04	Authenticate the requester	Qualification Agent	30 seconds
01.05	Verify requester authorization for the requested process	Qualification Agent	30 seconds
01.06	Validate mandatory request fields	QDH Controller	10 seconds
01.07	Validate process type and applicable workflow	QDH Controller	10 seconds
01.08	Verify specification and protocol versions	Qualification Agent	30 seconds
01.09	Check for duplicate or conflicting active requests	QDH Controller	30 seconds
01.10	Verify required supporting references	Qualification Agent	30 seconds
01.11	Assign workflow owner and responsible agents	QDH Controller	15 seconds
01.12	Establish the initial workflow deadline	QDH Controller	10 seconds
01.13	Create the process execution record	QDH Controller	10 seconds
01.14	Record the initiation decision	QDH Controller	10 seconds
01.15	Forward the authorized process to Stage 02	QDH Controller	10 seconds
Timing interpretation: These are proposed maximum execution targets for individual automated actions, not guaranteed platform performance. External authentication or unavailable dependencies must be handled by the timeout and escalation rules.

Initial target: 5 minutes from receipt to an accepted, rejected, or explicitly held initiation request, excluding approved external dependency outages.
1.6 Decision rules
The initiation process must produce one of four primary decisions.
Decision	Conditions	Next action
ACCEPTED	Request is valid and authorized	Forward to Stage 02
REJECTED	Request is invalid or unauthorized	Close request with reason
ON_HOLD	Required information or dependency is unavailable	Assign owner and deadline
MANUAL_REVIEW	An exceptional decision is required	Forward to authorized reviewer
An accepted request does not mean the hardware or engine is qualified. It only authorizes entry into the next process stage.
1.7 Duplicate and conflicting requests
The QDH Controller must check whether an active process already exists for the same asset and purpose.

The check must distinguish:
- An identical request already being processed.
- A different process legitimately running against the same asset.
- A conflicting lifecycle operation.
- A completed historical process.
- A request that has expired or been cancelled.
A duplicate request must not automatically create a second independent workflow.

Where an existing process is suitable, the new request may be linked to it. Where the requests conflict, the new request must be held pending resolution.

Critical rule: A new process request must never bypass an existing quarantine, de-verification, sanitization, or retirement restriction.
1.8 Timeout and escalation rules
Condition	Initial response	Escalation
Request validation timeout	Hold request	Qualification Agent
Authentication unavailable	Do not accept request	Security or identity-service owner
Authorization failure	Reject request	Security Officer, if appeal is permitted
Specification version unavailable	Hold request	QDH protocol owner
Duplicate conflict	Hold request	QDH Controller
Required human decision overdue	Keep request on hold	Assigned authority's supervisor
Audit-record creation failure	Do not proceed	QDH operations authority
A workflow must not proceed if its initiation record cannot be reliably committed to the authoritative audit system.
1.9 Loopback and forwarding rules
Normal forwarding
ACCEPTED
Stage 02 — Asset Registration
Incomplete request
ON_HOLD
Request correction
Return to the requester. Preserve the original request record and record every amendment.
Authorization problem
REJECTED
Controlled closure
No automatic forwarding to asset registration.
Exceptional case
MANUAL_REVIEW
Authorized decision
Return to validation after approval, or reject with a recorded reason.
Loopbacks must preserve the original request ID. A corrected request must not erase its previous validation history.
1.10 Required audit records
Every initiation must create a record containing at least:
process_run_id
request_id
process_type
requester_id
request_timestamp_utc
request_received_timestamp_utc
request_validation_timestamp_utc
request_authorization_result
specification_version
qdh_protocol_version
target_environment
asset_id
class_id
engine_id
generation_epoch
workflow_owner
assigned_agents
initial_deadline_utc
decision
decision_timestamp_utc
decision_reason
previous_process_reference
next_stage
approval_reference
Fields that are not yet applicable must be explicitly represented as unavailable or null according to the logging schema. They must not be fabricated.

All significant state changes and decisions must be recorded through the established QDH audit architecture.
1.11 Stage completion criteria
Stage 01 is complete only when all applicable conditions below are satisfied:
- [ ] Request has a unique identifier.
- [ ] Requester identity has been authenticated.
- [ ] Requester authorization has been verified.
- [ ] Required fields have been validated.
- [ ] Process type has been established.
- [ ] Applicable specification and protocol versions have been identified.
- [ ] Duplicate and conflict checks have completed.
- [ ] Workflow ownership has been assigned.
- [ ] Initial deadline has been established.
- [ ] Initiation decision has been recorded.
- [ ] Authoritative audit record has been committed.
Only an ACCEPTED process may proceed to Stage 02.
1.12 Stage 01 acceptance criteria
The implementation conforms to Stage 01 when:
1. No unauthorized request can initiate a qualification workflow.
2. No accepted request lacks a unique process execution identifier.
3. Duplicate and conflicting requests are detected.
4. Every decision is auditable.
5. Every manual intervention has an assigned owner and deadline.
6. Timeouts and unavailable dependencies cannot produce an implicit acceptance.
7. A failed audit write prevents workflow advancement.
8. The process retains its history through correction, rejection, and re-submission.
9. No SMART identity coordinate is allocated as a side effect of process initiation.
1.13 Stage 01 summary
5 minutes
Proposed maximum initiation time
Primary owner

QDH Controller
Primary output

Accepted process record
Next stage

Stage 02 — Asset Registration
Safety requirement

No unauthorized advancement
Stage 01 is now specified as a proposed procedure, not yet frozen as a normative requirement.

The next stage is Stage 02 — Asset Registration and Ownership Establishment. It will establish the authoritative physical asset record, ownership, location, custody, and traceability before hardware identification and qualification begin.

next
Stage 02 — Asset Registration and Ownership Establishment
Foundational procedure
 Proposed time limits

2.1 Purpose
The purpose of this stage is to establish an authoritative record for every physical hardware asset entering the SMART/QDH qualification and lifecycle process.

Before hardware can be qualified or commissioned, QDH must be able to establish:
1. Which physical asset is being processed.
2. Who owns the asset.
3. Who has custody and operational responsibility.
4. Where the asset is physically located.
5. Whether the asset has previously been registered.
6. Whether it is already assigned, restricted, quarantined, or retired.
7. Whether its registration history is traceable and auditable.
Important distinction: An asset ID identifies physical hardware. A SMART ID identifies an allocated logical identity. These are separate identity domains and must never be treated as interchangeable.
2.2 Scope
This stage applies to:
- Newly acquired physical hardware.
- Replacement hardware.
- Repaired or refurbished hardware entering requalification.
- Hardware transferred between facilities.
- Hardware transferred between owners or operational departments.
- Hardware returning from quarantine.
- Hardware entering controlled retirement.
An asset already registered in the authoritative inventory must not receive a new asset identity merely because it is being requalified, relocated, or repaired.
2.3 Responsible actors
Actor	Responsibility
Requesting System	Supplies the accepted Stage 01 request
Asset Registry Agent	Creates and maintains the asset record
Infrastructure Engineer	Confirms physical possession and hardware details
Custodian	Confirms custody and physical location
QDH Controller	Coordinates the stage and enforces workflow rules
Independent Verification Agent	Verifies registration and identity consistency
Auditor	Reviews the asset registration evidence
The Asset Registry Agent may automate record creation, but physical possession and custody must be independently established through an authorized source.
2.4 Required input information
The accepted Stage 01 process record is mandatory.

Additional information is collected as follows:
Field	Required	Description
process_run_id	Yes	Accepted workflow identifier
asset_id	Generated or existing	Permanent physical asset identifier
manufacturer	Yes	Hardware manufacturer
product_model	Yes	Manufacturer's model
serial_number	Yes, where available	Manufacturer-assigned serial number
hardware_type	Yes	Server, storage system, controller, or other approved type
acquisition_reference	Conditional	Purchase or acquisition record
ownership_entity	Yes	Legal or organizational owner
responsible_department	Yes	Accountable department
custodian_id	Yes	Assigned physical custodian
facility_id	Yes	Registered facility
rack_or_location	Conditional	Physical installation location
acquisition_date	Conditional	Acquisition date
received_timestamp_utc	Yes	Time of physical receipt
previous_asset_reference	Conditional	Existing asset identity, if applicable
physical_condition	Yes	Initial recorded condition
warranty_reference	Conditional	Warranty or service contract
registration_evidence	Yes	Evidence supporting the asset record
Unknown manufacturer serial numbers must be represented explicitly as unavailable. A locally generated asset ID must not be presented as a manufacturer serial number.
2.5 Detailed execution procedure
The following timings are initial engineering targets. They assume that the relevant inventory, identity, and asset-management systems are available.
Step	Action	Responsible actor	Proposed time limit
02.01	Receive accepted Stage 01 record	QDH Controller	5 seconds
02.02	Verify Stage 01 acceptance	QDH Controller	5 seconds
02.03	Retrieve existing asset records	Asset Registry Agent	30 seconds
02.04	Check manufacturer and serial-number duplicates	Asset Registry Agent	30 seconds
02.05	Check existing asset ownership	Asset Registry Agent	30 seconds
02.06	Check asset lifecycle and restriction status	QDH Controller	30 seconds
02.07	Obtain physical asset identification evidence	Infrastructure Engineer	5 minutes
02.08	Confirm physical possession	Custodian	2 minutes
02.09	Confirm ownership and acquisition reference	Asset Registry Agent	2 minutes
02.10	Confirm facility and physical location	Custodian	2 minutes
02.11	Generate or retrieve permanent asset ID	Asset Registry Agent	10 seconds
02.12	Create or update the authoritative asset record	Asset Registry Agent	30 seconds
02.13	Link the asset to the process execution	QDH Controller	10 seconds
02.14	Independently verify registration consistency	Independent Verification Agent	2 minutes
02.15	Commit registration evidence and decision	QDH Controller	15 seconds
02.16	Forward eligible asset to Stage 03	QDH Controller	10 seconds
Proposed target for automated and available-system operations: 15 minutes. Physical confirmation and external ownership verification may require a separately controlled deadline. These are not yet frozen service-level requirements.
2.6 Asset identity rules
The asset registration system must enforce the following rules.

Rule 1 — Permanent asset identity

Every registered physical asset must have one permanent asset ID.

Rule 2 — No duplicate registration

The same physical asset must not be registered as a new independent asset simply because it is transferred, repaired, or requalified.

Rule 3 — Manufacturer identity is supporting evidence

Manufacturer serial numbers and model information support physical identification. They do not replace the QDH asset ID.

Rule 4 — Ownership and custody are separate

The legal or organizational owner may differ from the physical custodian.

Rule 5 — Asset history is retained

Transfers, repairs, replacements, and changes of custody must not erase the previous registration history.

Rule 6 — Asset identity is not SMART identity

Asset registration must not allocate a SMART identity or consume an engine coordinate.
2.7 Duplicate and conflict detection
The Asset Registry Agent must check at least:
- Existing asset ID.
- Manufacturer and serial-number combination.
- Manufacturer, model, and hardware identifiers.
- Existing acquisition reference.
- Previous registration references.
- Existing ownership and custody.
- Active qualification processes.
- Quarantine or retirement status.
A duplicate match must be classified rather than automatically rejected.
Finding	Required response
Exact existing asset match	Link to existing asset
Same serial number, different asset ID	Hold for investigation
Same asset ID, conflicting hardware details	Reject registration update pending review
Existing quarantined asset	Preserve quarantine
Existing permanently retired asset	Do not reactivate
Uncertain physical identity	Manual verification
Replacement hardware	Create a separate asset record and link predecessor
A replacement must not inherit the previous physical asset's identity.
2.8 Asset ownership and custody verification
Ownership and custody must be verified independently.

The registration must identify:
- The organization or entity that owns the asset.
- The department responsible for the asset.
- The individual or authorized system responsible for custody.
- The facility where the asset is located.
- The authority permitted to approve its movement or reassignment.
A change in ownership or custody must be recorded as a new historical event.

The original registration record must remain available for audit.
2.9 Decision outcomes
Outcome	Condition	Process consequence
REGISTERED	Identity, ownership, and custody established	Proceed to Stage 03
EXISTING_ASSET	Asset already registered and verified	Link existing asset and proceed
DUPLICATE_CONFLICT	Conflicting identity evidence	Hold for investigation
OWNERSHIP_UNVERIFIED	Ownership cannot be established	Hold
CUSTODY_UNVERIFIED	Physical possession cannot be established	Hold
ASSET_RESTRICTED	Asset is quarantined or otherwise restricted	Follow restriction policy
REGISTRATION_FAILED	Authoritative record cannot be committed	Stop workflow advancement
MANUAL_REVIEW	Evidence requires human judgment	Assign authorized reviewer
An asset must not proceed to hardware qualification merely because an asset ID was generated.
2.10 Timeouts and escalation
Condition	Initial response	Escalation
Inventory service unavailable	Hold registration	Asset Registry owner
Duplicate identity detected	Hold registration	Infrastructure Engineer
Ownership evidence unavailable	Hold registration	Responsible department
Custody confirmation overdue	Hold registration	Facility manager
Physical identity mismatch	Hold registration	Infrastructure Engineer and Security Officer
Registry write failure	Stop advancement	QDH operations authority
Independent verification failure	Hold registration	Independent Verification Agent
Manual verification must have an assigned individual, a deadline, and a recorded resolution.
2.11 Forwarding and loopback rules
Normal route
REGISTERED
Stage 03 — Hardware Identification
Existing asset route
EXISTING_ASSET
Link existing record
Continue only after current physical identity, ownership, custody, and lifecycle status are verified.

Conflict route
DUPLICATE_CONFLICT
Investigation
Return to identity verification after the discrepancy is resolved. Preserve the original evidence.

Restricted asset route
ASSET_RESTRICTED
Restriction handling
No automatic forwarding to hardware qualification or production commissioning.
A loopback must not generate a new asset ID. It must retain the existing asset identity and process history.
2.12 Required audit records
Every registration or verification operation must produce an auditable event.
process_run_id
asset_id
registration_event_id
manufacturer
product_model
serial_number
hardware_type
ownership_entity
responsible_department
custodian_id
facility_id
rack_or_location
acquisition_reference
previous_asset_reference
physical_condition
registration_timestamp_utc
registration_agent
physical_verification_agent
independent_verifier
identity_check_result
duplicate_check_result
ownership_check_result
custody_check_result
lifecycle_status
decision
decision_reason
evidence_reference
previous_stage
next_stage
approval_reference
Sensitive acquisition or ownership documents should be referenced through controlled evidence identifiers rather than copied unnecessarily into audit payloads.

The authoritative asset registry and QDH audit log must remain consistent. An incomplete registration transaction must not be treated as successful.
2.13 Stage completion criteria
- [ ] Accepted Stage 01 process record exists.
- [ ] Existing asset records have been checked.
- [ ] Physical asset identity has been verified.
- [ ] Duplicate and conflict checks have completed.
- [ ] Ownership has been established.
- [ ] Custody has been established.
- [ ] Facility and location have been recorded.
- [ ] Permanent asset ID has been generated or retrieved.
- [ ] Asset record has been committed.
- [ ] Process execution has been linked to the asset.
- [ ] Independent verification has completed.
- [ ] Audit evidence has been committed.
Only an asset with a REGISTERED or verified EXISTING_ASSET result may proceed to Stage 03, subject to all lifecycle restrictions.
2.14 Stage acceptance criteria
The implementation conforms to Stage 02 when:
1. Every physical asset has one authoritative asset identity.
2. Duplicate physical asset registration is prevented or held for investigation.
3. Ownership and custody are separately recorded.
4. Physical identity evidence is traceable.
5. Asset history is preserved across transfers and repairs.
6. Replacement assets receive distinct asset identities.
7. Quarantined and retired assets cannot bypass their lifecycle restrictions.
8. Asset registration cannot allocate a SMART identity or engine coordinate.
9. Registration failure prevents process advancement.
10. Every registration decision and manual intervention is auditable.
2.15 Stage 02 summary
15 minutes
Proposed automated and standard registration target
Primary owner

Asset Registry Agent
Physical verification

Infrastructure Engineer / Custodian
Primary output

Authoritative asset record
Next stage

Stage 03 — Hardware Identification
Safety requirement

One physical asset, one permanent asset identity
Next: Stage 03 — Hardware Identification and Component Inventory.

That stage will establish how the system automatically discovers and identifies the server, processor, memory, storage, network interfaces, controllers, firmware, and other relevant components, while distinguishing verified hardware facts from information merely reported by the operating system.

next
Stage 03 — Hardware Identification and Component Inventory
Foundational procedure
 Proposed time limits

3.1 Purpose
The purpose of this stage is to discover, identify, inventory, and verify the physical hardware components of a registered asset.

Stage 02 establishes which physical asset is entering the process. Stage 03 establishes what hardware actually exists inside that asset.

The system must produce a verified hardware inventory that can be used by subsequent configuration verification and hardware qualification stages.

The identification process should be automated wherever technically possible. Manual inspection should be used only when automated discovery is unavailable, incomplete, contradictory, or insufficiently trustworthy.
3.2 Scope
This stage covers the identification of:
1. Physical server or computing platform.
2. System board and hardware platform.
3. Processor or processors.
4. Physical memory.
5. Storage devices.
6. Storage controllers.
7. Network interfaces and adapters.
8. Hardware security components.
9. Power and cooling components, where relevant.
10. Expansion cards and peripheral controllers.
11. Firmware and hardware-management controllers.
12. Other components required by the applicable hardware qualification profile.
The exact component requirements will be determined by the hardware class and intended QDH engine configuration.

This stage identifies hardware. It does not yet decide whether the hardware is qualified.
3.3 Responsible actors
Actor	Responsibility
QDH Controller	Coordinates the identification workflow
Hardware Discovery Agent	Performs automated hardware discovery
Infrastructure Engineer	Resolves physical identification issues
Hardware Management Controller	Supplies hardware-management information
Independent Verification Agent	Verifies critical hardware identity evidence
Asset Registry Agent	Updates the authoritative asset inventory
Auditor	Reviews identification evidence
The Hardware Discovery Agent must record the source of every discovered hardware attribute.
3.4 Required input information
Field	Required	Description
process_run_id	Yes	Current process execution
asset_id	Yes	Registered physical asset identity
manufacturer	Yes	Registered manufacturer
product_model	Yes	Registered hardware model
serial_number	Conditional	Manufacturer serial number
facility_id	Yes	Registered physical facility
hardware_type	Yes	Expected hardware category
target_hardware_profile	Yes	Intended hardware qualification profile
discovery_agent_version	Yes	Hardware discovery software version
supported_interface_profile	Yes	Permitted discovery interfaces
previous_inventory_reference	Conditional	Previous hardware inventory
authorization_reference	Yes	Authorization to inspect the asset
3.5 Identification architecture
Hardware identification should use multiple independent information sources where possible.
Hardware discovery sources
Source A — Operating-system discovery

System inventory, processor information, memory enumeration, storage discovery, PCI device enumeration, and network interfaces.
Source B — Hardware management interface

BMC, Redfish, SMBIOS, hardware-management APIs, and platform inventory.
Source C — Firmware and platform information

UEFI, firmware inventory, system board identifiers, platform configuration, and device firmware information.
Source D — Physical verification

Manufacturer labels, component labels, physical inspection, and authorized maintenance records.
Discovery reconciliation
Hardware Identity Reconciliation Engine

Compares reported attributes, identifies discrepancies, records confidence and evidence provenance, and produces the verified inventory.
No single source should automatically be treated as authoritative for every hardware attribute.

For example, operating-system discovery can identify a processor model, but physical or independently verified platform information may be needed to establish the actual installed hardware identity.
3.6 Detailed execution procedure
The following are proposed initial time limits.
Step	Action	Responsible actor	Proposed time limit
03.01	Receive the registered asset record	QDH Controller	5 seconds
03.02	Verify Stage 02 completion	QDH Controller	5 seconds
03.03	Verify asset and inspection authorization	Qualification Agent	15 seconds
03.04	Establish a discovery session	Hardware Discovery Agent	30 seconds
03.05	Identify the system manufacturer and model	Hardware Discovery Agent	30 seconds
03.06	Discover system board and platform identity	Hardware Discovery Agent	30 seconds
03.07	Discover processor inventory	Hardware Discovery Agent	30 seconds
03.08	Discover memory inventory	Hardware Discovery Agent	30 seconds
03.09	Discover storage devices and controllers	Hardware Discovery Agent	60 seconds
03.10	Discover network interfaces and adapters	Hardware Discovery Agent	30 seconds
03.11	Discover expansion devices and peripheral controllers	Hardware Discovery Agent	60 seconds
03.12	Discover hardware security components	Hardware Discovery Agent	30 seconds
03.13	Discover power, cooling, and health-monitoring components	Hardware Discovery Agent	60 seconds
03.14	Retrieve hardware-management inventory	Hardware Discovery Agent	60 seconds
03.15	Retrieve firmware and platform inventory	Hardware Discovery Agent	60 seconds
03.16	Compare discovery sources	Reconciliation Engine	60 seconds
03.17	Detect missing, duplicate, and contradictory components	Reconciliation Engine	30 seconds
03.18	Compare discovered identity against asset registration	Reconciliation Engine	30 seconds
03.19	Generate hardware inventory manifest	Hardware Discovery Agent	30 seconds
03.20	Independently verify critical identifiers	Independent Verification Agent	2 minutes
03.21	Commit inventory and evidence	Asset Registry Agent	30 seconds
03.22	Record identification decision	QDH Controller	10 seconds
03.23	Forward eligible asset to Stage 04	QDH Controller	10 seconds
Proposed target: 15 minutes for a standard server with accessible discovery interfaces. Hardware with large component inventories, unavailable interfaces, or required physical inspection may require an extended, explicitly authorized deadline.
3.7 Hardware inventory requirements
The inventory manifest must contain the following categories.
Component category	Minimum identification information
System	Manufacturer, model, serial number, platform identity
System board	Manufacturer, model, board identifier, revision
Processor	Manufacturer, model, architecture, processor identifier, installed quantity
Memory	Module identity, capacity, type, speed, installed quantity
Storage	Device identity, model, capacity, interface, firmware version
Storage controller	Manufacturer, model, controller identity, firmware
Network	Adapter identity, interface type, MAC address where applicable, firmware
Security	TPM or other supported security component identity and status
Power	Power supply identity, installed quantity, reported condition
Cooling	Fan and cooling component inventory where exposed
Expansion	Device identity, PCI or equivalent hardware location, firmware
Firmware	Firmware component, version, source, and retrieval timestamp
Serial numbers, hardware addresses, and other potentially sensitive identifiers must be stored and exposed according to the applicable security and privacy policies.
3.8 Identity reconciliation rules
The Reconciliation Engine must compare the following:
- Registered manufacturer versus discovered manufacturer.
- Registered product model versus discovered model.
- Registered serial number versus discovered serial number.
- Expected platform identity versus observed platform identity.
- Operating-system inventory versus hardware-management inventory.
- Firmware inventory versus platform-reported firmware.
- Previously registered inventory versus current inventory.
Every discrepancy must be classified.
Classification	Meaning	Required response
MATCH	Sources agree	Accept attribute
EXPECTED_VARIATION	Difference is permitted by the hardware profile	Record and continue
MISSING	Required attribute cannot be discovered	Hold or manual verification
CONFLICT	Sources report incompatible values	Hold for investigation
UNTRUSTED_SOURCE	Source cannot be sufficiently trusted	Exclude from authoritative decision
PHYSICAL_MISMATCH	Physical asset differs from registered identity	Stop normal advancement
UNVERIFIABLE	Evidence is insufficient	Manual review
The reconciliation engine must never silently select whichever source reports the most convenient value.
3.9 Component change detection
Where a previous inventory exists, the system must compare the current inventory with the historical manifest.

It must detect:
- Added components.
- Removed components.
- Replaced components.
- Changed component identifiers.
- Changed firmware versions.
- Changed hardware configuration.
- Unexplained inventory changes.
A component replacement does not automatically mean that the physical asset has become a different asset. However, the replacement must be recorded as an asset-history event.

A change to a qualification-relevant component may require a new or renewed qualification process.
3.10 Inventory manifest and integrity
The Hardware Discovery Agent must generate a versioned inventory manifest.

The manifest should contain:
inventory_manifest_id
process_run_id
asset_id
manifest_version
discovery_timestamp_utc
discovery_agent_version
operating_system_information
hardware_management_source
firmware_inventory_reference
system_identity
system_board_inventory
processor_inventory
memory_inventory
storage_inventory
storage_controller_inventory
network_inventory
security_component_inventory
power_component_inventory
cooling_component_inventory
expansion_component_inventory
component_source_references
attribute_verification_results
discrepancy_records
previous_inventory_reference
manifest_integrity_reference
The manifest should be serialized using the canonicalization and integrity mechanisms required by the applicable QDH logging architecture.

The inventory manifest is evidence of what was discovered. It must not be mistaken for proof that the discovered hardware is safe or qualified.
3.11 Decision outcomes
Outcome	Condition	Process consequence
IDENTIFIED	Required hardware identity verified	Proceed to Stage 04
IDENTIFIED_WITH_VARIATIONS	Differences are permitted by the approved profile	Proceed with recorded deviations
INCOMPLETE_INVENTORY	Required components are missing from discovery	Hold
IDENTITY_CONFLICT	Hardware identity sources disagree	Investigation
PHYSICAL_MISMATCH	Registered and physical identities conflict	Stop normal advancement
DISCOVERY_UNAVAILABLE	Required discovery source unavailable	Hold or authorized alternate verification
MANUAL_REVIEW	Evidence requires human judgment	Assign reviewer
IDENTIFICATION_FAILED	Hardware identity cannot be established	Reject or quarantine according to policy
IDENTIFIED_WITH_VARIATIONS is permitted only when the relevant variation is explicitly allowed by the approved hardware profile.
3.12 Timeout and escalation rules
Condition	Initial response	Escalation
Operating-system discovery unavailable	Try approved alternate source	Infrastructure Engineer
Hardware management interface unavailable	Record unavailable source	Infrastructure Engineer
Critical component missing	Hold inventory	Qualification Agent
Serial number mismatch	Stop normal advancement	Security Officer and Infrastructure Engineer
Component inventory conflict	Hold for reconciliation	Independent Verification Agent
Discovery agent failure	Terminate failed discovery attempt	QDH operations authority
Manifest integrity failure	Reject manifest	Security Officer
Required evidence unavailable	Hold stage	Qualification Agent
Retries must be bounded. A failed discovery operation must not create an infinite retry loop.
3.13 Forwarding and loopback rules
Normal route
IDENTIFIED
Stage 04 — Configuration Verification
Permitted variations
IDENTIFIED_WITH_VARIATIONS
Stage 04 with deviation record
Incomplete discovery
INCOMPLETE_INVENTORY
Discovery retry or manual inspection
Identity conflict
IDENTITY_CONFLICT
Investigation and verification
After an approved correction or physical inspection, the system may repeat the affected discovery and reconciliation steps.

The original manifest must remain immutable. A new manifest version must reference the previous manifest.
3.14 Required audit records
At minimum, the following information must be retained:
process_run_id
asset_id
inventory_manifest_id
discovery_session_id
discovery_agent_id
discovery_agent_version
discovery_started_at_utc
discovery_completed_at_utc
discovery_source
component_category
component_identifier
reported_component_attributes
attribute_source
attribute_verification_status
discrepancy_type
discrepancy_reference
previous_inventory_reference
current_inventory_reference
manifest_integrity_reference
independent_verifier
decision
decision_reason
error_code
evidence_reference
previous_stage
next_stage
approval_reference
Each critical component attribute must be traceable to its discovery source.
3.15 Stage completion criteria
- [ ] Stage 02 registration is complete.
- [ ] Inspection authorization is verified.
- [ ] Discovery session is established.
- [ ] System identity is discovered.
- [ ] Required component categories are inventoried.
- [ ] Hardware-management inventory is collected where supported.
- [ ] Firmware inventory is collected where supported.
- [ ] Discovery sources are reconciled.
- [ ] Identity conflicts are resolved or formally held.
- [ ] Component changes are identified.
- [ ] Inventory manifest is generated.
- [ ] Manifest integrity is verified.
- [ ] Critical identity evidence receives independent verification.
- [ ] Audit evidence is committed.
Only an asset with IDENTIFIED or properly authorized IDENTIFIED_WITH_VARIATIONS status may proceed to Stage 04.
3.16 Stage acceptance criteria
The implementation conforms to Stage 03 when:
1. Hardware discovery is automated wherever supported.
2. Every critical hardware attribute has identifiable provenance.
3. Conflicting discovery sources cannot be silently reconciled.
4. Missing required components are detected.
5. Changes from previous inventories are traceable.
6. Physical asset identity is compared with the Stage 02 registration.
7. The inventory manifest is versioned and integrity-protected.
8. Manual inspection is recorded and independently reviewable.
9. An incomplete or contradictory inventory cannot silently qualify an asset.
10. Hardware identification does not itself authorize production use.
3.17 Stage 03 summary
15 minutes
Proposed standard identification target
Primary owner

Hardware Discovery Agent
Independent verification

Independent Verification Agent
Primary output

Verified Hardware Inventory Manifest
Next stage

Stage 04 — Configuration Verification
Safety requirement

No unverified hardware identity
Next: Stage 04 — Configuration and Firmware Verification.

This stage will compare the discovered hardware against the approved hardware profile, verify firmware and configuration requirements, identify unauthorized changes, and establish whether the physical system is correctly configured before hardware qualification begins.

next
Stage 04 — Configuration and Firmware Verification
Foundational procedure
 Proposed time limits

4.1 Purpose
The purpose of this stage is to verify that the identified physical hardware is configured according to an approved hardware configuration profile and that its firmware, platform settings, security settings, and operational parameters satisfy the applicable requirements.

Stage 03 establishes what hardware exists.

Stage 04 establishes whether that hardware is configured correctly.

The system must compare the discovered hardware inventory against an approved configuration baseline. Any deviation must be identified, classified, and resolved or formally accepted before the asset proceeds to hardware qualification.

A discovered configuration is not automatically an approved configuration.
4.2 Scope
This stage covers:
1. Hardware configuration baseline verification.
2. Firmware version verification.
3. BIOS/UEFI configuration verification.
4. Processor configuration verification.
5. Memory configuration verification.
6. Storage and controller configuration verification.
7. Network configuration verification.
8. Hardware security configuration verification.
9. Boot and startup configuration verification.
10. Power and cooling configuration verification.
11. Hardware-management controller configuration.
12. Configuration integrity and change detection.
Firmware updates and configuration modifications may be performed during this stage only through an approved change procedure.
4.3 Responsible actors
Actor	Responsibility
QDH Controller	Coordinates the verification workflow
Configuration Verification Agent	Performs automated baseline comparisons
Firmware Management Agent	Retrieves and verifies firmware information
Infrastructure Engineer	Performs authorized configuration corrections
Security Officer	Reviews security-sensitive configuration deviations
Independent Verification Agent	Independently verifies critical configuration results
Release Authority	Approves authorized exceptions
Auditor	Reviews configuration evidence and approvals
The Configuration Verification Agent must not independently authorize deviations from the approved configuration baseline.
4.4 Required input information
Field	Required	Description
process_run_id	Yes	Current workflow execution
asset_id	Yes	Registered physical asset
inventory_manifest_id	Yes	Verified Stage 03 inventory
hardware_profile_id	Yes	Applicable approved hardware profile
hardware_profile_version	Yes	Exact baseline version
firmware_baseline_id	Yes	Approved firmware baseline
firmware_baseline_version	Yes	Exact firmware baseline version
configuration_policy_version	Yes	Applicable configuration policy
security_policy_version	Yes	Applicable security requirements
previous_configuration_reference	Conditional	Previously verified configuration
change_authorization_reference	Conditional	Approved configuration change
target_environment	Yes	Intended deployment environment
All baselines must be version-controlled and retrievable.

If the required baseline cannot be identified, the system must not select a convenient alternative.
4.5 Configuration verification architecture
Verification inputs
Verified hardware inventory

Stage 03 inventory manifest and evidence references.
Approved configuration baseline

Hardware profile, firmware baseline, security policy, and configuration policy.
Observed configuration

Firmware, BIOS/UEFI, device configuration, security settings, and platform state.
Configuration Verification Engine

Compares expected and observed configuration, detects deviations, checks authorization, and produces verification evidence.
COMPLIANT
Continue
DEVIATION
Hold / Review
4.6 Detailed execution procedure
The following timings are proposed engineering targets for a standard server with accessible management interfaces.
Step	Action	Responsible actor	Proposed time limit
04.01	Receive the Stage 03 inventory manifest	QDH Controller	5 seconds
04.02	Verify inventory manifest integrity	Configuration Verification Agent	10 seconds
04.03	Retrieve the approved hardware profile	Configuration Verification Agent	15 seconds
04.04	Retrieve the approved firmware baseline	Firmware Management Agent	15 seconds
04.05	Verify baseline versions and approval status	QDH Controller	15 seconds
04.06	Compare system model and platform configuration	Configuration Verification Agent	30 seconds
04.07	Compare processor configuration	Configuration Verification Agent	30 seconds
04.08	Compare memory configuration	Configuration Verification Agent	30 seconds
04.09	Compare storage and controller configuration	Configuration Verification Agent	45 seconds
04.10	Compare network configuration	Configuration Verification Agent	30 seconds
04.11	Compare expansion and peripheral configuration	Configuration Verification Agent	30 seconds
04.12	Verify BIOS/UEFI settings	Configuration Verification Agent	45 seconds
04.13	Verify firmware versions	Firmware Management Agent	60 seconds
04.14	Verify hardware-management controller configuration	Firmware Management Agent	45 seconds
04.15	Verify boot configuration	Configuration Verification Agent	30 seconds
04.16	Verify security-related hardware settings	Security Verification Agent	60 seconds
04.17	Verify power and cooling configuration	Configuration Verification Agent	45 seconds
04.18	Compare current configuration with previous approved configuration	Configuration Verification Agent	30 seconds
04.19	Classify all detected deviations	Configuration Verification Agent	30 seconds
04.20	Check change authorization for permitted deviations	QDH Controller	30 seconds
04.21	Independently verify critical configuration results	Independent Verification Agent	2 minutes
04.22	Generate configuration verification report	Configuration Verification Agent	30 seconds
04.23	Commit report and evidence references	QDH Controller	15 seconds
04.24	Record the stage decision	QDH Controller	10 seconds
04.25	Forward compliant asset to Stage 05	QDH Controller	10 seconds
Proposed standard target: 15 minutes. If firmware updates, physical configuration changes, or reboot-dependent verification are required, those activities require separately authorized change windows and deadlines.
4.7 Configuration baseline requirements
The approved hardware profile must define the expected configuration for each supported hardware class.
Configuration area	Verification requirements
System platform	Approved manufacturer, model, platform revision
Processor	Supported architecture, model, configuration, required capabilities
Memory	Required capacity, supported type, permitted arrangement
Storage	Approved device types, controller modes, required capacity
Network	Approved adapters, interfaces, and required capabilities
BIOS/UEFI	Approved firmware and required platform settings
Boot	Approved boot mode and permitted boot devices
Security	Required platform security capabilities and settings
Management	Approved management controller and access configuration
Power	Approved power configuration
Cooling	Required cooling capabilities and health reporting
Firmware	Approved versions or explicitly permitted version ranges
The baseline must distinguish:
- Mandatory settings.
- Optional settings.
- Permitted variations.
- Prohibited settings.
- Settings requiring security approval.
- Settings requiring physical intervention.
4.8 Firmware verification requirements
Firmware verification must cover all applicable components, not only system BIOS/UEFI.

The verification process should include:
1. System BIOS/UEFI.
2. Baseboard Management Controller firmware.
3. Storage controller firmware.
4. Storage device firmware, where required.
5. Network adapter firmware.
6. Processor microcode information, where exposed and relevant.
7. Other qualification-relevant device firmware.
For each component, the system must record:
- Component identity.
- Reported firmware version.
- Approved firmware version or range.
- Firmware source.
- Verification timestamp.
- Verification result.
- Evidence reference.
A version match alone does not prove firmware authenticity or integrity.

Where supported, verification should also establish firmware provenance, trusted update status, and integrity evidence.

Firmware updates must be authorized, traceable, and followed by a new verification pass.
4.9 Security configuration verification
The security verification process must examine the applicable security baseline.

This may include:
- Secure Boot configuration.
- TPM presence and reported state.
- Platform security capabilities.
- Hardware-management access controls.
- Debug interface policy.
- Firmware update protection.
- Boot device restrictions.
- Management network isolation.
- Required security monitoring capabilities.
A security-sensitive deviation must be reviewed by the Security Officer.

No security control may be disabled merely to make a qualification test pass.
4.10 Deviation classification
Every deviation must be assigned one of the following classifications.
Classification	Meaning	Required action
COMPLIANT	Matches approved baseline	Continue
PERMITTED_VARIATION	Explicitly allowed variation	Record and continue
CHANGE_REQUIRED	Correctable configuration difference	Authorized remediation
CHANGE_UNAUTHORIZED	Change lacks valid authorization	Hold and investigate
SECURITY_VIOLATION	Security baseline breached	Security review and hold
FIRMWARE_UNTRUSTED	Firmware authenticity or integrity cannot be established	Hold
BASELINE_UNAVAILABLE	Required approved baseline unavailable	Hold
VERIFICATION_UNAVAILABLE	Required verification cannot be completed	Hold or authorized alternate verification
PERMANENT_INCOMPATIBILITY	Hardware cannot satisfy mandatory requirements	Reject qualification
A permitted variation must be documented in the approved baseline or supported by a specific authorized exception.

An informal verbal approval is insufficient.
4.11 Configuration remediation procedure
When a correctable deviation is identified:
1. Create a configuration deviation record.
2. Identify the affected component and setting.
3. Record the observed and expected values.
4. Determine the security and operational impact.
5. Obtain required change authorization.
6. Assign an Infrastructure Engineer.
7. Define the permitted correction.
8. Execute the approved change.
9. Record all changes and relevant evidence.
10. Repeat the affected verification steps.
11. Perform independent verification where required.
12. Close the deviation only after successful verification.
The previous configuration evidence must remain preserved.

A correction must generate a new configuration snapshot rather than overwriting the old one.
4.12 Decision outcomes
Outcome	Condition	Process consequence
CONFIGURATION_COMPLIANT	All mandatory settings satisfy baseline	Proceed to Stage 05
COMPLIANT_WITH_VARIATIONS	All variations are explicitly permitted	Proceed with deviation record
REMEDIATION_REQUIRED	Correctable deviation exists	Enter authorized remediation
SECURITY_REVIEW_REQUIRED	Security deviation detected	Hold
FIRMWARE_VERIFICATION_FAILED	Firmware requirements not satisfied	Hold
BASELINE_UNAVAILABLE	Approved baseline cannot be retrieved	Hold
VERIFICATION_INCOMPLETE	Required verification not completed	Hold
PERMANENT_INCOMPATIBILITY	Mandatory requirement cannot be met	Reject or retire according to policy
4.13 Timeout and escalation rules
Condition	Initial response	Escalation
Hardware profile unavailable	Hold	Configuration policy owner
Firmware baseline unavailable	Hold	Firmware Management owner
Firmware version mismatch	Hold	Infrastructure Engineer
Firmware integrity cannot be established	Hold	Security Officer
BIOS/UEFI configuration mismatch	Hold	Infrastructure Engineer
Unauthorized configuration change	Hold and investigate	Security Officer
Security baseline violation	Hold	Security Officer
Remediation deadline expires	Keep asset on hold	Infrastructure management
Verification report integrity failure	Reject report	QDH operations authority
A remediation deadline must be assigned separately from the verification execution deadline.
4.14 Forwarding and loopback rules
Normal route
CONFIGURATION_COMPLIANT
Stage 05 — Hardware Qualification
Permitted variation
COMPLIANT_WITH_VARIATIONS
Stage 05 with approved deviation
Correctable deviation
REMEDIATION_REQUIRED
Authorized configuration correction
After remediation, repeat the affected verification steps and regenerate the verification report.

Security or firmware failure
SECURITY_REVIEW_REQUIRED
Security investigation
A configuration change must never automatically trigger production activation. It must return through the appropriate verification path.
4.15 Required audit records
process_run_id
asset_id
inventory_manifest_id
configuration_verification_id
hardware_profile_id
hardware_profile_version
firmware_baseline_id
firmware_baseline_version
configuration_policy_version
security_policy_version
verification_started_at_utc
verification_completed_at_utc
verification_agent
component_identifier
configuration_parameter
expected_value
observed_value
verification_result
firmware_component
firmware_version
firmware_integrity_result
deviation_id
deviation_classification
change_authorization_reference
remediation_reference
previous_configuration_reference
current_configuration_reference
independent_verifier
decision
decision_reason
error_code
evidence_reference
previous_stage
next_stage
approval_reference
The configuration report must be immutable after commitment. Corrections must be recorded as new versions with links to the previous report.
4.16 Stage completion criteria
- [ ] Stage 03 inventory manifest is valid.
- [ ] Approved hardware profile is identified.
- [ ] Approved firmware baseline is identified.
- [ ] Configuration policy is identified.
- [ ] Security policy is identified.
- [ ] Hardware configuration comparisons are complete.
- [ ] Firmware verification is complete.
- [ ] BIOS/UEFI verification is complete.
- [ ] Security configuration verification is complete.
- [ ] Deviations have been classified.
- [ ] Unauthorized changes have been resolved or held.
- [ ] Required remediation has been completed.
- [ ] Independent verification has completed.
- [ ] Configuration report integrity has been verified.
- [ ] Audit evidence has been committed.
Only CONFIGURATION_COMPLIANT or properly authorized COMPLIANT_WITH_VARIATIONS assets may proceed to Stage 05.
4.17 Stage acceptance criteria
The implementation conforms to Stage 04 when:
1. Every asset is checked against a version-controlled approved baseline.
2. Firmware verification covers all applicable qualification-relevant components.
3. Unauthorized configuration changes are detected.
4. Security-sensitive deviations cannot be silently accepted.
5. Firmware updates require authorization and post-update verification.
6. Permitted variations are explicitly documented.
7. Configuration remediation preserves historical evidence.
8. Failed or incomplete verification prevents normal advancement.
9. Verification results are independently reviewable.
10. Configuration verification does not itself establish hardware qualification.
4.18 Stage 04 summary
15 minutes
Proposed standard verification target
Primary owner

Configuration Verification Agent
Firmware verification

Firmware Management Agent
Security oversight

Security Officer
Primary output

Verified Configuration Report
Next stage

Stage 05 — Hardware Qualification
Safety requirement

No unapproved configuration
Next: Stage 05 — Hardware Qualification and Acceptance Testing.

This is where we establish the actual qualification criteria for the physical server: functional tests, reliability checks, performance thresholds, hardware health, failure detection, test evidence, pass/fail rules, and independent qualification approval.

next
Stage 05 — Hardware Qualification and Acceptance Testing
Foundational procedure
 Proposed time limits

5.1 Purpose
The purpose of this stage is to determine whether the registered, identified, and correctly configured physical hardware is suitable for its intended QDH role.

Stages 02–04 establish:
- Which physical asset is being processed.
- What components are installed.
- Whether the hardware configuration matches an approved baseline.
Stage 05 establishes whether the hardware actually functions reliably and satisfies the applicable qualification requirements.

The qualification process must produce an evidence-based decision. A hardware inventory or configuration match alone is insufficient to establish qualification.

Important distinction: Passing Stage 05 qualifies the physical hardware against its approved hardware profile. It does not yet commission a physical engine, provision a virtual engine, or authorize SMART identity allocation.
5.2 Scope
This stage covers:
1. Platform health assessment.
2. Processor functionality.
3. Memory integrity and functionality.
4. Storage functionality and health.
5. Storage-controller functionality.
6. Network-interface functionality.
7. Hardware security component availability.
8. Power and cooling health.
9. Hardware-management functionality.
10. System stability under approved workloads.
11. Error and fault detection.
12. Qualification evidence and independent approval.
The applicable hardware profile must determine which tests are mandatory, optional, or not applicable.

Testing must use approved diagnostic procedures and manufacturer-supported operating limits. It must not deliberately exceed hardware safety limits.
5.3 Responsible actors
Actor	Responsibility
QDH Controller	Orchestrates the qualification workflow
Hardware Qualification Agent	Executes automated qualification tests
Infrastructure Engineer	Handles physical inspection and authorized remediation
Diagnostic Agent	Executes component-specific diagnostic procedures
Monitoring Agent	Collects health, temperature, power, and error telemetry
Independent Verification Agent	Independently verifies critical test results
Security Officer	Reviews security-related hardware failures
Release Authority	Approves final qualification status
Auditor	Reviews qualification evidence and decisions
The Hardware Qualification Agent executes tests. It must not independently approve its own exceptional test overrides.
5.4 Required input information
Field	Required	Description
process_run_id	Yes	Current workflow execution
asset_id	Yes	Registered physical asset
inventory_manifest_id	Yes	Verified Stage 03 inventory
configuration_verification_id	Yes	Successful Stage 04 report
hardware_profile_id	Yes	Applicable hardware profile
hardware_profile_version	Yes	Exact approved profile version
qualification_protocol_id	Yes	Applicable test protocol
qualification_protocol_version	Yes	Exact protocol version
diagnostic_agent_version	Yes	Diagnostic software version
test_environment	Yes	Controlled testing environment
test_authorization_reference	Yes	Authorization to execute qualification
previous_qualification_reference	Conditional	Earlier qualification evidence
approved_test_limits	Yes	Component-specific test limits
The approved profile must define the expected test coverage and acceptance thresholds before qualification begins.

If a required threshold is missing, the system must not invent one during test execution.
5.5 Qualification architecture
Qualification inputs
Verified hardware inventory

Identifies the actual components being tested.
Approved configuration baseline

Defines the permitted hardware and firmware configuration.
Qualification test protocol

Defines tests, thresholds, duration, evidence, and acceptance criteria.
Hardware Qualification Engine

Executes tests, collects telemetry, evaluates results, correlates faults, and generates the qualification report.
PASS
Eligible for commissioning
FAIL
Hold / remediation
5.6 Detailed execution procedure
The following are proposed initial engineering targets for a standard server. They assume the diagnostic environment and test tools are already available.
Step	Action	Responsible actor	Proposed time limit
05.01	Receive the Stage 04 configuration report	QDH Controller	5 seconds
05.02	Verify configuration report integrity	Qualification Agent	10 seconds
05.03	Retrieve the approved qualification protocol	Qualification Agent	15 seconds
05.04	Verify protocol version and test authorization	QDH Controller	15 seconds
05.05	Verify test environment readiness	Diagnostic Agent	30 seconds
05.06	Establish initial hardware health snapshot	Monitoring Agent	30 seconds
05.07	Execute platform health diagnostics	Diagnostic Agent	2 minutes
05.08	Execute processor functionality tests	Diagnostic Agent	5 minutes
05.09	Execute memory functionality and integrity tests	Diagnostic Agent	10 minutes
05.10	Execute storage functionality and health tests	Diagnostic Agent	10 minutes
05.11	Execute storage-controller diagnostics	Diagnostic Agent	5 minutes
05.12	Execute network-interface diagnostics	Diagnostic Agent	5 minutes
05.13	Verify hardware security component availability	Security Verification Agent	2 minutes
05.14	Verify power and cooling health	Monitoring Agent	5 minutes
05.15	Verify hardware-management functionality	Diagnostic Agent	3 minutes
05.16	Execute approved system integration tests	Hardware Qualification Agent	10 minutes
05.17	Execute approved stability and workload tests	Hardware Qualification Agent	15 minutes
05.18	Collect final health and error telemetry	Monitoring Agent	2 minutes
05.19	Compare results with approved thresholds	Qualification Agent	2 minutes
05.20	Correlate errors and test failures	Qualification Agent	2 minutes
05.21	Generate qualification evidence package	Qualification Agent	2 minutes
05.22	Independently verify critical results	Independent Verification Agent	5 minutes
05.23	Record qualification decision	QDH Controller	30 seconds
05.24	Obtain required qualification approval	Release Authority	5 minutes
05.25	Commit final qualification record	QDH Controller	30 seconds
05.26	Forward qualified hardware to Stage 06	QDH Controller	10 seconds
Proposed target: approximately 90 minutes of test execution and review, excluding hardware repairs, reboots, extended soak tests, and external approval delays. Actual limits must be validated against the supported hardware profiles.
5.7 Component qualification requirements
A. Platform health
The platform health test must establish that:
- The system reports a healthy operational state.
- Required hardware components are detected.
- No disqualifying platform faults are active.
- Hardware-management telemetry is available where required.
- No unresolved hardware fault prevents qualification.
The test must collect the platform's health status and associated diagnostic evidence.
B. Processor qualification
The processor test must verify:
- Installed processor count.
- Processor model and architecture.
- Required instruction-set capabilities.
- Correct processor enumeration.
- Approved processor configuration.
- Diagnostic functionality.
- Reported processor faults.
- Stability under the approved test workload.
The test must use manufacturer-supported diagnostic methods and approved operating limits.

A processor model that is technically functional but not supported by the approved hardware profile must not pass qualification.
C. Memory qualification
Memory tests must verify:
- Installed memory capacity.
- Module identification.
- Supported memory type.
- Approved memory arrangement.
- Memory-controller health.
- Error reporting and correction telemetry, where supported.
- Successful completion of the approved memory diagnostic.
Any uncorrectable memory error or other disqualifying condition defined by the profile must result in failure.

Correctable errors must be evaluated against the approved thresholds. They must not automatically be ignored.
D. Storage qualification
Storage tests must verify:
- Device presence and identity.
- Device capacity.
- Interface compatibility.
- Controller visibility.
- Device health.
- Reported media and controller errors.
- Approved storage configuration.
- Successful read/write functionality using an approved, non-destructive diagnostic method.
Data protection requirement: Qualification tests must not unintentionally overwrite existing data. Destructive storage diagnostics require a separately authorized test environment and explicit approval.
E. Network qualification
Network tests must verify:
- Required network interfaces are detected.
- Adapter identity matches the inventory.
- Link status is available.
- Required interface capabilities are supported.
- Approved connectivity tests succeed.
- Error counters are within the defined profile limits.
- Network configuration matches the approved baseline.
Network tests must use authorized test endpoints and must not scan or disrupt unrelated systems.
F. Security hardware qualification
Security hardware checks must verify the required presence and operational state of applicable components, such as:
- TPM or equivalent supported hardware security component.
- Platform security capabilities.
- Required hardware identity reporting.
- Security-related health and diagnostic status.
A reported component's presence is not, by itself, proof of secure operation. Required security properties must be verified using the applicable security protocol.
G. Power and cooling qualification
Power and cooling verification must establish:
- Required power components are present.
- Power telemetry is available.
- Cooling components are detected where supported.
- Reported thermal conditions are within approved operating limits.
- No disqualifying power or cooling fault exists.
- Health monitoring is functioning.
Temperature and power limits must come from the approved hardware profile and manufacturer specifications.
H. Hardware-management qualification
The test must verify:
- Management controller availability.
- Authorized management access.
- Hardware inventory reporting.
- Health telemetry reporting.
- Event and fault reporting.
- Management interface configuration.
An unavailable required management function must be classified as a failure or hold condition according to the hardware profile.
5.8 Stability and workload testing
Component-level tests are not sufficient to establish overall system stability.

The qualification protocol must therefore include an approved system-level workload test.

It should verify:
1. The system can complete the defined workload.
2. Required components remain operational.
3. No disqualifying hardware errors occur.
4. Thermal and power conditions remain within approved limits.
5. Monitoring remains functional.
6. The system remains responsive.
7. The test completes within its permitted duration.
The workload must be representative of the intended hardware role.

The protocol must specify whether the workload is:
- Functional.
- Performance-oriented.
- Stability-oriented.
- Integration-oriented.
These test types must not be treated as interchangeable.

A short functional test does not establish long-duration reliability. Where longer observation is required, the profile must define a separate qualification or soak-test requirement.
5.9 Test execution control
Every test case must have a controlled definition.
Test property	Required definition
test_case_id	Unique test identifier
test_name	Descriptive name
test_category	Component or system test category
test_protocol_version	Applicable protocol version
prerequisites	Required conditions
execution_method	Approved diagnostic method
execution_timeout	Maximum execution duration
acceptance_threshold	Required result
evidence_requirements	Required output and telemetry
failure_conditions	Conditions that produce failure
retry_policy	Permitted retry behavior
safety_constraints	Operating restrictions
approval_requirements	Required authorizations
The test engine must not dynamically change a test threshold simply because a test is failing.
5.10 Failure and retry rules
A failed test must be classified before any retry.
Finding	Required response
Transient diagnostic communication failure	Bounded retry if authorized
Missing required hardware	FAIL or HOLD
Uncorrectable component error	FAIL
Correctable error within approved limits	Record and evaluate
Correctable error beyond approved limits	FAIL
Thermal or power limit violation	Stop affected test and HOLD
Diagnostic software failure	INCONCLUSIVE
Test environment unavailable	UNAVAILABLE
Inconsistent test evidence	INCONCLUSIVE
Repeated identical failure	Stop retries and investigate
A retry must not erase the original result.

The record must identify:
- Original test attempt.
- Failure classification.
- Retry authorization.
- Retry count.
- Retry result.
- Final disposition.
The number of permitted retries must be specified by the applicable test protocol.
5.11 Qualification decision rules
The Hardware Qualification Engine must produce one of the following outcomes.
Outcome	Meaning	Process consequence
QUALIFIED	All mandatory tests passed	Eligible for Stage 06
QUALIFIED_WITH_APPROVED_VARIATIONS	All mandatory tests passed with authorized variations	Eligible for Stage 06
FAILED	One or more mandatory tests failed	Hold and remediation or rejection
INCONCLUSIVE	Evidence insufficient to establish qualification	Investigation
TEST_TIMEOUT	A required test exceeded its limit	Apply failure policy
TEST_UNAVAILABLE	A required test could not execute	Hold
MANUAL_REVIEW	Authorized human decision required	Hold pending decision
PERMANENTLY_UNSUITABLE	Hardware cannot satisfy mandatory profile requirements	Reject or retire
A QUALIFIED_WITH_APPROVED_VARIATIONS result must reference the exact approved variation and its authorization.

No variation may waive a mandatory safety or security requirement unless the governing specification explicitly permits that exception.
5.12 Remediation procedure
When hardware fails a correctable test:
1. Create a hardware failure record.
2. Identify the affected component.
3. Preserve the original diagnostic evidence.
4. Determine whether the failure is hardware, firmware, configuration, or test-environment related.
5. Assign an authorized remediation owner.
6. Obtain change authorization where required.
7. Perform the corrective work.
8. Update the asset history and hardware inventory where necessary.
9. Repeat Stage 03 or Stage 04 if the remediation changes relevant hardware or configuration.
10. Repeat all affected Stage 05 tests.
11. Independently verify the retest evidence.
12. Record the final qualification decision.
A hardware replacement may require a new inventory manifest and a new qualification run.

A failed asset must not be made eligible simply by changing its recorded status.
5.13 Timeout and escalation rules
Condition	Immediate response	Escalation
Test environment unavailable	Hold qualification	Infrastructure Engineer
Processor diagnostic failure	Stop affected qualification path	Hardware Engineer
Memory diagnostic failure	Hold qualification	Hardware Engineer
Storage diagnostic failure	Protect existing data and hold	Storage Engineer
Network diagnostic failure	Hold affected qualification	Network Engineer
Thermal or power safety threshold exceeded	Stop affected test safely	Infrastructure Engineer
Security hardware failure	Hold	Security Officer
Diagnostic agent failure	Mark test inconclusive	QDH operations authority
Repeated test failure	Stop retries	Qualification Lead
Independent verification failure	Reject qualification report	Independent Verification Agent
Approval deadline expires	Retain pending status	Release Authority supervisor
Safety-related conditions must take priority over execution deadlines.

A test must stop safely when continuing could exceed an approved operating limit or damage the asset.
5.14 Forwarding and loopback rules
Successful qualification
QUALIFIED
Stage 06 — Physical Engine Commissioning
Approved variations
QUALIFIED_WITH_APPROVED_VARIATIONS
Stage 06 with recorded authorization
Correctable failure
FAILED
Remediation and retesting
Repeat affected discovery, configuration verification, and qualification tests as required by the remediation.

Insufficient evidence
INCONCLUSIVE
Investigation
Permanent incompatibility
PERMANENTLY_UNSUITABLE
Controlled rejection or retirement
The QDH Controller must prevent Stage 06 from starting until the qualification record has been committed and the required approval has been obtained.
5.15 Required audit records
Every test execution must produce a traceable record.
process_run_id
asset_id
qualification_run_id
inventory_manifest_id
configuration_verification_id
hardware_profile_id
hardware_profile_version
qualification_protocol_id
qualification_protocol_version
diagnostic_agent_version
test_environment
test_case_id
test_category
test_attempt
test_started_at_utc
test_completed_at_utc
test_execution_status
expected_threshold
observed_result
component_identifier
component_health_status
error_code
failure_classification
retry_authorization_reference
remediation_reference
telemetry_reference
evidence_reference
evidence_integrity_reference
independent_verifier
qualification_decision
decision_reason
release_approval_reference
previous_stage
next_stage
The qualification report must preserve the results of every test attempt, including failed and incomplete attempts.

The final report must identify the exact hardware inventory, configuration baseline, and test protocol used.
5.16 Stage completion criteria
- [ ] Stage 04 configuration verification passed.
- [ ] Approved hardware profile is available.
- [ ] Qualification protocol is available.
- [ ] Test environment readiness is established.
- [ ] Initial hardware health snapshot is recorded.
- [ ] All mandatory component tests have executed.
- [ ] Required system-level tests have executed.
- [ ] Power and cooling limits were respected.
- [ ] All failures and deviations have been classified.
- [ ] Retry limits have been respected.
- [ ] Required remediation has been completed.
- [ ] Required retests have passed.
- [ ] Qualification evidence package is complete.
- [ ] Independent verification has completed.
- [ ] Release Authority approval has been recorded where required.
- [ ] Final qualification record has been committed.
Only QUALIFIED or properly authorized QUALIFIED_WITH_APPROVED_VARIATIONS hardware may proceed to Stage 06.
5.17 Stage acceptance criteria
The implementation conforms to Stage 05 when:
1. Every supported hardware profile has a defined qualification protocol.
2. Every mandatory test has an explicit acceptance threshold.
3. Tests use approved diagnostic methods and safe operating limits.
4. Component failures are detected and recorded.
5. System-level stability is evaluated separately from component functionality.
6. Failed tests cannot be silently discarded.
7. Retries are bounded and auditable.
8. Remediation does not erase previous qualification evidence.
9. Independent verification is applied to critical results.
10. Hardware qualification approval is traceable.
11. An unqualified asset cannot enter physical engine commissioning.
12. Qualification does not itself authorize virtual engine provisioning or SMART identity allocation.
5.18 Stage 05 summary
90 minutes
Proposed standard qualification target
Primary owner

Hardware Qualification Agent
Independent verification

Independent Verification Agent
Final approval

Release Authority
Primary output

Hardware Qualification Report
Next stage

Stage 06 — Physical Engine Commissioning
Safety requirement

No unqualified hardware enters commissioning
5.19 Important architectural distinction
We now have five foundational stages:
Stage	Establishes	Primary output
01	Why the process is authorized	Process execution record
02	Which physical asset is involved	Authoritative asset record
03	What hardware is installed	Hardware inventory manifest
04	Whether its configuration is approved	Configuration verification report
05	Whether the hardware passes qualification	Hardware qualification report
The next stage changes the subject from hardware qualification to engine identity and commissioning.

Next: Stage 06 — Physical Engine Commissioning and Identity Establishment.

This stage will define how a qualified physical server becomes an officially recognized physical engine, how its engine identity is established, how its SMART class association is verified, and how commissioning authority is recorded without prematurely creating a virtual engine or allocating SMART identities.

next
Stage 06 — Physical Engine Commissioning and Identity Establishment
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 06 of 12
Status: Proposed normative workflow — time limits are provisional engineering targets pending validation.
06.1 Purpose
This stage establishes that a qualified physical server or hardware platform is ready to host an authorized QDH physical engine.

It establishes and verifies the physical platform identity, its commissioning authorization, its intended engine role, and its association with the approved hardware and configuration records.

This stage does not:
- Provision a virtual engine.
- Create or activate a virtual_engines database record.
- Allocate SMART IDs or local coordinates.
- Independently assign class_id or engine_id outside the authority and rules defined by the frozen QDH specification.
- Authorize production allocation or identity issuance.
The principal output is a Physical Engine Commissioning Record.
06.2 Scope
The stage covers:
1. Verification of hardware qualification.
2. Confirmation of physical platform identity.
3. Establishment of a stable physical_node_id.
4. Verification of intended engine class and deployment authorization.
5. Physical platform readiness checks.
6. Verification of management and monitoring access.
7. Confirmation of secure administrative control.
8. Establishment of the physical engine commissioning record.
9. Independent verification and release decision.
Identity distinction
Identifier	Meaning
asset_id	Registered physical hardware asset
physical_node_id	Stable identifier for the physical platform or node
class_id	Authorized SMART identity class
engine_id	Logical engine coordinate within the class
generation_epoch	QDH lifecycle generation value
SMART ID	Individual identity issued within the applicable coordinate space
These identifiers must not be treated as interchangeable.

A physical server is not automatically equivalent to one engine. The approved architecture determines whether a physical platform hosts one or multiple engines.

The SQL reference schema stores physical_node_id in virtual_engines; it does not define a separate physical_engines table. Therefore, this stage records commissioning evidence without prematurely creating the virtual-engine database record. Stage 07 handles virtual-engine provisioning.
06.3 Responsible roles
Role	Responsibility
QDH Controller	Orchestrates the stage and enforces workflow transitions
Physical Commissioning Agent	Performs automated commissioning checks
Infrastructure Engineer	Handles physical installation and infrastructure readiness
Hardware Management Agent	Verifies BMC, management interfaces, and platform telemetry
Security Officer	Verifies security and administrative controls
Independent Verification Agent	Independently checks identity and commissioning evidence
Release Authority	Approves or rejects commissioning
Asset Registry Agent	Maintains the authoritative physical asset association
Auditor	Reviews records and evidence
No single person should both perform and independently approve a critical commissioning decision.
06.4 Required inputs
Input	Requirement
process_run_id	Required
asset_id	Required
inventory_manifest_id	Required
configuration_verification_id	Required
hardware_qualification_id	Required
hardware_profile_id and version	Required
commissioning_protocol_id and version	Required
physical_node_id	Existing or generated under an authorized registry procedure
Intended class_id	Required when the deployment mapping is specified
Intended engine_id	Required only when an authorized mapping has already been established
Target environment	Required
Facility and rack/location	Required
Management endpoint reference	Required
Security policy version	Required
Commissioning authorization reference	Required
Responsible infrastructure owner	Required
Independent verifier	Required
A missing mandatory input results in ON_HOLD, MANUAL_REVIEW, or REJECTED, depending on the cause. It must never be silently treated as a pass.
06.5 Process architecture
06.6 Detailed procedure and time limits
The following limits are proposed targets for a standard, already-installed server. They exclude authorized infrastructure changes, physical repairs, and external approval delays.
Step	Action	Responsible	Target
06.01	Receive Stage 05 qualification result	QDH Controller	5 sec
06.02	Verify process and asset references	QDH Controller	5 sec
06.03	Verify qualification record and evidence integrity	Independent Verification Agent	30 sec
06.04	Retrieve approved commissioning protocol	Commissioning Agent	15 sec
06.05	Verify protocol version and authorization	QDH Controller	15 sec
06.06	Confirm asset location and physical possession	Infrastructure Engineer	2 min
06.07	Retrieve hardware inventory and configuration records	Commissioning Agent	30 sec
06.08	Discover physical platform identity	Hardware Management Agent	1 min
06.09	Reconcile manufacturer, model, serial, board, and management identifiers	Commissioning Agent	1 min
06.10	Retrieve or establish physical_node_id through the authorized registry	Asset Registry Agent	30 sec
06.11	Check uniqueness and historical associations of physical_node_id	Commissioning Agent	30 sec
06.12	Verify intended deployment and class authorization	QDH Controller	30 sec
06.13	Verify engine mapping authorization, if already assigned	QDH Controller	30 sec
06.14	Verify power, cooling, and physical connectivity	Infrastructure Engineer	2 min
06.15	Verify management interface availability	Hardware Management Agent	1 min
06.16	Verify authorized administrative access	Security Officer	1 min
06.17	Verify monitoring and telemetry availability	Monitoring Agent	1 min
06.18	Verify platform time and event-log continuity	Commissioning Agent	30 sec
06.19	Verify physical node is not restricted or retired	Asset Registry Agent	15 sec
06.20	Generate commissioning evidence manifest	Commissioning Agent	30 sec
06.21	Independently verify identity and evidence	Independent Verification Agent	2 min
06.22	Evaluate mandatory checks and unresolved deviations	QDH Controller	30 sec
06.23	Submit commissioning decision	QDH Controller	15 sec
06.24	Approve or reject commissioning	Release Authority	2 min
06.25	Commit the commissioning record	QDH Controller	15 sec
06.26	Forward approved record to Stage 07	QDH Controller	10 sec
Proposed standard workflow target: approximately 15 minutes, excluding physical work and external delays.

If a manual inspection or infrastructure change cannot finish within its assigned limit, the controller must create a deadline extension request with an owner, reason, approval, and revised deadline.
06.7 Physical platform identity rules
06.7.1 Stable physical identity
physical_node_id must:
- Be unique within its defined registry scope.
- Be permanently associated with the physical platform identity.
- Have an authoritative creation or retrieval record.
- Be traceable to the registered asset_id.
- Remain distinguishable from class_id and engine_id.
- Never be silently reassigned to unrelated physical hardware.
If a hardware replacement changes the physical platform identity, the replacement must receive its own registered physical identity. The predecessor relationship must be preserved.
06.7.2 Identity reconciliation
The commissioning agent must compare available identity sources, including:
- Asset registry.
- Manufacturer and serial information.
- Board and platform identifiers.
- Hardware management controller.
- Firmware/platform discovery.
- Previously approved inventory manifests.
A conflict between authoritative records must result in IDENTITY_CONFLICT or MANUAL_REVIEW.

A single successful discovery source must not automatically override contradictory evidence.
06.7.3 Engine mapping authorization
The intended class and engine mapping must originate from an authorized QDH process.

The commissioning workflow must not invent or independently choose:
- A class_id.
- An engine_id.
- A generation epoch.
- A local coordinate range.
- An allocation authority.
If the mapping has not yet been established, the commissioning record may identify the intended deployment class or role while leaving the engine coordinate unassigned.

Any reservation or assignment must follow the frozen QDH specification and the authorized allocation procedure.
06.8 Infrastructure and management readiness
The automated commissioning agent must verify:
Area	Required verification
Physical installation	Asset and installation location match the approved record
Power	Power availability and monitoring are operational
Cooling	Cooling telemetry is available and within approved limits
Network	Required interfaces and authorized connectivity are available
Management	Management controller is reachable and authenticated
Monitoring	Required telemetry can be collected
Time	Platform time and event records meet the approved policy
Administration	Access is restricted to authorized principals
Security	Required security controls are enabled and verifiable
Maintenance	Maintenance and support ownership are recorded
An unavailable monitoring or management function is not equivalent to a successful check.
06.9 Security and administrative controls
Before commissioning approval:
1. Management access must use authorized identities.
2. Default or unauthorized administrative access must not remain enabled.
3. Management interfaces must follow the approved network isolation policy.
4. Security-relevant events must be collected.
5. Administrative actions must be attributable to a principal.
6. Unapproved debug or maintenance access must be disabled or explicitly authorized.
7. Security deviations must be reviewed by the Security Officer.
8. Evidence of access-control verification must be retained.
A mandatory security control cannot be waived through an ordinary operational approval.
06.10 Commissioning evidence manifest
The agent must generate a versioned commissioning evidence record.

Minimum fields:
physical_engine_commissioning_id
process_run_id
asset_id
physical_node_id
inventory_manifest_id
configuration_verification_id
hardware_qualification_id
commissioning_protocol_id
commissioning_protocol_version
hardware_profile_id
hardware_profile_version
target_environment
facility
rack_location
manufacturer
product_model
serial_number
board_identifier
management_controller_identifier
management_endpoint_reference
intended_class_id
intended_engine_id
engine_mapping_authorization_reference
identity_source_records
identity_reconciliation_result
infrastructure_readiness_results
security_verification_results
monitoring_verification_results
deviation_records
commissioning_agent_version
independent_verifier_id
release_authority_id
start_timestamp
completion_timestamp
decision_timestamp
commissioning_result
decision_reason
evidence_manifest_reference
evidence_integrity_reference
previous_commissioning_record_reference
next_stage_reference
The manifest must be versioned. Corrections create a new version and retain the prior version.
06.11 Outcomes and decision rules
Outcome	Meaning	Next action
COMMISSIONED	All mandatory checks passed and approved	Stage 07
COMMISSIONED_WITH_APPROVED_VARIATIONS	Only explicitly permitted deviations remain	Stage 07, subject to approval
IDENTITY_CONFLICT	Physical identity sources conflict	Hold and investigate
PHYSICAL_NODE_ID_CONFLICT	Physical node identifier is duplicated or inconsistent	Hold and investigate
ENGINE_MAPPING_UNAUTHORIZED	Intended mapping lacks valid authorization	Reject or hold
INFRASTRUCTURE_NOT_READY	Required infrastructure condition failed	Remediation
MANAGEMENT_UNAVAILABLE	Required management access cannot be verified	Remediation or hold
SECURITY_REVIEW_REQUIRED	Security deviation requires review	Security review
EVIDENCE_INCOMPLETE	Required commissioning evidence is missing	Complete evidence
COMMISSIONING_TIMEOUT	A mandatory operation exceeded its deadline	Timeout handling
MANUAL_REVIEW	Automated decision is not sufficient	Assigned human review
COMMISSIONING_REJECTED	Commissioning is not authorized or cannot be completed	Stop or requalify
Only COMMISSIONED or an explicitly approved COMMISSIONED_WITH_APPROVED_VARIATIONS result can advance to Stage 07.
06.12 Failure, remediation, and loopback
Failure	Required response
Qualification record missing or invalid	Return to Stage 05 or hold
Inventory does not match physical platform	Return to Stage 03
Configuration or firmware mismatch	Return to Stage 04
Hardware fault discovered	Return to Stage 05 after remediation
Duplicate physical identity	Hold for registry investigation
Unauthorized engine mapping	Return to authorized mapping process
Management or monitoring failure	Infrastructure remediation and retest
Security control failure	Security review and authorized remediation
Evidence-integrity failure	Stop advancement and investigate
Audit commit failure	Stop advancement; do not issue approval
Remediation must preserve the original failure evidence.

If physical hardware is changed, the inventory and configuration records must be updated, and the affected qualification checks must be repeated.

No failed commissioning attempt may be silently overwritten by a later successful attempt.
06.13 Timeouts and escalation
The controller must implement the following rules:
- Every manual task has a named owner and deadline.
- Automated checks use explicit execution timeouts.
- Transient retries are bounded and recorded.
- Repeated failure terminates the retry sequence.
- An extension requires an authorized approver, reason, and revised deadline.
- A timeout produces COMMISSIONING_TIMEOUT, not a pass.
- Unavailable external dependencies produce a recorded hold or inconclusive result.
- Unresolved security or identity conflicts cannot be bypassed by the Release Authority without an explicit permission in the governing specification.
- Every escalation records the previous owner, new owner, reason, and timestamp.
06.14 Audit and logging requirements
The commissioning workflow must record:
- Process and commissioning identifiers.
- Asset and physical node identifiers.
- All input record references and their versions.
- Protocol and agent versions.
- Identity sources and reconciliation results.
- Intended deployment and mapping authorization.
- Every automated check and its result.
- Manual inspection records and responsible persons.
- Security and infrastructure deviations.
- Retry and timeout history.
- Remediation actions.
- Independent verification results.
- Release decision, approver, reason, and timestamp.
- Evidence manifest and integrity reference.
- Forwarding or loopback destination.
Lifecycle-related events must integrate with the existing QDH audit architecture. This stage must not create a competing source of truth for virtual-engine lifecycle state.

Where the QDH audit event stream is authoritative, relevant events must be recorded using the prescribed sequence, epoch, and hash-chain rules. A failure to persist mandatory audit evidence blocks advancement.
06.15 Completion and acceptance criteria
Stage 06 is complete only when all applicable conditions are satisfied:
- [ ] Stage 05 qualification is valid.
- [ ] Asset and inventory references are verified.
- [ ] Physical platform identity is established.
- [ ] physical_node_id is unique and traceable.
- [ ] Identity-source conflicts are resolved.
- [ ] Intended deployment authorization is valid.
- [ ] Any assigned engine mapping has valid authorization.
- [ ] Infrastructure readiness checks pass.
- [ ] Management and monitoring checks pass.
- [ ] Mandatory security controls are verified.
- [ ] All deviations are resolved or explicitly permitted.
- [ ] Commissioning evidence is complete and integrity-checked.
- [ ] Independent verification is complete.
- [ ] Release Authority has approved the result.
- [ ] The commissioning record is committed.
- [ ] The next-stage reference is recorded.
Important: Stage 06 approval establishes physical commissioning readiness. It does not create a virtual engine or authorize SMART ID allocation.
06.16 Stage summary
Item	Definition
Stage	06 — Physical Engine Commissioning
Primary objective	Establish physical platform identity and commissioning readiness
Primary agent	Physical Commissioning Agent
Independent control	Independent Verification Agent
Final authority	Release Authority
Main output	Physical Engine Commissioning Record
Standard target	Approximately 15 minutes
Success result	COMMISSIONED or approved variation
Next stage	Stage 07 — Virtual Engine Provisioning
Failure principle	No approval without verified identity, authorization, and evidence
Next: Stage 07 — Virtual Engine Provisioning and Registration.

This next stage will need particular care around the creation of the virtual_engines record, class/engine coordinate authorization, initial lifecycle state, generation epoch, allocator ownership, and the prohibition on issuing SMART IDs before the engine is properly provisioned.

next
Stage 07 — Virtual Engine Provisioning and Registration
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 07 of 12
Status: Proposed normative workflow — time limits are provisional engineering targets pending validation.
07.1 Purpose
This stage creates and registers an authorized QDH virtual engine using a previously commissioned physical platform.

It establishes the virtual engine's authoritative database record, verifies its class and engine coordinate, initializes its lifecycle state, and establishes the controls required for safe operation.

The primary output is a Virtual Engine Provisioning Record backed by the authoritative virtual_engines database record.

This stage is the first stage in this workflow that creates the virtual-engine record.

It does not authorize ordinary SMART ID allocation until Stage 08 technical verification and Stage 09 operational acceptance have been completed.
07.2 Scope
This stage covers:
1. Verification of physical commissioning.
2. Verification of class and engine coordinate authorization.
3. Allocation-authority verification.
4. Duplicate and conflict detection.
5. Virtual-engine record creation.
6. Physical-node binding.
7. Initial generation epoch and lifecycle-state initialization.
8. Allocator ownership and fencing configuration.
9. Local watermark initialization.
10. Database invariant verification.
11. Independent provisioning verification.
12. Provisioning approval and forwarding.
The stage must comply with the frozen QDH specification, particularly its rules governing engine allocation, lifecycle transitions, generation epochs, and allocator authority.
07.3 Responsible roles
Role	Responsibility
QDH Controller	Orchestrates provisioning and controls stage transitions
Virtual Engine Provisioning Agent	Performs automated provisioning
Allocation Authority	Authorizes class and engine coordinate assignment
Database Provisioning Agent	Creates the authoritative database record
Infrastructure Engineer	Confirms physical-node binding
Security Officer	Verifies allocator credentials and security controls
Independent Verification Agent	Independently verifies provisioning
Release Authority	Approves or rejects provisioning
Auditor	Reviews provisioning evidence and audit records
The Allocation Authority must be authorized to assign the relevant engine coordinate. The provisioning agent must not invent coordinates or independently override allocation policy.
07.4 Required inputs
Input	Requirement
process_run_id	Required
physical_engine_commissioning_id	Required
asset_id	Required
physical_node_id	Required
hardware_qualification_id	Required
configuration_verification_id	Required
class_id	Required
engine_id	Required
generation_epoch	Required according to the QDH initialization rules
active_profile	Required
allocator_lease_id	Required according to the allocator authority procedure
Allocation authorization reference	Required
Target environment	Required
QDH specification version	Required
QDH schema version	Required
Database connection and authorization reference	Required
Provisioning protocol ID and version	Required
Independent verifier	Required
No default or guessed class, engine coordinate, profile, epoch, or allocator authority may be used.
07.5 Provisioning architecture
07.6 Detailed procedure and time limits
The following are provisional targets for a standard provisioning operation where infrastructure and database services are available.
Step	Action	Responsible	Target
07.01	Receive Stage 06 commissioning record	QDH Controller	5 sec
07.02	Verify process and commissioning references	QDH Controller	5 sec
07.03	Verify commissioning evidence integrity	Independent Verification Agent	30 sec
07.04	Verify physical node and asset association	Provisioning Agent	15 sec
07.05	Retrieve allocation authorization	Allocation Authority	30 sec
07.06	Verify authorization scope and validity	QDH Controller	15 sec
07.07	Verify authorized class_id	Provisioning Agent	10 sec
07.08	Verify authorized engine_id	Provisioning Agent	10 sec
07.09	Check existing engine and coordinate records	Database Provisioning Agent	30 sec
07.10	Check tombstone and historical restrictions	Database Provisioning Agent	30 sec
07.11	Verify allocation authority and fencing status	Security Officer / Allocation Authority	30 sec
07.12	Verify profile compatibility	Provisioning Agent	15 sec
07.13	Verify initial epoch requirements	Provisioning Agent	15 sec
07.14	Verify allocator ownership and lease	Allocation Authority	30 sec
07.15	Verify physical-node binding	Infrastructure Engineer	15 sec
07.16	Prepare the virtual-engine record	Provisioning Agent	15 sec
07.17	Create the record transactionally	Database Provisioning Agent	30 sec
07.18	Read back the committed record	Database Provisioning Agent	15 sec
07.19	Verify all database invariants	Provisioning Agent	30 sec
07.20	Verify audit event and evidence references	QDH Controller	30 sec
07.21	Independently verify the provisioned record	Independent Verification Agent	1 min
07.22	Evaluate provisioning result	QDH Controller	15 sec
07.23	Submit provisioning decision	QDH Controller	10 sec
07.24	Approve or reject provisioning	Release Authority	2 min
07.25	Commit provisioning evidence	Database Provisioning Agent	15 sec
07.26	Forward approved record to Stage 08	QDH Controller	10 sec
Proposed standard target: approximately 7 minutes, excluding external allocation approval and database outages.
07.7 Coordinate authorization and uniqueness
07.7.1 Coordinate assignment
The pair:
\[
(class\_id,\ engine\_id)
\]
identifies the engine coordinate in the QDH namespace.

The provisioning workflow must verify that:
- The class is valid under the frozen specification.
- The engine coordinate is within the permitted range.
- The assignment was issued by an authorized allocation authority.
- The coordinate is not already assigned incompatibly.
- No historical restriction prohibits its use.
- The authorization applies to the requested environment and operation.
The workflow must not infer that an unused-looking coordinate is available merely because no active row exists.
07.7.2 Historical and tombstone checks
Before provisioning, the agent must check all relevant historical restrictions.

The coordinate_tombstones table represents permanent coordinate consumption evidence. It must not be ignored merely because a corresponding virtual-engine or identity record is absent.

A coordinate prohibited from reissue by the frozen QDH rules must not be provisioned.

The absence of a tombstone is not by itself sufficient authorization to allocate a coordinate. The authoritative allocation procedure must still approve it.
07.7.3 Concurrency
Provisioning must be safe against simultaneous requests for the same coordinate.

The implementation must use appropriate database transaction isolation, unique constraints, and allocation-authority fencing.

If another provisioning operation wins the coordinate assignment:
- The losing operation must not overwrite the existing record.
- The losing operation must not silently select another coordinate.
- It must return a conflict outcome.
- The allocation authority must resolve the request.
A unique constraint violation must be treated as a conflict requiring explicit handling, not as an ordinary retry.
07.8 Virtual-engine database initialization
The reference schema defines virtual_engines with these principal fields:
Field	Provisioning responsibility
class_id	Authorized class
engine_id	Authorized engine coordinate
active_profile	Approved profile
generation_epoch	Initial epoch according to QDH rules
lifecycle_state	Permitted initial lifecycle state
local_watermark	Initial value according to QDH rules
physical_node_id	Verified physical platform association
allocator_lease_id	Authorized allocator lease
lineage	Valid initial lineage information
The primary key is the (class_id, engine_id) pair.

The database constraints in the frozen schema must be respected, including the permitted class and engine ranges and the permitted lifecycle states.
07.8.1 Initial lifecycle state
The provisioning agent must use only the initial lifecycle state permitted by the frozen QDH specification and schema.

It must not create a record directly in an operationally active state unless the governing specification explicitly permits that transition.

Where the prescribed initial state is STATE_UNALLOCATED, provisioning must preserve that state until the later activation procedure authorizes a transition.
07.8.2 Generation epoch
The initial generation_epoch must follow the QDH initialization rules.

The provisioning agent must not:
- Choose an arbitrary epoch.
- Reset an existing epoch.
- Reuse a previous epoch without authorization.
- Bypass epoch-fencing rules.
- Treat a newly created database row as proof that an old engine lifecycle has been safely reclaimed.
The epoch must be verified against historical lifecycle evidence where applicable.
07.8.3 Local watermark
The initial local_watermark must follow the QDH specification.

It must be within the schema's permitted range and must not contradict historical allocation or tombstone evidence.

The provisioning workflow must not reset a previously consumed coordinate range simply because it is creating a new provisioning record.
07.8.4 Physical-node binding
The physical_node_id must match the approved Stage 06 commissioning record.

A physical-node mismatch is a provisioning failure.

A physical node must not be silently substituted after provisioning. A replacement requires an authorized lifecycle and infrastructure procedure.
07.8.5 Allocator lease
The allocator lease must be valid and associated with the authorized allocation authority.

The workflow must verify:
- Lease identity.
- Lease ownership.
- Validity and expiry.
- Fencing or generation information.
- Scope of authority.
- Whether the lease is permitted for the intended engine.
A missing, expired, conflicting, or unverifiable lease must prevent provisioning from being approved.
07.9 Transaction and database integrity rules
The provisioning operation must be atomic from the perspective of the authoritative database state.

The implementation must:
1. Start a transaction.
2. Verify the coordinate and existing record under appropriate concurrency protection.
3. Verify applicable historical restrictions.
4. Verify allocation authority and fencing.
5. Insert the virtual-engine record.
6. Persist the associated required audit event according to the QDH audit architecture.
7. Commit only after required checks succeed.
If the transaction fails, it must roll back.

A partial provisioning operation must never be represented as successful.

The implementation must verify the committed record by reading it back from the authoritative database.

The provisioning agent must not bypass database triggers or constraints to force a successful insert.
07.10 Audit integration
The qdh_audit_events stream must capture the provisioning lifecycle event according to the frozen QDH audit specification.

At minimum, the event evidence must identify:
- Process and provisioning record IDs.
- Class and engine coordinate.
- Physical node association.
- Profile before and after, where applicable.
- Lifecycle state before and after, where applicable.
- Generation epoch.
- Allocator authority and lease reference.
- Provisioning actor or service identity.
- Authorization reference.
- Timestamp.
- Result and failure reason.
- Previous audit-event reference or hash.
- Event hash and canonical payload evidence.
The application layer remains responsible for the hash-chain and RFC 8785 canonical JSON requirements described in the schema documentation.

The workflow must not invent an alternative audit chain or bypass the existing event sequence.
07.11 Outcomes and decision rules
Outcome	Meaning	Next action
PROVISIONED	Virtual-engine record created and verified	Stage 08
PROVISIONING_CONFLICT	Coordinate or record conflict detected	Allocation Authority review
COORDINATE_UNAUTHORIZED	Coordinate assignment lacks valid authorization	Reject or hold
COORDINATE_RESTRICTED	Historical evidence prohibits provisioning	Reject
PHYSICAL_NODE_MISMATCH	Physical binding does not match commissioning	Return to Stage 06
ALLOCATOR_AUTHORITY_INVALID	Allocator authority or lease cannot be verified	Hold
EPOCH_INITIALIZATION_INVALID	Initial epoch violates QDH rules	Reject or investigate
PROFILE_INVALID	Profile is unsupported or incompatible	Return to authorization/configuration review
DATABASE_UNAVAILABLE	Authoritative database unavailable	Hold
DATABASE_INTEGRITY_FAILURE	Constraints, triggers, or transaction integrity failed	Stop and investigate
AUDIT_COMMIT_FAILURE	Required audit event could not be persisted	Stop advancement
PROVISIONING_TIMEOUT	Mandatory operation exceeded deadline	Timeout handling
MANUAL_REVIEW	Automated decision is insufficient	Assigned review
PROVISIONING_REJECTED	Provisioning cannot be authorized	Stop
Only PROVISIONED may proceed to Stage 08.
07.12 Failure, remediation, and loopback
Failure	Required response
Invalid commissioning record	Return to Stage 06
Physical-node identity mismatch	Return to Stage 06
Invalid hardware or configuration evidence	Return to Stage 03 or 04 as appropriate
Hardware qualification no longer valid	Return to Stage 05
Coordinate conflict	Return to Allocation Authority
Historical restriction detected	Reject or investigate; do not bypass
Invalid profile	Correct authorization or return to configuration review
Allocator lease unavailable	Hold until authority is restored
Database failure	Roll back and investigate
Audit persistence failure	Stop and reconcile transaction and audit state
Concurrent provisioning conflict	Preserve winner; explicitly resolve losing request
A failed provisioning attempt must retain its evidence and outcome.

The system must distinguish:
- A transaction that was never committed.
- A transaction that committed but whose response was lost.
- A transaction whose audit evidence is incomplete.
- A transaction that committed successfully and was independently verified.
After an uncertain transaction outcome, the agent must query the authoritative database before attempting another insert. It must not blindly repeat the operation.
07.13 Timeout and escalation rules
- Each automated database operation must have a bounded timeout.
- Each allocation-authority request must have a deadline.
- Manual coordinate-conflict review must have an assigned owner and deadline.
- Retries must be bounded and recorded.
- Unique-coordinate conflicts must not be automatically retried with a different coordinate.
- Database unavailability must not result in local or offline provisioning unless the frozen QDH specification explicitly defines such a procedure.
- Expired allocator authority must not be extended by the provisioning agent.
- Any extension must be authorized and recorded.
- Timeout must never be interpreted as provisioning success.
07.14 Provisioning evidence manifest
The system must generate a versioned provisioning record containing:
virtual_engine_provisioning_id
process_run_id
physical_engine_commissioning_id
asset_id
physical_node_id
class_id
engine_id
allocation_authorization_reference
active_profile
generation_epoch
lifecycle_state
local_watermark
allocator_lease_id
allocator_authority_reference
hardware_profile_id
hardware_profile_version
qdh_specification_version
qdh_schema_version
provisioning_protocol_id
provisioning_protocol_version
database_transaction_reference
database_commit_timestamp
database_readback_reference
coordinate_conflict_check
tombstone_check_reference
historical_lifecycle_check_reference
invariant_verification_results
audit_event_sequence
audit_event_hash
provisioning_agent_version
independent_verifier_id
release_authority_id
start_timestamp
completion_timestamp
decision_timestamp
provisioning_result
decision_reason
evidence_integrity_reference
previous_provisioning_record_reference
next_stage_reference
The evidence manifest must be retained independently of transient agent execution logs.
07.15 Completion and acceptance criteria
- [ ] Stage 06 commissioning is approved.
- [ ] Physical-node identity is verified.
- [ ] Class and engine coordinate are authorized.
- [ ] Historical restrictions and tombstones are checked.
- [ ] No incompatible coordinate assignment exists.
- [ ] Allocation authority and fencing are valid.
- [ ] Allocator lease is valid.
- [ ] Profile is authorized and compatible.
- [ ] Initial epoch follows QDH rules.
- [ ] Initial lifecycle state follows QDH rules.
- [ ] Local watermark follows QDH rules.
- [ ] Physical-node binding matches commissioning.
- [ ] Database record is created transactionally.
- [ ] Database constraints and triggers pass.
- [ ] Committed record is read back and verified.
- [ ] Required audit evidence is persisted.
- [ ] Independent verification is complete.
- [ ] Release Authority approval is recorded.
- [ ] Provisioning evidence is committed.
- [ ] Stage 08 forwarding reference is recorded.
Critical acceptance rule: Provisioning a virtual engine does not mean that it is ready to issue SMART IDs. It only establishes the authorized virtual-engine record and its initial QDH state.
07.16 Stage summary
Item	Definition
Stage	07 — Virtual Engine Provisioning
Primary objective	Create and verify the authoritative virtual-engine record
Primary agent	Virtual Engine Provisioning Agent
Database authority	Database Provisioning Agent
Coordinate authority	Allocation Authority
Independent control	Independent Verification Agent
Final authority	Release Authority
Main output	Virtual Engine Provisioning Record
Standard target	Approximately 7 minutes
Success result	PROVISIONED
Next stage	Stage 08 — QDH Technical Verification
Failure principle	No valid authorization, no provisioning; no complete audit evidence, no advancement
Next: Stage 08 — QDH Technical Verification.

This stage will verify that the provisioned engine actually obeys the QDH rules, including coordinate handling, epoch fencing, lifecycle transitions, tombstone integrity, audit-chain behavior, and allocator safety. It must test these properties without issuing production identities or modifying permanent lifecycle evidence merely to simulate a test.

next
Stage 08 — QDH Technical Verification
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 08 of 12
Status: Proposed normative workflow — time limits are provisional engineering targets pending validation.
08.1 Purpose
This stage verifies that a provisioned virtual engine conforms to the applicable QDH specification and correctly enforces its technical, lifecycle, allocation, and audit requirements.

Stage 07 establishes the virtual-engine database record. Stage 08 verifies that the implementation behaves correctly under normal, boundary, concurrent, failure, and recovery conditions.

The primary output is a QDH Technical Verification Report.

This stage must establish that:
- Engine coordinates are handled correctly.
- Allocator authority and epoch fencing are enforced.
- Local coordinate allocation respects the applicable limits.
- Lifecycle transitions follow the prescribed state machine.
- Retired coordinates cannot be improperly reused.
- Tombstone records remain protected.
- Audit events preserve the required sequence and integrity.
- Failure conditions fail closed.
- The engine cannot issue identities outside its authorized scope.
Important: Testing must not contaminate production identity history. Destructive, boundary, concurrency, and lifecycle tests must use an isolated test environment or an explicitly authorized test fixture. Production records must never be altered merely to make a test pass.
08.2 Scope
This stage covers:
1. Provisioning record and schema verification.
2. SMART ID encoding and decoding verification.
3. Class and engine coordinate boundary verification.
4. Profile validation.
5. Local allocation boundary verification.
6. Allocator authority and fencing.
7. Concurrent allocation safety.
8. Lifecycle state-machine verification.
9. Epoch increment and stale-allocator rejection.
10. Tombstone and permanent retirement protection.
11. Identity history and local reuse prevention.
12. Audit sequence and hash-chain verification.
13. Failure and recovery behavior.
14. End-to-end QDH technical conformance.
It does not provide operational acceptance or production activation. Those are separate decisions in Stages 09 and 10.
08.3 Responsible roles
Role	Responsibility
QDH Controller	Coordinates tests and enforces stage transitions
QDH Verification Agent	Executes the technical conformance suite
Test Environment Agent	Establishes isolated test resources
Database Verification Agent	Checks database constraints, triggers, and records
Allocation Verification Agent	Tests allocation authority, fencing, and concurrency
Lifecycle Verification Agent	Tests state transitions and reclamation rules
Audit Verification Agent	Verifies event sequencing and integrity
Security Officer	Reviews security-sensitive test results
Independent Verification Agent	Independently checks evidence and conclusions
Release Authority	Approves or rejects technical verification
Auditor	Reviews the complete evidence trail
Agents performing tests must not independently approve their own results.
08.4 Required inputs
Input	Requirement
process_run_id	Required
virtual_engine_provisioning_id	Required
class_id	Required
engine_id	Required
physical_node_id	Required
generation_epoch	Required
active_profile	Required
allocator_lease_id	Required
QDH specification version	Required
SMART specification version	Required
QDH schema version	Required
QDH error registry version	Required
QDH logging and lifecycle version	Required
Technical verification protocol ID/version	Required
Test environment ID	Required
Test fixture manifest	Required
Expected test results and thresholds	Required
Independent verifier	Required
Test authorization reference	Required
All test expectations must be derived from the applicable frozen specifications and approved protocol.

The test agent must not invent a more permissive interpretation when a requirement is ambiguous.
08.5 Verification architecture
08.6 Detailed procedure and time limits
These are provisional targets for an already provisioned engine and an available isolated test environment.
Step	Action	Responsible	Target
08.01	Receive Stage 07 provisioning result	QDH Controller	5 sec
08.02	Verify provisioning record integrity	Independent Verification Agent	30 sec
08.03	Retrieve applicable frozen specifications	QDH Verification Agent	30 sec
08.04	Verify specification and schema compatibility	QDH Controller	30 sec
08.05	Retrieve approved test protocol	QDH Verification Agent	15 sec
08.06	Verify test authorization and fixture manifest	Security Officer	30 sec
08.07	Establish isolated test environment	Test Environment Agent	2 min
08.08	Verify database schema and constraints	Database Verification Agent	1 min
08.09	Verify trigger and transaction behavior	Database Verification Agent	1 min
08.10	Verify SMART ID serialization and extraction	QDH Verification Agent	1 min
08.11	Verify reserved bits and profile boundaries	QDH Verification Agent	1 min
08.12	Verify class and engine coordinate boundaries	QDH Verification Agent	1 min
08.13	Verify local coordinate boundaries	QDH Verification Agent	1 min
08.14	Verify allocation authority and lease validation	Allocation Verification Agent	1 min
08.15	Verify epoch fencing and stale-authority rejection	Allocation Verification Agent	1 min
08.16	Verify concurrent allocation safety	Allocation Verification Agent	2 min
08.17	Verify lifecycle state transitions	Lifecycle Verification Agent	2 min
08.18	Verify reclamation and generation epoch behavior	Lifecycle Verification Agent	2 min
08.19	Verify tombstone and retired-coordinate protection	Lifecycle Verification Agent	1 min
08.20	Verify identity history and local reuse prevention	Lifecycle Verification Agent	1 min
08.21	Verify audit sequence and hash-chain integrity	Audit Verification Agent	2 min
08.22	Execute failure and recovery tests	QDH Verification Agent	3 min
08.23	Correlate test evidence and discrepancies	QDH Controller	1 min
08.24	Perform independent verification	Independent Verification Agent	2 min
08.25	Generate technical verification report	QDH Verification Agent	30 sec
08.26	Submit technical verification decision	QDH Controller	15 sec
08.27	Approve or reject verification	Release Authority	2 min
08.28	Commit report and evidence	QDH Controller	30 sec
08.29	Forward approved record to Stage 09	QDH Controller	10 sec
Proposed standard target: approximately 30 minutes. Extended concurrency, recovery, and reliability tests may require a separately approved test window.
08.7 Database and schema verification
The Database Verification Agent must verify the actual deployed schema against the approved schema version.

Mandatory checks include:
- Correct primary and unique constraints.
- Valid class and engine coordinate ranges.
- Valid lifecycle-state values.
- Valid profile and epoch fields.
- Correct physical-node association.
- Correct allocator lease association.
- Local watermark range enforcement.
- Foreign-key behavior where defined.
- Append-only protection for required records.
- Correct transaction and trigger behavior.
The agent must verify that the deployed database is not missing mandatory constraints or triggers.
08.7.1 Virtual-engine invariant tests
The test suite must verify the invariant behavior of:
- trg_enforce_virtual_engine_invariants
- trg_enforce_epoch_fenced_insert
- trg_enforce_epoch_fenced_update
- trg_forbid_mutation
The exact deployed trigger names may differ only where an approved schema revision explicitly defines the change.

Tests must verify that unauthorized lifecycle transitions, invalid epoch changes, and prohibited mutations are rejected.
08.7.2 Database and application responsibilities
The test report must distinguish:
1. Invariants enforced by database constraints and triggers.
2. Invariants enforced by the QDH application.
3. Invariants requiring external authorization or distributed coordination.
4. Invariants requiring independent audit verification.
The existence of an application check does not prove that the database independently enforces that rule.

Likewise, the presence of a database trigger does not prove that all distributed allocator behavior is safe.
08.8 SMART ID encoding and boundary verification
The QDH Verification Agent must verify that the implementation conforms to the frozen SMART 64-Bit ID v1.42 specification.

Tests must cover:
- Valid identifier length.
- Supported profile recognition.
- Reserved-bit handling.
- Class extraction and validation.
- Engine coordinate extraction.
- Local coordinate extraction.
- Canonical serialization.
- Invalid input rejection.
- Round-trip serialization and extraction.
- Boundary values permitted by the specification.
The agent must use test vectors derived from the frozen specification.

It must not redefine the bit layout, field boundaries, or profile interpretation.
Required negative cases
The suite must verify rejection of:
- Incorrect identifier lengths.
- Unsupported profiles.
- Invalid reserved bits.
- Class zero where prohibited.
- Reserved classes.
- Missing class records.
- Class mismatches.
- Out-of-range coordinates.
- Malformed input.
- Noncanonical serialization.
Expected error codes must be compared against the frozen ERROR-CODES.md registry.

An error-code mismatch is a technical verification failure even if the operation was rejected.
08.9 Allocation and coordinate verification
The allocation test suite must verify:
1. Allocation is performed only under valid authority.
2. Allocator lease validity is checked.
3. Fencing information is enforced.
4. Local coordinates remain within the permitted range.
5. Allocation cannot exceed the authorized boundary.
6. Conflicting allocations cannot both succeed.
7. Existing identity history is respected.
8. Permanently consumed coordinates cannot be improperly reused.
9. The local watermark follows the frozen specification.
10. Engine exhaustion is handled according to the prescribed exhaustion behavior.
08.9.1 Boundary tests
Tests must include:
- First permitted coordinate.
- A normal permitted coordinate.
- Last permitted coordinate.
- First prohibited coordinate.
- Invalid negative or out-of-range values where the interface accepts numeric input.
- Repeated allocation requests.
- Concurrent requests for the same coordinate.
- Allocation after a recorded retirement.
- Allocation following an authorized lifecycle transition.
All test fixtures must be isolated from production identity history.
08.9.2 Concurrency tests
The allocation test suite must verify that concurrent requests cannot create duplicate active identities or violate coordinate-consumption rules.

The tests must examine:
- Simultaneous requests for one coordinate.
- Requests from different allocator instances.
- Stale allocator authority.
- Lease expiry during an operation.
- Authority loss during an operation.
- Conflicting epoch information.
- Database transaction conflict.
- Retry after an uncertain commit result.
The test report must distinguish a legitimate conflict rejection from a system failure.
08.10 Allocator authority and epoch fencing
The Allocation Verification Agent must verify that the system rejects operations from an allocator whose authority is no longer valid.

Test cases must include:
Test case	Expected behavior
Valid current authority	Permitted operation
Missing authority	Rejected
Expired lease	Rejected
Stale fencing value	Rejected
Old generation epoch	Rejected
Conflicting authority	Rejected or safely serialized
Authority lost during operation	Fail closed
Authority restored	Requires valid current authorization
08.10.1 Epoch transition verification
The test suite must verify that generation epoch changes only through the authorized lifecycle procedure.

It must verify that:
- A normal operation does not arbitrarily increment the epoch.
- An unauthorized actor cannot reset or modify the epoch.
- A stale allocator cannot continue using an earlier epoch.
- Reclamation commit follows the required state transition.
- The prescribed epoch increment occurs at the specified lifecycle boundary.
- The new generation cannot reactivate an old identity history improperly.
The tests must not assume that any epoch increment automatically authorizes coordinate reuse.
08.11 Lifecycle state-machine verification
The Lifecycle Verification Agent must verify the permitted transitions defined by the frozen QDH specification.

The reference schema recognizes these lifecycle states:
State	Verification objective
STATE_UNALLOCATED	Verify permitted initial or unallocated behavior
STATE_ACTIVE	Verify authorized operational behavior
STATE_QUARANTINED	Verify allocation and operational restrictions
STATE_DE_VERIFYING	Verify required de-verification controls
STATE_HE_SANITIZING	Verify required sanitization controls
STATE_RECLAIM_COMMIT	Verify authorized reclamation commit
STATE_EXHAUSTED	Verify exhaustion behavior
STATE_RETIRED_PERMANENT	Verify permanent retirement restrictions
The test suite must check both permitted and prohibited transitions.
Required lifecycle tests
- Valid state transition.
- Invalid state transition.
- Unauthorized state modification.
- Missing required evidence.
- Incorrect epoch change.
- Stale allocator operation.
- Reclamation without required de-verification.
- Reclamation without required sanitization.
- Reclamation commit without required authorization.
- Attempt to reactivate permanently retired engine state.
The expected result must follow the actual transition graph and requirements in the frozen QDH specification.

The test suite must not invent a new transition simply because the database accepts a value.
08.12 Tombstone and retired-coordinate verification
The system must preserve permanent coordinate-consumption evidence.

The Lifecycle Verification Agent must verify:
- Tombstone records cannot be silently deleted.
- Tombstone records cannot be modified through ordinary application operations.
- A retired coordinate cannot be reissued contrary to the QDH specification.
- Missing historical records do not authorize unsafe reuse.
- Tombstone checks are performed during relevant allocation and reclamation operations.
- Tombstone evidence remains available independently of the active engine record.
Because the reference schema intentionally does not impose a foreign key from coordinate_tombstones to lifecycle or identity records, the application and verification suite must explicitly test the consistency rules that depend on those relationships.

A missing foreign key must not be misrepresented as proof that tombstone integrity is guaranteed.
08.13 Identity history and local reuse verification
The test suite must verify the relationship between:
- identity_records
- coordinate_tombstones
- virtual_engines
- qdh_audit_events
Required tests include:
1. Active identity uniqueness.
2. History-chain consistency.
3. Predecessor reference integrity.
4. Retired identity immutability.
5. Prohibition of retired identity reactivation.
6. Local coordinate reuse restrictions.
7. Correct behavior when historical records are missing.
8. Correct handling of conflicting history.
9. Preservation of retired identity records.
10. Correct relationship between identity allocation and engine epoch.
The test suite must verify the partial uniqueness rule allowing no more than one active identity for a history chain.

A historical identity must not become active again merely because a new virtual-engine generation is provisioned.
08.14 Audit-chain verification
The Audit Verification Agent must verify the QDH audit stream.

The test suite must check:
- Monotonic event sequencing within the applicable stream.
- Correct event ownership.
- Correct before/after state information.
- Correct epoch information.
- Correct profile information.
- Required event payload fields.
- RFC 8785 canonical JSON handling.
- Previous-event hash linkage.
- Event hash verification.
- Genesis sentinel handling.
- Detection of missing events.
- Detection of reordered events.
- Detection of altered event payloads.
- Detection of broken hash links.
08.14.1 Audit failure behavior
If a required audit event cannot be committed, the operation must follow the frozen QDH fail-hard policy.

The test suite must verify that the implementation does not silently continue with an unrecorded lifecycle or allocation decision.

A test must distinguish an audit event that was never committed from an event whose commit succeeded but whose response was lost.

The latter requires authoritative readback and reconciliation rather than blind event duplication.
08.15 Failure and recovery verification
The test suite must exercise controlled failure conditions in the isolated test environment.
Failure condition	Required expected behavior
Database unavailable	No unsafe allocation or lifecycle advancement
Audit service unavailable	Required operation fails closed
Allocator authority lost	Stale authority rejected
Lease expired	Operation rejected
Concurrent allocation conflict	One valid outcome; no duplicate allocation
Invalid lifecycle transition	Rejected
Tombstone integrity failure	Stop and investigate
Missing identity history	Inconclusive or failure according to the frozen rules
Engine coordinate exhausted	Prescribed exhaustion result
Verification dependency unavailable	Inconclusive or unavailable, never pass
Serialization mismatch	Reject noncanonical representation
Unexpected trigger failure	Stop and investigate
Recovery testing must verify that the system returns to a valid, auditable state without bypassing lifecycle controls.

The test suite must not remove tombstones, reset epochs, or erase historical records to make recovery appear successful.
08.16 Error-code conformance
All applicable failures must be checked against the frozen error registry.

The test report must record:
- Test case ID.
- Expected error code.
- Actual error code.
- Error description.
- Error source.
- Whether the result was correctly classified.
- Whether the operation failed safely.
- Evidence reference.
The test suite must verify that error codes are stable and correctly mapped to the specified failure conditions.

A generic failure response is not sufficient when the specification requires a specific registered error code.

The test protocol must use the actual frozen registry count and contents rather than relying on an inconsistent prose count in the document.
08.17 Test retries and remediation
A test failure must be classified before retry.
Classification	Handling
Test environment failure	Repair environment, then rerun affected tests
Transient communication failure	Bounded retry
Implementation defect	Record defect and require remediation
Specification ambiguity	Stop affected test and request specification resolution
Missing evidence	Incomplete result
Security violation	Immediate stop and security review
Database integrity failure	Stop and investigate
Audit integrity failure	Stop and investigate
Repeated deterministic failure	Stop retries and classify as failure
Every attempt must be retained.

The system must not modify thresholds or expected results after a failure to convert the result into a pass.

A changed test protocol requires a new approved protocol version and a recorded reason.
08.18 Outcomes and decision rules
Outcome	Meaning	Next action
TECHNICALLY_VERIFIED	All mandatory technical tests passed	Stage 09
VERIFIED_WITH_APPROVED_VARIATIONS	Only explicitly permitted deviations remain	Stage 09
TECHNICAL_TEST_FAILED	One or more mandatory tests failed	Remediation
TECHNICAL_TEST_INCONCLUSIVE	Evidence or test results cannot establish correctness	Investigate
TEST_TIMEOUT	Mandatory test exceeded its limit	Timeout handling
TEST_UNAVAILABLE	Required test dependency unavailable	Hold
DATABASE_INTEGRITY_FAILURE	Database invariant or transaction integrity failed	Stop
ALLOCATOR_SAFETY_FAILURE	Allocation authority or fencing failed	Stop
LIFECYCLE_INVARIANT_FAILURE	Lifecycle transition or epoch rules failed	Stop
TOMBSTONE_INTEGRITY_FAILURE	Permanent coordinate-consumption evidence failed	Stop
AUDIT_INTEGRITY_FAILURE	Audit-chain requirements failed	Stop
SECURITY_REVIEW_REQUIRED	Security issue requires review	Security review
MANUAL_REVIEW	Automated verification insufficient	Assigned review
TECHNICAL_VERIFICATION_REJECTED	Technical requirements cannot be accepted	Reject
Only TECHNICALLY_VERIFIED or explicitly approved VERIFIED_WITH_APPROVED_VARIATIONS may proceed to Stage 09.

A mandatory lifecycle, allocator safety, identity uniqueness, or audit integrity failure cannot be converted into an approved variation unless the governing specification explicitly permits it.
08.19 Timeouts and escalation
The controller must enforce:
- Per-test execution deadlines.
- A maximum test-stage duration.
- Named owners for manual investigations.
- Bounded retry counts.
- Recorded extension requests.
- Independent approval for test protocol changes.
- Immediate escalation for security or integrity failures.
- No automatic pass for unavailable test dependencies.
If the overall test window expires, the result must remain incomplete or timed out.
08.20 Audit and evidence requirements
The Technical Verification Report must include:
qdh_technical_verification_id
process_run_id
virtual_engine_provisioning_id
class_id
engine_id
physical_node_id
generation_epoch
active_profile
qdh_specification_version
smart_specification_version
qdh_schema_version
error_registry_version
logging_and_lifecycle_version
verification_protocol_id
verification_protocol_version
test_environment_id
test_fixture_manifest_id
verification_agent_versions
test_case_id
test_category
test_attempt
test_start_timestamp
test_completion_timestamp
expected_result
actual_result
expected_error_code
actual_error_code
test_status
test_threshold
failure_classification
remediation_reference
database_invariant_results
allocation_safety_results
epoch_fencing_results
lifecycle_transition_results
tombstone_integrity_results
identity_history_results
audit_chain_results
recovery_test_results
evidence_reference
evidence_integrity_reference
independent_verifier_id
release_authority_id
decision_timestamp
verification_result
decision_reason
previous_verification_reference
next_stage_reference
The report must preserve individual test results, including failed and retried attempts.

A summary status must never replace the underlying evidence.
08.21 Completion and acceptance criteria
- [ ] Stage 07 provisioning is approved.
- [ ] Applicable specification versions are verified.
- [ ] Test protocol is approved and versioned.
- [ ] Test environment is isolated and authorized.
- [ ] Database schema and invariants are verified.
- [ ] SMART encoding and extraction tests pass.
- [ ] Profile and coordinate boundary tests pass.
- [ ] Allocation authority and fencing tests pass.
- [ ] Concurrent allocation tests pass.
- [ ] Lifecycle transition tests pass.
- [ ] Epoch transition and stale-authority tests pass.
- [ ] Tombstone and retirement protection tests pass.
- [ ] Identity history and local reuse tests pass.
- [ ] Audit sequence and hash-chain tests pass.
- [ ] Failure and recovery tests pass.
- [ ] All mandatory error-code mappings are verified.
- [ ] No unresolved mandatory technical failure remains.
- [ ] Independent verification is complete.
- [ ] Release Authority decision is recorded.
- [ ] Technical Verification Report is committed.
- [ ] Stage 09 forwarding reference is recorded.
08.22 Stage summary
Item	Definition
Stage	08 — QDH Technical Verification
Primary objective	Verify technical conformance to QDH and SMART specifications
Primary agent	QDH Verification Agent
Database verification	Database Verification Agent
Allocation verification	Allocation Verification Agent
Lifecycle verification	Lifecycle Verification Agent
Audit verification	Audit Verification Agent
Independent control	Independent Verification Agent
Final authority	Release Authority
Main output	QDH Technical Verification Report
Standard target	Approximately 30 minutes
Success result	TECHNICALLY_VERIFIED
Next stage	Stage 09 — Operational Acceptance
Failure principle	No production acceptance based on incomplete or failed technical evidence
Next: Stage 09 — Operational Acceptance and Production Readiness Review.

Stage 09 will assess whether the qualified, commissioned, provisioned, and technically verified engine is ready to enter controlled production operation. It will introduce the final operational approvals, support ownership, monitoring requirements, incident handling, and production-readiness checklist before activation in Stage 10.

next\
Stage 09 — Operational Acceptance and Production Readiness Review
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 09 of 12
Status: Proposed normative workflow — time limits are provisional engineering targets pending operational validation.
09.1 Purpose
This stage determines whether a commissioned, provisioned, and technically verified QDH engine is ready to enter controlled production operation.

Stage 08 establishes technical conformance. Stage 09 establishes operational readiness, support responsibility, monitoring coverage, incident response capability, and formal production acceptance.

The primary output is an Operational Acceptance Record.

Approval at this stage authorizes the engine to proceed to Stage 10 for controlled activation. It does not itself activate the engine or authorize SMART ID allocation.
09.2 Scope
This stage covers:
1. Verification of previous-stage approvals.
2. Operational ownership and responsibility.
3. Production environment readiness.
4. Monitoring and alerting readiness.
5. Backup and recovery arrangements where applicable.
6. Incident response and escalation readiness.
7. Allocator authority and operational control readiness.
8. Audit and evidence retention.
9. Capacity and exhaustion monitoring.
10. Security and access-control review.
11. Operational risk assessment.
12. Independent acceptance review.
13. Formal production-readiness decision.
09.3 Responsible roles
Role	Responsibility
QDH Controller	Orchestrates the acceptance workflow
Operations Manager	Accepts operational responsibility
Infrastructure Engineer	Confirms infrastructure support readiness
QDH Operations Agent	Verifies operational configuration
Monitoring Agent	Verifies monitoring and alert coverage
Security Officer	Reviews operational security
Incident Response Owner	Confirms incident handling and escalation
Database Administrator	Confirms database operations and recovery readiness
Independent Verification Agent	Independently checks acceptance evidence
Release Authority	Grants or rejects production-readiness approval
Auditor	Reviews acceptance and authorization records
The person or agent performing operational checks must not be the sole approver of operational acceptance.
09.4 Required inputs
Input	Requirement
process_run_id	Required
physical_engine_commissioning_id	Required
virtual_engine_provisioning_id	Required
qdh_technical_verification_id	Required
class_id	Required
engine_id	Required
physical_node_id	Required
generation_epoch	Required
active_profile	Required
Hardware qualification record	Required
Configuration verification record	Required
Operational acceptance protocol ID/version	Required
Production environment reference	Required
Operations owner	Required
Infrastructure owner	Required
Incident response owner	Required
Monitoring policy version	Required
Security policy version	Required
Audit retention policy version	Required
Production activation authorization reference	Required when already issued
Missing mandatory evidence must prevent acceptance.
09.5 Process architecture
09.6 Detailed procedure and time limits
These are proposed targets for a standard deployment with the required operational services already available.
Step	Action	Responsible	Target
09.01	Receive Stage 08 verification report	QDH Controller	5 sec
09.02	Verify technical verification result	Independent Verification Agent	30 sec
09.03	Verify previous-stage records and evidence references	QDH Controller	30 sec
09.04	Retrieve operational acceptance protocol	QDH Operations Agent	15 sec
09.05	Verify protocol and policy versions	QDH Controller	15 sec
09.06	Assign operations owner	Operations Manager	30 sec
09.07	Confirm infrastructure support owner	Infrastructure Engineer	30 sec
09.08	Confirm incident response owner and escalation route	Incident Response Owner	30 sec
09.09	Verify production environment association	QDH Operations Agent	1 min
09.10	Verify monitoring and telemetry coverage	Monitoring Agent	1 min
09.11	Verify alert routing and notification ownership	Monitoring Agent	1 min
09.12	Verify capacity and exhaustion monitoring	QDH Operations Agent	1 min
09.13	Verify database operational readiness	Database Administrator	1 min
09.14	Verify audit continuity and retention controls	Audit Verification Agent	1 min
09.15	Verify backup and recovery arrangements, where applicable	Database Administrator	2 min
09.16	Verify security and access-control readiness	Security Officer	1 min
09.17	Verify incident handling procedures	Incident Response Owner	2 min
09.18	Verify maintenance and change-control arrangements	Operations Manager	1 min
09.19	Verify support coverage and response deadlines	Operations Manager	1 min
09.20	Assess operational risks and unresolved deviations	QDH Controller	1 min
09.21	Perform independent acceptance review	Independent Verification Agent	2 min
09.22	Generate Operational Acceptance Record	QDH Operations Agent	30 sec
09.23	Submit acceptance decision	QDH Controller	15 sec
09.24	Approve or reject production readiness	Release Authority	2 min
09.25	Commit acceptance record	QDH Controller	15 sec
09.26	Forward approved record to Stage 10	QDH Controller	10 sec
Proposed standard target: approximately 20 minutes, excluding external approvals and remediation.
09.7 Operational ownership
Every production engine must have explicit operational ownership.

The acceptance record must identify:
- Responsible operations team.
- Named operational owner or accountable role.
- Infrastructure support owner.
- Database support owner.
- Security contact or responsible role.
- Incident response owner.
- Escalation authority.
- Maintenance responsibility.
- Support coverage period.
- Applicable response deadlines.
An automated workflow must not assign an individual as responsible without verifying that the assignment is authorized and acknowledged.
09.7.1 Responsibility separation
Operational ownership must be distinct from technical verification approval.

The Operations Manager accepts responsibility for operational support. The Release Authority makes the formal acceptance decision.

The same person may hold multiple operational responsibilities only where organizational policy permits it. Critical independent approval must remain independent.
09.8 Production environment readiness
The QDH Operations Agent must verify that the target production environment matches the approved deployment configuration.

Required checks:
Area	Acceptance requirement
Physical platform	Matches commissioned asset and physical node
Virtual engine	Matches the provisioned record
Class and engine mapping	Matches authorized allocation
Profile	Matches approved active profile
Generation epoch	Matches the authoritative record
Allocator authority	Valid and operationally controlled
Database	Authoritative database reachable
Network	Required authorized connectivity available
Management	Authorized management access available
Time synchronization	Meets approved system policy
Monitoring	Required telemetry available
Audit	Required audit event persistence available
Any mismatch between production configuration and the authoritative provisioning record must result in PRODUCTION_CONFIGURATION_MISMATCH.

The acceptance workflow must not silently correct a mismatch by changing authoritative engine fields.
09.9 Monitoring and alerting readiness
Monitoring must be active before production activation.

The Monitoring Agent must verify the availability and correct routing of relevant signals.
09.9.1 Required monitoring categories
Category	Monitoring objective
Engine lifecycle	Detect unexpected lifecycle-state changes
Allocator authority	Detect lease expiry or authority loss
Generation epoch	Detect unexpected or inconsistent epoch changes
Local watermark	Monitor allocation progress and boundaries
Engine exhaustion	Detect and report exhaustion conditions
Database health	Detect connection, transaction, and constraint failures
Audit health	Detect missing or failed audit events
Tombstone integrity	Detect unexpected inconsistency
Hardware health	Monitor platform faults
Security	Detect unauthorized administrative access
Management	Detect unavailable management interfaces
Service availability	Detect operational unavailability
09.9.2 Alert requirements
Every mandatory alert must have:
- A defined triggering condition.
- A severity classification.
- A responsible owner.
- A notification destination.
- An escalation deadline.
- A response procedure.
- A retained alert record.
An alert that is generated but not delivered to an accountable owner is not considered operationally effective.
09.9.3 Monitoring failure
If a mandatory monitoring or alerting function is unavailable, acceptance must be withheld.

Temporary monitoring exceptions require explicit authorization only where the applicable security and operational policy permits them.
09.10 Capacity and exhaustion monitoring
The operations team must be able to detect approaching capacity limits and engine exhaustion.

Monitoring must cover:
- Local coordinate consumption.
- Local watermark progression.
- Available engine capacity.
- Engine exhaustion state.
- Authorized rollover or replacement process.
- Allocation failure events.
- Relevant allocation error codes.
The system must not wait for a failed allocation to discover that an engine is exhausted.

Where the QDH specification defines exhaustion as a completed rollover condition, the monitoring system must not classify that condition as an ordinary hardware or allocator failure.

An exhausted engine must follow the prescribed QDH lifecycle and rollover process.
09.11 Database, audit, and recovery readiness
The Database Administrator must confirm:
1. The authoritative database is identified.
2. Database access is controlled.
3. Transaction and constraint failures are monitored.
4. Required schema and trigger versions are deployed.
5. Audit event persistence is operational.
6. Audit-chain verification is available.
7. Backup and recovery procedures are documented where applicable.
8. Recovery ownership is assigned.
9. Recovery procedures do not bypass QDH lifecycle invariants.
10. Restoration does not silently erase committed identity history or tombstones.
09.11.1 Recovery restrictions
A database restoration or failover must preserve the authoritative identity and lifecycle history.

Restoration must not:
- Reset generation epochs.
- Recreate retired identities as active.
- Delete permanent tombstones.
- Roll back committed audit history without an authorized integrity-recovery procedure.
- Reactivate stale allocator authority.
- Permit duplicate active identities.
If recovery cannot establish the authoritative state, the engine must remain unavailable for allocation until reconciliation is complete.
09.12 Security and access-control acceptance
The Security Officer must verify:
- Authorized service identities.
- Restricted database privileges.
- Controlled allocator credentials.
- Management interface access controls.
- Appropriate network segmentation.
- Credential lifecycle and rotation policy.
- Security event logging.
- Privileged action attribution.
- Approved maintenance access.
- Incident escalation procedures.
Production credentials must not be embedded in test reports or ordinary operational logs.

Security-sensitive evidence must be referenced through authorized, access-controlled evidence storage.

A mandatory security violation blocks operational acceptance.
09.13 Incident response readiness
The Incident Response Owner must confirm that operational incidents have defined ownership and handling procedures.

Required incident categories include:
Incident category	Required handling
Allocator authority loss	Stop unsafe allocation and escalate
Epoch inconsistency	Restrict affected operations and investigate
Database integrity failure	Stop affected operations and investigate
Audit-chain failure	Apply QDH fail-hard policy
Tombstone inconsistency	Stop affected lifecycle operations
Engine exhaustion	Follow prescribed rollover procedure
Physical hardware fault	Infrastructure incident
Unauthorized access	Security incident
Unexpected lifecycle transition	Restrict operations and investigate
Monitoring failure	Restore monitoring or apply approved hold
Each incident must have:
- An incident identifier.
- Detection timestamp.
- Severity.
- Responsible owner.
- Acknowledgement deadline.
- Investigation record.
- Resolution or escalation.
- Closure decision.
- Evidence references.
Operational incident records supplement the QDH audit stream. They must not replace authoritative QDH lifecycle events.
09.14 Operational risk assessment
The QDH Controller must evaluate all unresolved operational risks.

Each risk record must contain:
risk_id
process_run_id
physical_node_id
class_id
engine_id
risk_category
risk_description
likelihood
impact
severity
affected_control
mitigation
responsible_owner
deadline
approval_reference
resolution_status
evidence_reference
A risk must not be marked resolved solely because an owner has been assigned.

Unresolved risks that affect identity integrity, allocator safety, security, audit integrity, or mandatory monitoring must block acceptance.

A permitted operational variation must have an explicit policy basis, an owner, an expiry or review date where applicable, and an authorized approval.
09.15 Outcomes and decision rules
Outcome	Meaning	Next action
OPERATIONALLY_ACCEPTED	All mandatory operational requirements satisfied	Stage 10
ACCEPTED_WITH_APPROVED_VARIATIONS	Only permitted variations remain	Stage 10
OWNERSHIP_UNASSIGNED	Operational responsibility missing	Hold
PRODUCTION_CONFIGURATION_MISMATCH	Production environment differs from approved records	Remediation
MONITORING_NOT_READY	Required monitoring unavailable	Remediation
ALERT_ROUTING_FAILED	Required alerts do not reach accountable owners	Remediation
INCIDENT_RESPONSE_NOT_READY	Incident handling arrangements incomplete	Hold
DATABASE_READINESS_FAILED	Database operational requirements not met	Remediation
AUDIT_READINESS_FAILED	Audit persistence or verification unavailable	Stop
SECURITY_ACCEPTANCE_FAILED	Mandatory security control failed	Security review
CAPACITY_MONITORING_FAILED	Exhaustion monitoring insufficient	Remediation
OPERATIONAL_RISK_UNRESOLVED	Mandatory operational risk remains	Hold
ACCEPTANCE_TIMEOUT	Acceptance deadline exceeded	Timeout handling
MANUAL_REVIEW	Automated acceptance insufficient	Assigned review
OPERATIONAL_ACCEPTANCE_REJECTED	Production readiness not established	Reject
Only OPERATIONALLY_ACCEPTED or explicitly authorized ACCEPTED_WITH_APPROVED_VARIATIONS may proceed to Stage 10.
09.16 Failure, remediation, and loopback
Failure	Required response
Technical verification invalid	Return to Stage 08
Commissioning or physical identity mismatch	Return to Stage 06
Provisioning record mismatch	Return to Stage 07
Infrastructure readiness failure	Infrastructure remediation
Monitoring failure	Restore and retest monitoring
Missing operational ownership	Assign accountable owner
Database readiness failure	Database remediation and verification
Audit readiness failure	Stop and investigate
Security failure	Security incident or review
Capacity monitoring failure	Correct monitoring and retest
Incident response incomplete	Complete and independently verify procedures
Unresolved mandatory risk	Hold acceptance
All remediation must preserve original evidence and approval history.

A new acceptance attempt must reference the previous attempt.
09.17 Timeouts and escalation
The controller must enforce:
- A deadline for each operational readiness check.
- A named owner for each manual task.
- A deadline for ownership acknowledgement.
- A defined alert-delivery verification window.
- A deadline for independent review.
- A deadline for Release Authority decision.
- An escalation path for overdue approvals.
Extensions must be approved and recorded.

An unavailable operational dependency must produce a hold, timeout, or failure outcome—not an implicit pass.
09.18 Audit and evidence requirements
The Operational Acceptance Record must include:
operational_acceptance_id
process_run_id
physical_engine_commissioning_id
virtual_engine_provisioning_id
qdh_technical_verification_id
class_id
engine_id
physical_node_id
generation_epoch
active_profile
production_environment_reference
operations_owner
infrastructure_owner
database_owner
incident_response_owner
security_owner
monitoring_policy_version
security_policy_version
audit_retention_policy_version
acceptance_protocol_id
acceptance_protocol_version
monitoring_verification_results
alert_delivery_verification_results
capacity_monitoring_results
database_readiness_results
audit_readiness_results
security_verification_results
incident_response_verification_results
backup_recovery_verification_results
operational_risk_register_reference
deviation_records
independent_verifier_id
release_authority_id
start_timestamp
completion_timestamp
decision_timestamp
acceptance_result
decision_reason
evidence_manifest_reference
evidence_integrity_reference
previous_acceptance_record_reference
next_stage_reference
The record must preserve:
- Automated verification results.
- Manual acknowledgement.
- Approvals and rejections.
- Remediation history.
- Timeout and escalation history.
- Independent verification.
- Final decision.
The workflow must integrate with the QDH audit architecture wherever a lifecycle or authoritative QDH event is involved.
09.19 Completion and acceptance criteria
- [ ] Stage 08 technical verification is approved.
- [ ] Commissioning and provisioning records are valid.
- [ ] Production environment matches the approved configuration.
- [ ] Operations owner is assigned and acknowledges responsibility.
- [ ] Infrastructure and database owners are assigned.
- [ ] Incident response owner is assigned.
- [ ] Monitoring and telemetry are operational.
- [ ] Mandatory alerts are delivered and verified.
- [ ] Capacity and exhaustion monitoring is operational.
- [ ] Allocator authority and epoch monitoring are operational.
- [ ] Database operational readiness is verified.
- [ ] Audit persistence and retention arrangements are verified.
- [ ] Backup and recovery arrangements are reviewed where applicable.
- [ ] Security and access controls are approved.
- [ ] Incident response procedures are ready.
- [ ] Mandatory operational risks are resolved.
- [ ] Permitted variations have explicit approval.
- [ ] Independent verification is complete.
- [ ] Release Authority decision is recorded.
- [ ] Operational Acceptance Record is committed.
- [ ] Stage 10 forwarding reference is recorded.
Critical acceptance rule: Operational acceptance is not production activation. The engine must remain in the lifecycle state prescribed by QDH until Stage 10 authorizes and performs activation.
09.20 Stage summary
Item	Definition
Stage	09 — Operational Acceptance
Primary objective	Establish production operational readiness
Primary agent	QDH Operations Agent
Operational owner	Operations Manager
Monitoring verification	Monitoring Agent
Security verification	Security Officer
Independent control	Independent Verification Agent
Final authority	Release Authority
Main output	Operational Acceptance Record
Standard target	Approximately 20 minutes
Success result	OPERATIONALLY_ACCEPTED
Next stage	Stage 10 — Activation and Operation
Failure principle	No activation without verified operational ownership, monitoring, security, and acceptance
Next: Stage 10 — Activation and Controlled Production Operation.

Stage 10 will define the actual activation authorization, permitted lifecycle transition, allocator enablement, initial operational checks, production monitoring, activation failure handling, and the evidence required to prove that the engine entered service correctly.

next
Stage 10 — Activation and Controlled Production Operation
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 10 of 12
Status: Proposed normative workflow — time limits are provisional engineering targets pending validation.
10.1 Purpose
This stage authorizes and performs the controlled activation of an operationally accepted QDH virtual engine.

It transitions the engine from its approved pre-production lifecycle state into the operational state permitted by the frozen QDH specification. It also enables the authorized allocator under the required authority, lease, and epoch-fencing controls.

The primary output is an Engine Activation and Operational Record.

This stage establishes that:
- The activation request is authorized.
- The virtual-engine record is still valid.
- The physical platform remains correctly bound.
- The generation epoch and allocator authority are current.
- The lifecycle transition is permitted.
- Audit evidence is committed.
- The engine is operationally monitored.
- Production allocation is enabled only after all required checks pass.
Critical distinction: Operational acceptance in Stage 09 does not automatically activate an engine. Activation is a separate, explicitly authorized operation.
10.2 Scope
This stage covers:
1. Verification of operational acceptance.
2. Activation authorization.
3. Pre-activation state verification.
4. Physical-node and virtual-engine binding verification.
5. Allocator authority and lease verification.
6. Generation epoch and fencing verification.
7. Lifecycle transition authorization.
8. Controlled activation.
9. Post-activation verification.
10. Allocator enablement.
11. Production monitoring confirmation.
12. Activation evidence and final operational handover.
This stage does not define a new allocation algorithm or change any frozen SMART or QDH field definitions.
10.3 Responsible roles
Role	Responsibility
QDH Controller	Orchestrates activation and enforces transition authorization
Activation Agent	Performs automated activation checks and operations
Allocation Authority	Confirms valid allocator ownership and authority
Database Operations Agent	Executes authorized lifecycle database operations
Operations Manager	Authorizes operational readiness and accepts service responsibility
Security Officer	Verifies activation credentials and access controls
Monitoring Agent	Verifies live monitoring and alerting
Independent Verification Agent	Independently verifies activation evidence
Release Authority	Approves production activation
Auditor	Reviews the activation record and audit trail
The activation agent must not approve its own activation request.

The allocation authority must remain separate from the activation agent's ability to assign or change engine coordinates.
10.4 Required inputs
Input	Requirement
process_run_id	Required
operational_acceptance_id	Required
virtual_engine_provisioning_id	Required
qdh_technical_verification_id	Required
physical_engine_commissioning_id	Required
class_id	Required
engine_id	Required
physical_node_id	Required
generation_epoch	Required
active_profile	Required
allocator_lease_id	Required
Activation authorization reference	Required
Activation protocol ID/version	Required
Production environment reference	Required
Operations owner	Required
Allocation authority reference	Required
Monitoring policy version	Required
QDH specification version	Required
Independent verifier	Required
The activation request must identify the exact engine coordinate and generation epoch being activated.

A missing or inconsistent input must prevent activation.
10.5 Activation architecture
10.6 Detailed procedure and time limits
These are provisional targets for a standard activation operation where all required services are available.
Step	Action	Responsible	Target
10.01	Receive Stage 09 acceptance record	QDH Controller	5 sec
10.02	Verify acceptance record integrity	Independent Verification Agent	30 sec
10.03	Verify provisioning and technical verification records	QDH Controller	30 sec
10.04	Retrieve activation protocol	Activation Agent	15 sec
10.05	Verify activation protocol and policy versions	QDH Controller	15 sec
10.06	Receive explicit activation authorization	Release Authority	1 min
10.07	Verify authorization scope and expiry	Security Officer	15 sec
10.08	Read authoritative virtual-engine record	Database Operations Agent	15 sec
10.09	Verify class and engine coordinate	Activation Agent	10 sec
10.10	Verify physical-node association	Activation Agent	15 sec
10.11	Verify active profile	Activation Agent	15 sec
10.12	Verify lifecycle state and generation epoch	Database Operations Agent	15 sec
10.13	Verify allocator authority and lease	Allocation Authority	30 sec
10.14	Verify fencing and stale-authority protection	Allocation Authority	30 sec
10.15	Verify monitoring and alert readiness	Monitoring Agent	30 sec
10.16	Verify audit persistence	Audit Verification Agent	30 sec
10.17	Perform independent pre-activation review	Independent Verification Agent	1 min
10.18	Submit activation decision	QDH Controller	15 sec
10.19	Execute authorized lifecycle transition	Database Operations Agent	30 sec
10.20	Read back and verify committed lifecycle state	Database Operations Agent	15 sec
10.21	Verify transition audit event	Audit Verification Agent	30 sec
10.22	Enable authorized allocator	Allocation Authority	30 sec
10.23	Verify allocator readiness and current epoch	Activation Agent	30 sec
10.24	Perform post-activation health checks	Monitoring Agent	1 min
10.25	Perform independent post-activation verification	Independent Verification Agent	1 min
10.26	Generate activation and operational record	Activation Agent	30 sec
10.27	Confirm activation result	Release Authority	1 min
10.28	Commit activation evidence	QDH Controller	15 sec
10.29	Forward to Stage 11	QDH Controller	10 sec
Proposed standard target: approximately 12 minutes, excluding external approvals and remediation.
10.7 Pre-activation verification
Before changing the authoritative lifecycle state, the Activation Agent must verify all relevant conditions.
10.7.1 Previous-stage authorization
The following records must be present and valid:
- Physical commissioning approval.
- Virtual-engine provisioning approval.
- QDH technical verification approval.
- Operational acceptance approval.
The controller must verify their integrity and applicable specification versions.

A previous approval that has been revoked, superseded, or invalidated must not be accepted.
10.7.2 Engine identity
The engine's authoritative record must match the activation request.

The following must agree:
- class_id
- engine_id
- physical_node_id
- active_profile
- generation_epoch
- lifecycle_state
- allocator_lease_id
Any mismatch produces ACTIVATION_IDENTITY_MISMATCH or the applicable registered error.
10.7.3 Lifecycle eligibility
The current lifecycle state must permit the requested activation transition.

The activation agent must use the transition rules in the frozen QDH specification.

It must not assume that every provisioned engine can transition directly to STATE_ACTIVE.

If the current state does not permit activation, the request must be rejected or returned to the appropriate lifecycle process.
10.7.4 Allocation readiness
Before allocator enablement, the allocation authority must confirm:
- Current ownership.
- Valid lease.
- Valid fencing information.
- Correct generation epoch.
- No unresolved authority conflict.
- No stale allocator instance with valid-looking permissions.
- No outstanding allocation restriction.
An expired or unverifiable lease must block activation.
10.8 Activation authorization
Every production activation must have an explicit authorization record.

It must identify:
- The target engine.
- Its physical node.
- Its class and engine coordinate.
- Its current generation epoch.
- Its intended lifecycle transition.
- Its production environment.
- Its authorization scope.
- Its approving authority.
- Its issue and expiry timestamps.
- Its associated process record.
Authorization must be limited to the intended operation.

A previous activation approval must not be reused for a different engine, epoch, environment, or lifecycle transition.

The activation agent must verify authorization immediately before executing the transition.
10.9 Controlled lifecycle transition
The Database Operations Agent must perform the authorized lifecycle transition through the prescribed QDH procedure.

The operation must:
1. Read the authoritative current record.
2. Verify the expected state and epoch.
3. Verify allocator authority and fencing.
4. Apply only the permitted state transition.
5. Apply any required epoch or ownership changes only where explicitly prescribed.
6. Persist the required audit event.
7. Commit the transaction.
8. Read back the authoritative record.
9. Verify the resulting state.
The operation must respect the database triggers and constraints.

It must not bypass lifecycle invariants through direct privileged updates.
10.9.1 State transition restrictions
The exact transition must be defined by the frozen lifecycle state machine.

The activation workflow must not:
- Skip required intermediate states.
- Reactivate a permanently retired engine.
- Reset a generation epoch.
- Change the engine coordinate.
- Change physical-node binding without authorization.
- Remove tombstones.
- Restore retired identities.
- Ignore a failed audit commit.
If the state transition is rejected, the engine remains unapproved for production allocation.
10.10 Allocator enablement
Allocator enablement must occur only after the authoritative lifecycle transition has been committed and independently checked to the required level.

The Allocation Authority must confirm that the allocator:
- Holds the current authorized lease.
- Uses the current generation epoch.
- Operates within the assigned engine coordinate.
- Cannot allocate outside its permitted local coordinate range.
- Rejects stale authority.
- Records required allocation and lifecycle events.
- Fails closed if authority or audit persistence is lost.
10.10.1 Allocator enablement order
A failed allocator enablement must not automatically roll the lifecycle state backward.

The controller must follow the QDH failure and lifecycle rules to determine the appropriate restriction, quarantine, or recovery action.
10.11 Post-activation verification
After activation, the Monitoring Agent and Activation Agent must verify:
Area	Required verification
Lifecycle	Authoritative state matches the approved transition
Epoch	Current epoch is correct
Physical binding	Correct physical node remains associated
Allocator	Authorized allocator is operational
Lease	Lease is valid
Fencing	Stale authority is rejected
Database	Required transactions succeed
Audit	Required events are persisted
Monitoring	Signals are being collected
Alerting	Mandatory alerts are correctly routed
Security	No unauthorized access or control deviation
Allocation readiness	Engine is within authorized operating limits
The post-activation checks must not require issuing real production identities merely to prove that the engine is active.

Where an allocation-path test is required, it must use an explicitly authorized non-production test mechanism that cannot consume production coordinates or create misleading identity history.
10.12 Production operation controls
Once activation is confirmed, the engine enters controlled production operation under the approved operational policies.

The following controls remain mandatory:
- Allocator authority is continuously checked.
- Generation epoch remains authoritative.
- Lifecycle transitions are controlled.
- Local coordinate limits are enforced.
- Tombstones remain protected.
- Identity history remains permanent according to QDH rules.
- Audit events remain sequential and verifiable.
- Monitoring and alerting remain operational.
- Unauthorized configuration changes are rejected.
- Engine exhaustion follows the prescribed QDH procedure.
Activation does not grant unrestricted authority to modify the engine or its lifecycle.
10.13 Failure and rollback handling
Activation is a lifecycle operation, not an ordinary reversible configuration change.

Therefore, the workflow must not assume that a failed activation can safely be rolled back by restoring the previous database row.
Failure	Required response
Invalid activation authorization	Reject activation
Operational acceptance invalid	Return to Stage 09
Provisioning record mismatch	Return to Stage 07
Technical verification invalid	Return to Stage 08
Physical-node mismatch	Restrict activation and investigate
Invalid lifecycle state	Reject transition
Epoch mismatch	Reject activation and investigate
Allocator lease invalid	Keep allocator disabled
Fencing failure	Keep allocator disabled and escalate
Database transaction failure	Reconcile authoritative state
Audit persistence failure	Apply fail-hard policy
Post-activation monitoring failure	Restrict operation according to approved policy
Unexpected lifecycle state	Stop affected operations and investigate
Unauthorized activation attempt	Security incident
10.13.1 Uncertain transaction result
If the activation request times out after submission, the controller must not blindly execute it again.

It must:
1. Query the authoritative database.
2. Determine whether the transition committed.
3. Verify the corresponding audit event.
4. Compare the actual state and epoch with the requested operation.
5. Record the outcome.
6. Continue only if the committed state is valid and authorized.
If the outcome cannot be established, the engine must not be treated as successfully activated.
10.13.2 Quarantine
If a post-activation failure requires quarantine, the controller must invoke the authorized QDH lifecycle procedure.

Quarantine must not be implemented by silently changing application-level status while leaving the authoritative lifecycle state active.

The lifecycle state, allocator restrictions, and audit evidence must remain consistent.
10.14 Outcomes and decision rules
Outcome	Meaning	Next action
ACTIVATED	Authorized transition and post-activation checks succeeded	Stage 11
ACTIVATION_REJECTED	Activation was not authorized or permitted	Stop
ACTIVATION_IDENTITY_MISMATCH	Requested engine does not match authoritative record	Investigate
ACTIVATION_STATE_INVALID	Lifecycle transition is not permitted	Reject
ACTIVATION_AUTHORITY_INVALID	Activation approval is invalid	Reject
ALLOCATOR_AUTHORITY_INVALID	Allocator lease or fencing is invalid	Keep allocator disabled
ACTIVATION_DATABASE_FAILURE	Database operation failed	Reconcile
ACTIVATION_AUDIT_FAILURE	Required audit evidence failed	Stop
ACTIVATION_POSTCHECK_FAILED	Post-activation checks failed	Restrict and investigate
ACTIVATION_TIMEOUT	Activation exceeded deadline	Reconcile authoritative state
ACTIVATION_INCONCLUSIVE	Final state cannot be established	Hold
SECURITY_INCIDENT	Unauthorized activation or control violation	Security response
MANUAL_REVIEW	Automated decision insufficient	Assigned review
Only ACTIVATED may proceed to Stage 11.

An engine with an unresolved activation or allocator safety failure must not be treated as operationally active for allocation purposes.
10.15 Timeouts and escalation
The QDH Controller must enforce:
- A bounded activation authorization window.
- A deadline for pre-activation checks.
- A transaction timeout.
- A deadline for authoritative readback.
- A deadline for allocator enablement.
- A post-activation verification window.
- An escalation deadline for unresolved activation outcomes.
Every manual task must have a named owner and deadline.

Extensions require authorization and an audit record.

An activation timeout must trigger state reconciliation, not automatic repetition.
10.16 Audit and evidence requirements
The Engine Activation and Operational Record must include:
engine_activation_id
process_run_id
operational_acceptance_id
virtual_engine_provisioning_id
qdh_technical_verification_id
physical_engine_commissioning_id
class_id
engine_id
physical_node_id
active_profile
generation_epoch
pre_activation_lifecycle_state
post_activation_lifecycle_state
activation_authorization_reference
activation_protocol_id
activation_protocol_version
allocator_lease_id
allocator_authority_reference
fencing_verification_result
database_transaction_reference
database_commit_timestamp
audit_event_sequence
audit_event_hash
allocator_enablement_timestamp
allocator_health_result
post_activation_verification_results
monitoring_verification_result
alert_delivery_result
deviation_records
activation_agent_version
independent_verifier_id
operations_owner
release_authority_id
start_timestamp
completion_timestamp
decision_timestamp
activation_result
decision_reason
evidence_manifest_reference
evidence_integrity_reference
previous_activation_record_reference
next_stage_reference
The audit event must identify the authoritative lifecycle transition and its before/after state and epoch values.

The activation record must not replace the authoritative qdh_audit_events stream.
10.17 Completion and acceptance criteria
- [ ] Stage 09 operational acceptance is valid.
- [ ] Activation authorization is explicit and valid.
- [ ] Authorization identifies the exact engine and epoch.
- [ ] Provisioning and technical verification records are valid.
- [ ] Physical-node binding is verified.
- [ ] Profile and lifecycle state are valid.
- [ ] Allocator authority and lease are valid.
- [ ] Fencing and epoch checks pass.
- [ ] Monitoring and audit services are ready.
- [ ] Independent pre-activation review is complete.
- [ ] Authorized lifecycle transition is committed.
- [ ] Authoritative state is read back and verified.
- [ ] Required audit event is persisted and verified.
- [ ] Allocator is enabled under current authority.
- [ ] Post-activation checks pass.
- [ ] Operations owner acknowledges production responsibility.
- [ ] Activation evidence is complete and committed.
- [ ] Release Authority confirmation is recorded.
- [ ] Stage 11 forwarding reference is recorded.
Critical acceptance rule: The engine is considered activated only when the authoritative lifecycle state, current epoch, allocator authority, and required audit evidence all agree.
10.18 Stage summary
Item	Definition
Stage	10 — Activation and Controlled Production Operation
Primary objective	Activate an accepted virtual engine under controlled authority
Primary agent	Activation Agent
Lifecycle operation	Database Operations Agent
Allocator authority	Allocation Authority
Independent control	Independent Verification Agent
Final authority	Release Authority
Main output	Engine Activation and Operational Record
Standard target	Approximately 12 minutes
Success result	ACTIVATED
Next stage	Stage 11 — Fault and Lifecycle Management
Failure principle	No production allocation without an authorized lifecycle transition and verified allocator authority
Next: Stage 11 — Fault Detection, Incident Handling, and Lifecycle Management.

This stage will define automated detection, quarantine, investigation, remediation, recovery, de-verification, sanitization, exhaustion handling, and the decision to reclaim or permanently retire an engine. It must preserve the frozen QDH lifecycle rules and must never permit unsafe coordinate reuse.

Stage 11 — Fault Detection, Incident Handling, and Lifecycle Management
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 11 of 12
Stage name: Fault Detection, Incident Handling, and Lifecycle Management
Applies to: Commissioned, provisioned, technically verified, operationally accepted, and activated QDH virtual engines.
11.1 Purpose
Stage 11 defines how QDH detects, records, classifies, contains, investigates, and resolves faults or lifecycle events affecting an operational virtual engine.

The objectives are to:
1. Detect hardware, infrastructure, database, allocator, security, lifecycle, and audit failures.
2. Prevent unsafe identity allocation when engine integrity or allocator authority cannot be established.
3. Quarantine affected engines when required by the QDH lifecycle rules.
4. Preserve identity records, coordinate tombstones, generation epochs, and audit history.
5. Assign every incident to an accountable owner with a deadline.
6. Require independent verification for critical recovery and lifecycle decisions.
7. Return an engine to service only through an explicitly authorized and verified procedure.
8. Forward engines requiring reclamation or permanent retirement to Stage 12.
Stage 11 does not authorize arbitrary lifecycle transitions, coordinate reuse, identity reactivation, or generation-epoch modification. All such operations remain governed by the frozen QDH specification and database invariants.
11.2 Scope
Stage 11 covers:
- Continuous monitoring and fault detection.
- Alert creation and delivery.
- Incident registration and classification.
- Initial safety assessment.
- Allocator containment and authority verification.
- Quarantine and other authorized containment actions.
- Technical investigation and evidence collection.
- Remediation and controlled retesting.
- De-verification and sanitization where required.
- Recovery authorization and return-to-service verification.
- Requalification loopbacks.
- Exhaustion and rollover handling.
- Permanent-retirement referral.
- Incident closure and audit reconciliation.
Stage 11 does not replace:
- Hardware qualification in Stage 05.
- Physical engine commissioning in Stage 06.
- Virtual engine provisioning in Stage 07.
- QDH technical verification in Stage 08.
- Operational acceptance in Stage 09.
- Initial activation in Stage 10.
- Reclamation and permanent retirement in Stage 12.
11.3 Governing principles
11.3.1 Automation first
Monitoring, alert generation, incident registration, evidence collection, initial classification, and escalation should be automated wherever technically possible.

Manual investigation and remediation are permitted only when:
- The task is assigned to an authenticated individual.
- The individual has the required authorization.
- The task has a defined deadline.
- The action is recorded.
- Required independent verification is completed.
11.3.2 Fail closed
If the system cannot establish the integrity or authority of an engine, it must not assume that the engine is safe.

Examples include:
- Allocator authority cannot be verified.
- The current generation epoch is uncertain.
- Database state cannot be established.
- Audit continuity cannot be verified.
- Physical-node binding is inconsistent.
- An unauthorized lifecycle transition is detected.
- Identity or tombstone integrity is uncertain.
The affected operation must be blocked, and the incident must be escalated.
11.3.3 No silent retries
Retries must be bounded, recorded, and authorized by the applicable retry policy.

A timeout is not a successful operation. An uncertain transaction must be reconciled against authoritative database state before another state-changing operation is attempted.
11.3.4 Preserve permanent history
Incident handling must not:
- Delete identity records.
- Remove coordinate tombstones.
- Rewrite historical allocation records.
- Reset generation epochs.
- Reactivate permanently retired identities.
- Reissue retired coordinates.
- Break or silently restart the audit hash chain.
11.3.5 Lifecycle authority
The QDH lifecycle specification is authoritative for state transitions.

This document describes the operational process around those transitions. It does not create new legal transitions or override the frozen state machine.
11.4 Roles and responsibilities
Role	Responsibility
QDH Controller	Orchestrates incident workflow and authorized stage transitions.
Monitoring Agent	Continuously observes engine, allocator, infrastructure, and database health.
Incident Detection Agent	Correlates alerts and automatically opens incident records.
Incident Manager	Owns incident coordination, deadlines, escalation, and closure.
QDH Operations Agent	Performs authorized operational containment and recovery actions.
Allocation Authority	Confirms allocator ownership, lease validity, fencing, and epoch authority.
Infrastructure Engineer	Investigates and remediates physical and infrastructure faults.
Database Administrator	Investigates database integrity, availability, and recovery issues.
Security Officer	Investigates security events and authorizes security-related containment.
Diagnostic Agent	Executes approved diagnostic procedures and preserves evidence.
Lifecycle Management Agent	Executes only authorized lifecycle procedures.
Hardware Qualification Agent	Repeats hardware qualification tests when required.
Independent Verification Agent	Independently verifies critical findings, remediation, and recovery evidence.
Release Authority	Approves return to service or referral to Stage 12, as applicable.
Auditor	Reviews incident history, evidence, decisions, and procedural compliance.
One individual may hold multiple operational roles where organizational policy permits, but an independent verification decision must not be performed by the person who executed the action being verified.
11.5 Entry conditions
Stage 11 begins when any of the following occurs:
1. Monitoring detects an operational threshold violation.
2. An allocator reports an authority, lease, fencing, or epoch problem.
3. A database integrity or availability alert is raised.
4. An audit event cannot be committed or verified.
5. Hardware or infrastructure health degrades.
6. An unauthorized configuration or lifecycle change is detected.
7. A security event affects engine trust.
8. An operator reports an operational fault.
9. A scheduled lifecycle review identifies a condition requiring action.
10. An engine reaches a defined exhaustion or rollover condition.
11. An external dependency becomes unavailable and affects safe operation.
12. An independent review identifies an unresolved integrity concern.
An incident may also be opened from a Stage 10 activation post-check or a later operational review.
11.6 Required input data
Every Stage 11 incident must capture the following information.
Field	Requirement
incident_id	Unique permanent incident identifier.
process_run_id	Related qualification or lifecycle process identifier.
asset_id	Physical asset identifier.
physical_node_id	Physical platform identifier.
class_id	SMART/QDH class identifier.
engine_id	QDH engine identifier.
generation_epoch	Observed generation epoch.
incident_type	Classified incident category.
severity	Assigned incident severity.
detected_at	Detection timestamp.
detected_by	Monitoring agent or authenticated reporter.
source_event_id	Original alert or event reference.
observed_state	Authoritative observed lifecycle state, if available.
allocator_lease_id	Current lease reference, if available.
authority_status	Verified, invalid, unavailable, or uncertain.
last_verified_status	Last successfully verified operational status.
incident_owner	Assigned accountable owner.
response_deadline	Initial response deadline.
resolution_deadline	Target resolution deadline.
evidence_manifest_id	Evidence collection reference.
related_incident_id	Related or duplicate incident, if applicable.
specification_version	Applicable frozen specification version.
protocol_version	Applicable incident procedure version.
Missing mandatory information must be explicitly recorded. It must not be silently replaced with assumed values.
11.7 Incident classification
11.7.1 Classification categories
Category	Description	Initial handling
HARDWARE_FAULT	Physical component or platform failure.	Assess hardware safety and service integrity.
INFRASTRUCTURE_FAULT	Network, power, cooling, management, or facility failure.	Assess infrastructure dependency and containment.
DATABASE_FAULT	Database availability or consistency problem.	Block unsafe state-changing operations.
ALLOCATOR_FAULT	Allocator failure, lease loss, or authority uncertainty.	Stop affected allocation activity.
EPOCH_FENCING_FAULT	Stale or inconsistent generation epoch or fencing information.	Block allocation until authority is established.
LIFECYCLE_VIOLATION	Unauthorized or invalid lifecycle transition.	Contain and investigate.
IDENTITY_INTEGRITY_FAULT	Identity history or coordinate integrity cannot be established.	Block affected identity operations.
TOMBSTONE_INTEGRITY_FAULT	Tombstone history is missing, inconsistent, or cannot be verified.	Block affected reclamation or allocation operations.
AUDIT_INTEGRITY_FAULT	Audit sequence, event hash, or continuity cannot be verified.	Fail closed for affected operations.
SECURITY_INCIDENT	Unauthorized access, compromise, or security-policy violation.	Apply security containment procedure.
MONITORING_FAULT	Monitoring or alert delivery is unavailable.	Escalate and establish alternative verified observation.
CAPACITY_EXHAUSTION	Engine or coordinate capacity is exhausted.	Follow the exhaustion procedure.
CONFIGURATION_DRIFT	Operational configuration differs from the approved baseline.	Determine authorization and impact.
EXTERNAL_DEPENDENCY_FAULT	Required external service is unavailable.	Assess whether safe operation remains possible.
Multiple classifications may be attached to one incident. The primary classification must identify the condition that governs the safest response.
11.7.2 Severity levels
Severity	Meaning	Response target
SEV-1	Identity integrity, allocator safety, security, or lifecycle safety may be compromised.	5 minutes
SEV-2	Critical service or infrastructure degradation requiring urgent intervention.	15 minutes
SEV-3	Limited degradation with no established identity-integrity impact.	1 hour
SEV-4	Non-critical fault, maintenance issue, or informational condition.	1 business day
These are provisional operational targets. They are not represented as requirements of an international standard.

If severity is uncertain, use the higher reasonable severity until evidence supports reclassification.
11.8 Detailed workflow
11.8.1 Detection and incident creation
Step	Action	Responsible	Time limit
11.01	Receive monitoring event or authenticated fault report.	Monitoring Agent	5 seconds
11.02	Validate event source and authenticity.	Incident Detection Agent	10 seconds
11.03	Correlate event with engine, asset, and process records.	Incident Detection Agent	15 seconds
11.04	Check for duplicate or related incidents.	Incident Detection Agent	15 seconds
11.05	Generate permanent incident_id.	QDH Controller	5 seconds
11.06	Record initial event and available evidence references.	Incident Detection Agent	15 seconds
11.07	Assign preliminary classification and severity.	Incident Detection Agent	15 seconds
11.08	Assign Incident Manager and technical owner.	QDH Controller	30 seconds
11.09	Establish response and resolution deadlines.	Incident Manager	30 seconds
11.10	Commit incident registration and audit evidence.	QDH Controller	15 seconds
Target: 2 minutes.

If incident registration or its required audit commit fails, the incident must remain in an explicitly uncommitted or unavailable status. The controller must not report successful registration.

Where the fault itself prevents the authoritative audit service from accepting events, the system must use the approved emergency evidence-preservation mechanism. Such evidence does not replace the authoritative QDH audit stream and must later be reconciled under an authorized procedure.
11.8.2 Initial safety assessment
Step	Action	Responsible	Time limit
11.11	Retrieve current engine lifecycle state.	QDH Operations Agent	15 seconds
11.12	Verify generation epoch and allocator authority.	Allocation Authority	30 seconds
11.13	Verify physical-node binding and current asset status.	Infrastructure Engineer	30 seconds
11.14	Verify database availability and authoritative read access.	Database Administrator	30 seconds
11.15	Verify audit continuity and write availability.	Audit Verification Agent	30 seconds
11.16	Determine whether identity allocation must be blocked.	Allocation Authority	15 seconds
11.17	Determine whether containment or quarantine is required.	Incident Manager and QDH Operations Agent	30 seconds
11.18	Record the initial safety decision.	QDH Controller	15 seconds
Target: 3 minutes after incident registration.

The safety assessment must distinguish between:
- A fault that affects availability only.
- A fault that affects the reliability of the physical platform.
- A fault that affects allocator authority.
- A fault that affects identity or lifecycle integrity.
- A fault whose impact cannot yet be established.
Unknown impact must not be classified as harmless.
11.8.3 Containment and quarantine
Containment is required when continued operation could violate QDH safety or integrity requirements.

Possible containment actions include:
- Block new identity allocation.
- Disable affected allocator activity through the authorized control path.
- Revoke or invalidate an affected lease where the allocation authority requires it.
- Prevent stale allocator instances from issuing operations.
- Restrict management access.
- Isolate affected infrastructure.
- Enter an authorized quarantine lifecycle state.
The exact lifecycle transition must follow the frozen QDH lifecycle specification.
Step	Action	Responsible	Time limit
11.19	Determine the authorized containment procedure.	QDH Operations Agent	30 seconds
11.20	Confirm allocation authority and fencing requirements.	Allocation Authority	30 seconds
11.21	Obtain required authorization for containment.	Incident Manager / Security Officer	2 minutes
11.22	Execute authorized allocation blocking or containment.	QDH Operations Agent	1 minute
11.23	Execute quarantine transition if required and permitted.	Lifecycle Management Agent	1 minute
11.24	Read back authoritative engine state.	Database Verification Agent	30 seconds
11.25	Verify allocator containment and stale-writer exclusion.	Allocation Authority	1 minute
11.26	Record containment outcome and evidence.	QDH Controller	30 seconds
Target: 7 minutes after the containment decision.

If the normal containment mechanism is unavailable, the incident must be escalated immediately. Manual containment is permitted only through an approved emergency procedure with recorded authorization and subsequent independent verification.

An engine must not be declared quarantined merely because an operator requested quarantine. The authoritative state and the required allocator protections must be verified.
11.8.4 Investigation and evidence preservation
Step	Action	Responsible	Time limit
11.27	Freeze relevant diagnostic evidence against alteration.	Diagnostic Agent	2 minutes
11.28	Capture current health and telemetry snapshot.	Monitoring Agent	2 minutes
11.29	Collect hardware and infrastructure events.	Infrastructure Engineer	5 minutes
11.30	Collect database and transaction evidence.	Database Administrator	5 minutes
11.31	Collect allocator lease, fencing, and epoch evidence.	Allocation Authority	5 minutes
11.32	Collect lifecycle and identity history references.	Lifecycle Management Agent	5 minutes
11.33	Verify relevant audit sequence and event hashes.	Audit Verification Agent	5 minutes
11.34	Correlate timestamps and event sources.	Incident Manager	5 minutes
11.35	Identify root cause or declare cause unresolved.	Assigned technical owner	15 minutes
11.36	Produce investigation report.	Incident Manager	10 minutes
Initial investigation target: 45 minutes.

A complex incident may require an approved extended investigation deadline.

Evidence must retain:
- Source and collection method.
- Collection timestamp.
- Collector identity and software version.
- Integrity reference or hash.
- Relevant engine, epoch, and asset references.
- Chain-of-custody information where applicable.
- Original and derived evidence relationships.
Investigation must not mutate the original event history.
11.8.5 Remediation planning and authorization
A remediation plan must be created before corrective changes begin, except for explicitly authorized emergency containment.

The plan must include:
Field	Description
remediation_id	Unique remediation identifier.
incident_id	Related incident.
root_cause	Established or suspected cause.
affected_components	Hardware, software, database, allocator, or infrastructure components.
proposed_actions	Specific corrective actions.
risk_assessment	Expected effect and possible side effects.
change_authorization	Approved change reference.
assigned_owner	Person or authorized automation responsible.
start_deadline	Authorized start deadline.
completion_deadline	Authorized completion deadline.
verification_plan	Required post-remediation checks.
rollback_or_containment_plan	Approved response if remediation fails.
independent_verifier	Assigned verification authority.
Step	Action	Responsible	Time limit
11.37	Prepare remediation plan.	Technical owner	15 minutes
11.38	Assess security and lifecycle impact.	Security Officer / Lifecycle Management Agent	10 minutes
11.39	Verify remediation does not violate frozen QDH rules.	QDH Verification Agent	10 minutes
11.40	Review and authorize proposed change.	Release Authority	15 minutes
11.41	Assign remediation owner and deadline.	Incident Manager	5 minutes
11.42	Commit approved remediation plan.	QDH Controller	1 minute
Target: 56 minutes after investigation completion.

If remediation would require a lifecycle transition, generation-epoch change, allocator reassignment, identity-history operation, or coordinate reclamation, the applicable QDH procedure must govern that action. Stage 11 cannot independently authorize it.
11.8.6 Controlled remediation
Step	Action	Responsible	Time limit
11.43	Verify change authorization remains valid.	QDH Controller	30 seconds
11.44	Verify engine remains in its authorized containment state.	QDH Operations Agent	30 seconds
11.45	Verify the remediation target and scope.	Technical owner	1 minute
11.46	Execute approved corrective action.	Assigned technical owner	Per approved plan
11.47	Record every material change and command outcome.	Executing agent	During execution
11.48	Collect post-change component evidence.	Diagnostic Agent	5 minutes
11.49	Verify no unauthorized lifecycle or identity mutation occurred.	Independent Verification Agent	5 minutes
11.50	Commit remediation completion record.	QDH Controller	1 minute
The remediation deadline is defined by the approved plan rather than by a universal fixed limit.

If the task exceeds its deadline:
1. Mark the remediation REMEDIATION_TIMEOUT.
2. Preserve the partial execution record.
3. Notify the Incident Manager.
4. Escalate according to severity.
5. Keep containment in place unless an authorized decision establishes otherwise.
A failed remediation must not trigger an automatic return to service.
11.8.7 Retesting and requalification
The required retest scope depends on the fault and remediation.
Fault or change	Required verification
Hardware replacement or material hardware repair	Repeat affected inventory and qualification checks; return to Stage 03 and Stage 05 as appropriate.
Firmware or BIOS/UEFI change	Repeat Stage 04 configuration verification and affected Stage 05 tests.
Physical-node identity or platform binding change	Reassess Stage 03 and Stage 06 evidence.
Database schema, trigger, or integrity change	Repeat affected Stage 08 technical verification.
Allocator implementation or authority change	Repeat relevant Stage 08 allocator and fencing tests.
Lifecycle procedure or state-machine change	Repeat relevant Stage 08 lifecycle verification and obtain required approval.
Security configuration change	Repeat affected Stage 04 and Stage 08 checks; obtain Security Officer approval.
Monitoring or alert-routing change	Repeat relevant Stage 09 operational readiness checks.
Ordinary non-integrity operational repair	Run the incident-specific approved verification plan.
The following procedure applies:
Step	Action	Responsible	Time limit
11.51	Select required retest scope.	QDH Verification Agent	5 minutes
11.52	Verify test protocol and approved thresholds.	Independent Verification Agent	5 minutes
11.53	Execute required diagnostics and tests.	Relevant Qualification / Verification Agent	Per test protocol
11.54	Preserve all original and repeat test results.	Diagnostic Agent	During testing
11.55	Compare results against approved baselines.	QDH Verification Agent	10 minutes
11.56	Determine whether full requalification is required.	Release Authority	10 minutes
11.57	Commit retest report and decision.	QDH Controller	1 minute
Retest outcomes:
- RETEST_PASSED
- RETEST_FAILED
- RETEST_INCONCLUSIVE
- RETEST_TIMEOUT
- RETEST_UNAVAILABLE
- FULL_REQUALIFICATION_REQUIRED
- MANUAL_REVIEW_REQUIRED
A passing retest is not itself authorization to reactivate the engine.
11.8.8 De-verification and sanitization
Some incidents or lifecycle events require an engine to undergo de-verification and sanitization before reclamation or other authorized lifecycle processing.

These procedures must follow the frozen QDH lifecycle requirements.

The operational process must:
1. Verify that the engine is in a permitted state for the procedure.
2. Verify that allocator authority is contained.
3. Record the current generation epoch and lifecycle state.
4. Preserve all required identity and audit history.
5. Execute the approved de-verification procedure.
6. Execute sanitization using the approved protocol where required.
7. Collect completion evidence.
8. Independently verify the results.
9. Record any incomplete or failed operation.
10. Refer the engine to the applicable next stage.
Important: De-verification and sanitization are not equivalent to reclamation commit. Neither operation alone authorizes a new generation or reactivation.

If either procedure fails or cannot be verified, the engine must remain in the appropriate restricted lifecycle condition. The workflow must not advance as though the procedure passed.
11.8.9 Return-to-service decision
An engine may be considered for return to service only when all applicable requirements are satisfied.

Required conditions:
- Incident cause is established or formally accepted as unresolved with an approved risk disposition.
- All mandatory remediation actions are complete.
- Required retests pass.
- Required requalification stages pass.
- Current database state is authoritative and consistent.
- Generation epoch and allocator authority are verified.
- Physical-node binding remains valid.
- Audit continuity is verified.
- Security approval is obtained where applicable.
- Monitoring and alert delivery are operational.
- Independent verification is complete.
- Release Authority has approved the return-to-service decision.
If return to service requires a lifecycle transition, that transition must be explicitly permitted by the frozen QDH state machine.
Step	Action	Responsible	Time limit
11.58	Review investigation and remediation records.	Incident Manager	10 minutes
11.59	Verify retest and requalification results.	Independent Verification Agent	10 minutes
11.60	Verify database, epoch, allocator, and audit integrity.	QDH Verification Agent	10 minutes
11.61	Verify monitoring, security, and operational readiness.	Operations Manager / Security Officer	10 minutes
11.62	Produce return-to-service recommendation.	Incident Manager	5 minutes
11.63	Approve or reject the recommendation.	Release Authority	10 minutes
11.64	Execute permitted lifecycle procedure, if required.	Lifecycle Management Agent	Per QDH specification
11.65	Read back and independently verify final state.	Independent Verification Agent	5 minutes
11.66	Commit incident decision and evidence.	QDH Controller	1 minute
Possible decisions:
- RETURN_TO_SERVICE_APPROVED
- RETURN_TO_SERVICE_REJECTED
- CONTAINMENT_RETAINED
- REQUALIFICATION_REQUIRED
- STAGE_12_REFERRAL_REQUIRED
- PERMANENT_RETIREMENT_RECOMMENDED
- MANUAL_REVIEW_REQUIRED
A return-to-service approval does not authorize an otherwise prohibited lifecycle transition.
11.9 Engine exhaustion and rollover handling
Engine exhaustion must be treated according to the SMART/QDH specifications.

In particular, error code S64-E022 represents completed rollover and is not, by itself, a failure.

The incident workflow must distinguish:
1. A normal exhaustion condition handled by the prescribed rollover process.
2. An inability to complete rollover safely.
3. Exhaustion of the available engine ID space.
4. An allocator or authority failure that prevents safe rollover.
11.9.1 Normal exhaustion
When the engine reaches its defined exhaustion condition:
- Record the exhaustion event.
- Stop further allocation from the exhausted coordinate according to the specification.
- Verify allocator authority and the current generation epoch.
- Apply the prescribed rollover selection process.
- Verify the next eligible engine coordinate.
- Verify that no retired or restricted coordinate is reused.
- Record the rollover decision and audit evidence.
Normal exhaustion must not be classified as hardware failure merely because the local coordinate space is exhausted.
11.9.2 Failed or unsafe rollover
If rollover cannot be completed safely:
- Block the affected allocation operation.
- Preserve the exhaustion event.
- Record the failure classification.
- Escalate to the Allocation Authority.
- Do not guess another engine coordinate.
- Do not bypass tombstone or lifecycle checks.
- Do not reset the local watermark.
- Do not treat an unavailable rollover candidate as an eligible candidate.
11.9.3 Engine ID space exhaustion
When the available engine ID space is exhausted:
- Record the terminal capacity condition.
- Stop allocation requiring an unavailable engine coordinate.
- Preserve the historical coordinate and allocation records.
- Escalate to the designated QDH authority.
- Follow the applicable permanent-retirement or capacity-management procedure.
The workflow must not manufacture an additional engine ID outside the permitted coordinate range.
11.10 Escalation and timeout rules
Every incident must have an assigned owner, response deadline, resolution target, and escalation path.
Event	Required action
Response deadline exceeded	Escalate to Incident Manager.
SEV-1 containment not verified	Escalate immediately to Allocation Authority and Release Authority.
Allocator authority uncertain	Keep affected allocation blocked.
Database state uncertain	Do not perform state-changing recovery operations.
Audit integrity uncertain	Fail closed for affected operations and initiate audit investigation.
Remediation deadline exceeded	Record timeout and escalate to technical owner and Incident Manager.
Retest unavailable	Retain containment and mark verification incomplete.
Repeated remediation failure	Require new investigation and revised authorization.
Security compromise suspected	Notify Security Officer and invoke the security incident procedure.
No accountable owner	Escalate to Operations Manager; no manual action proceeds without authorization.
11.10.1 Manual intervention rules
Manual intervention must include:
- Authenticated operator identity.
- Incident and process references.
- Exact action requested.
- Reason for intervention.
- Authorization reference.
- Start timestamp.
- Deadline.
- Execution result.
- Evidence reference.
- Independent verification where required.
Extensions must be authorized and recorded before the existing deadline expires, unless an emergency policy explicitly provides otherwise.
11.10.2 Retry policy
Each automated operation must declare:
- Maximum retry count.
- Retry interval.
- Retryable failure classes.
- Non-retryable failure classes.
- Required state reconciliation before retry.
- Terminal outcome.
Retries must never be used to conceal an unknown transaction outcome or a persistent integrity failure.
11.11 Incident outcomes
The following outcomes are available to Stage 11.
Outcome	Meaning
INCIDENT_REGISTERED	Incident successfully recorded.
INCIDENT_CLASSIFIED	Classification and severity established.
CONTAINMENT_REQUIRED	Containment decision made.
ENGINE_QUARANTINED	Authorized quarantine state verified.
ALLOCATION_BLOCKED	Affected allocation operations blocked.
INVESTIGATION_IN_PROGRESS	Investigation active.
ROOT_CAUSE_IDENTIFIED	Root cause established.
ROOT_CAUSE_UNRESOLVED	Root cause cannot yet be established.
REMEDIATION_AUTHORIZED	Corrective action approved.
REMEDIATION_COMPLETED	Corrective action completed.
REMEDIATION_FAILED	Corrective action failed.
REMEDIATION_TIMEOUT	Remediation exceeded its deadline.
RETEST_PASSED	Required retesting passed.
RETEST_FAILED	Required retesting failed.
RETEST_INCONCLUSIVE	Retest result cannot establish compliance.
FULL_REQUALIFICATION_REQUIRED	Earlier qualification stages must be repeated.
RETURN_TO_SERVICE_APPROVED	Return-to-service decision approved.
RETURN_TO_SERVICE_REJECTED	Return-to-service decision rejected.
EXHAUSTION_HANDLED	Exhaustion handled under the prescribed rollover procedure.
ROLLOVER_BLOCKED	Rollover cannot safely proceed.
STAGE_12_REFERRAL_REQUIRED	Engine requires reclamation or retirement processing.
PERMANENT_RETIREMENT_RECOMMENDED	Permanent retirement is recommended for Stage 12 review.
INCIDENT_TIMEOUT	Incident processing exceeded its deadline.
INCIDENT_INCONCLUSIVE	Evidence is insufficient for a safe decision.
MANUAL_REVIEW_REQUIRED	Authorized human decision is required.
INCIDENT_CLOSED	Incident closure criteria satisfied.
Incident closure does not automatically imply engine activation or availability.
11.12 Forwarding and loopback rules
11.12.1 Loopback destinations
Condition	Destination
Hardware inventory changed	Stage 03
Configuration or firmware changed	Stage 04
Hardware qualification invalidated	Stage 05
Physical-node identity or commissioning invalidated	Stage 06
Virtual-engine provisioning integrity affected	Stage 07, subject to QDH authority
Database, allocator, lifecycle, serialization, or audit invariants affected	Stage 08
Operational monitoring or incident readiness affected	Stage 09
A previously approved engine requires a new controlled activation procedure	Stage 10
Reclamation or permanent retirement required	Stage 12
Loopback does not mean restarting the entire process with new identities or coordinates. It means repeating the relevant verification under the same authoritative history and applicable lifecycle rules.
11.12.2 Forwarding restrictions
Stage 11 must not forward an engine as operationally healthy when:
- Its lifecycle state is uncertain.
- Allocator authority cannot be verified.
- A required audit event is missing.
- A required retest has not passed.
- An unresolved security incident prevents approval.
- A required independent verification is absent.
- The engine is permanently retired.
- The engine is awaiting Stage 12 processing.
11.13 Audit and evidence requirements
All incident and lifecycle events must be recorded in the authoritative QDH audit architecture.

Stage 11 must not create a separate competing lifecycle history.

The incident record may reference supplementary evidence repositories, but the authoritative QDH audit event must preserve the relevant event reference and integrity relationship.
11.13.1 Required audit fields
At minimum:
- incident_id
- process_run_id
- asset_id
- physical_node_id
- class_id
- engine_id
- generation_epoch
- incident_type
- severity
- detected_at
- detected_by
- source_event_id
- incident_owner
- response_deadline
- resolution_deadline
- state_before
- state_after
- authority_status
- allocator_lease_id
- containment_action
- authorization_reference
- investigation_reference
- root_cause
- remediation_id
- change_authorization
- retest_reference
- requalification_reference
- independent_verifier
- release_decision
- decision_timestamp
- decision_reason
- evidence_manifest_id
- previous_audit_hash
- event_hash
Fields that do not apply must be explicitly represented according to the canonical serialization policy. They must not be fabricated.
11.13.2 Event recording
The following events must be auditable:
1. Incident detected.
2. Incident registered.
3. Severity assigned or changed.
4. Incident owner assigned or changed.
5. Initial safety assessment completed.
6. Allocation blocked.
7. Lease or authority changed.
8. Quarantine requested.
9. Quarantine committed and verified.
10. Evidence collected.
11. Investigation updated.
12. Remediation proposed.
13. Remediation authorized.
14. Remediation executed.
15. Retest started and completed.
16. Requalification required or completed.
17. De-verification started and completed.
18. Sanitization started and completed.
19. Return-to-service decision made.
20. Stage 12 referral made.
21. Incident closed.
11.13.3 Audit integrity
The existing QDH audit rules remain authoritative:
- Events must preserve their required ordering.
- Event hashes must follow the defined canonicalization rules.
- Hash-chain continuity must be verified.
- Genesis handling must follow the defined sentinel rule.
- Audit history must not be rewritten to conceal a failed operation.
- Audit commit failure must trigger the applicable fail-hard response.
Incident evidence does not authorize alteration of the qdh_audit_events history.
11.14 Stage completion criteria
Stage 11 may complete only when one of the following terminal decisions is established:

A. Return to service
- Incident investigation is complete.
- Required remediation is complete.
- Required retests and requalification pass.
- Database and audit integrity are verified.
- Allocator authority and epoch are verified.
- Independent verification is complete.
- Release Authority approves the return-to-service procedure.
- The final authoritative lifecycle state is verified.
B. Forward to Stage 12
- The engine is determined to require reclamation or permanent retirement.
- The relevant referral decision is authorized.
- The engine is placed in the lifecycle condition required for Stage 12.
- Allocation remains safely contained.
- All necessary history and evidence are preserved.
- The referral record is committed.
C. Remain under controlled incident management
- A required decision cannot yet be established.
- A remediation or investigation remains incomplete.
- The engine remains contained or otherwise restricted.
- A responsible owner and deadline remain assigned.
- Escalation and audit requirements remain active.
An unresolved incident must not be marked successfully completed merely to close a workflow timer.
11.15 Stage acceptance checklist
- [ ] Incident source authenticated.
- [ ] Unique incident identifier generated.
- [ ] Incident classification and severity recorded.
- [ ] Incident owner assigned.
- [ ] Response and resolution deadlines established.
- [ ] Engine, asset, class, engine ID, and epoch correlated.
- [ ] Allocator authority and fencing assessed.
- [ ] Database and audit integrity assessed.
- [ ] Required containment executed and independently verified.
- [ ] Evidence preserved with provenance and integrity references.
- [ ] Root cause established or formally recorded as unresolved.
- [ ] Remediation plan authorized.
- [ ] Every manual action has an owner, authorization, and deadline.
- [ ] Remediation outcome recorded.
- [ ] Required retesting and requalification completed.
- [ ] De-verification and sanitization completed where required.
- [ ] Return-to-service or Stage 12 referral decision authorized.
- [ ] Final lifecycle state verified.
- [ ] Required audit events committed.
- [ ] Incident closure or continued-management decision recorded.
11.16 Stage summary
Item	Definition
Stage	11
Name	Fault Detection, Incident Handling, and Lifecycle Management
Entry	Activated and operational QDH engine, or a valid operational/lifecycle incident
Primary automation	Monitoring and Incident Detection Agents
Accountable owner	Incident Manager
Technical authority	QDH Operations Agent and relevant domain authorities
Independent review	Independent Verification Agent
Final approval	Release Authority
Initial incident registration target	2 minutes
Initial safety assessment target	3 minutes
Containment target	7 minutes after containment decision
Initial investigation target	45 minutes
Remediation timing	Approved, incident-specific deadline
Output	Incident and Lifecycle Management Record
Forward destination	Stage 12, or authorized return to service
Core safety rule	No allocation or lifecycle operation when authority or integrity is uncertain
Stage 11 establishes the operational control loop for faults and lifecycle events. Stage 12 is the final stage: reclamation, coordinate retirement, and permanent engine retirement.

next
Stage 12 — Reclamation, Coordinate Retirement, and Permanent Engine Retirement
Document: QDH-TESTING-AND-QUALIFICATION.md
Stage: 12 of 12
Stage name: Reclamation, Coordinate Retirement, and Permanent Engine Retirement
Applies to: QDH virtual engines referred by Stage 11 or otherwise authorized for reclamation or permanent retirement under the QDH lifecycle specification.
12.1 Purpose
Stage 12 defines the controlled process for ending an engine's operational lifecycle, preserving its identity history, and determining whether its resources may be reclaimed or its coordinate must remain permanently retired.

Its objectives are to:
1. Verify that reclamation or retirement is authorized.
2. Prevent further allocation from an engine undergoing reclamation.
3. Verify allocator fencing and generation-epoch authority.
4. Complete de-verification and sanitization where required.
5. Preserve identity records and coordinate tombstones.
6. Ensure that retired identities and coordinates are never reissued.
7. Perform reclamation commit only under the QDH lifecycle rules.
8. Establish permanent retirement when required.
9. Preserve complete audit evidence.
10. Produce an independently verified terminal lifecycle record.
Stage 12 is the final workflow stage. It does not authorize the creation of new identity coordinates or the reactivation of permanently retired engines.
12.2 Fundamental distinctions
Three different operations must not be confused.
Operation	Meaning
Resource reclamation	Authorized recovery of eligible resources after the required lifecycle checks.
Coordinate retirement	Permanent prevention of future use of a particular logical engine coordinate.
Physical asset retirement	Removal of physical hardware from service and asset inventory, under the organization's asset-management process.
These operations may occur together, but they are not equivalent.

A physical server can be replaced without retiring a logical engine coordinate if the QDH specification and approved architecture permit the replacement.

Likewise, a logical engine coordinate may be permanently retired while the physical hardware remains in service for another authorized purpose.

The physical asset ID, physical node ID, logical engine coordinate, generation epoch, and individual SMART identities must remain distinct throughout this stage.
12.3 Governing principles
12.3.1 No reuse of retired identity coordinates
The process must preserve the permanent non-reuse rules.

It must not:
- Reissue a retired SMART identity.
- Reuse a retired local coordinate.
- Remove a coordinate tombstone.
- Rewrite historical identity records.
- Reactivate a permanently retired engine.
- Reset a generation epoch to an earlier value.
- Treat an absent database record as proof that a coordinate is available.
12.3.2 Reclamation requires proven authority
Before any reclamation operation:
- Allocator authority must be verified.
- The applicable lease and fencing conditions must be verified.
- The current generation epoch must be established.
- All affected allocation paths must be contained.
- The authoritative lifecycle state must be read back.
- Required approvals must be valid.
If any of these conditions cannot be established, reclamation must stop.
12.3.3 History is permanent
Reclamation must not erase:
- Identity allocation history.
- Identity retirement history.
- Predecessor and successor references.
- Coordinate tombstones.
- Engine lifecycle history.
- Audit events.
- Previous qualification and commissioning records.
12.3.4 Reclamation is not reactivation
A completed reclamation procedure does not automatically make an engine operational.

Any subsequent permitted lifecycle generation or provisioning procedure must follow the exact rules of the frozen QDH specification. A permanently retired coordinate cannot be returned to service.
12.3.5 Fail closed
If evidence is missing, state is uncertain, authority is unavailable, or an invariant cannot be verified, the engine must remain restricted.

A timeout, unavailable dependency, or incomplete sanitization result cannot be treated as a successful reclamation.
12.4 Roles and responsibilities
Role	Responsibility
QDH Controller	Orchestrates the final lifecycle workflow and records decisions.
Incident Manager	Provides Stage 11 referral and incident closure context.
Allocation Authority	Verifies allocator authority, lease, fencing, and epoch.
Lifecycle Management Agent	Executes authorized lifecycle procedures.
Database Administrator	Verifies database state and performs approved database operations.
Sanitization Agent	Performs the approved sanitization procedure where required.
Infrastructure Engineer	Handles physical infrastructure and hardware-related retirement.
Security Officer	Reviews security, data-sanitization, and access-removal requirements.
Independent Verification Agent	Independently verifies critical lifecycle operations and final evidence.
Release Authority	Approves reclamation or permanent retirement.
Asset Registry Agent	Updates physical asset records when hardware is retired or reassigned.
Auditor	Reviews final evidence, approvals, and audit continuity.
No actor may independently authorize and verify their own critical reclamation or permanent-retirement operation.
12.5 Entry conditions
Stage 12 may begin when one of the following conditions exists:
1. Stage 11 refers an engine for reclamation.
2. An engine has completed the required de-verification and sanitization process.
3. A physical or logical engine is determined to be unsuitable for continued operation.
4. An engine has reached a lifecycle condition requiring permanent retirement.
5. An engine ID space or coordinate condition requires terminal handling.
6. A security or integrity incident requires permanent retirement.
7. An authorized QDH lifecycle authority initiates retirement.
A Stage 12 request must identify its reason and applicable authority.
12.6 Required input data
Field	Requirement
retirement_process_id	Unique final lifecycle process identifier.
incident_id	Related Stage 11 incident, if applicable.
process_run_id	Original process reference.
asset_id	Physical asset identifier.
physical_node_id	Physical platform identifier.
class_id	SMART/QDH class identifier.
engine_id	Logical engine identifier.
generation_epoch	Current authoritative generation epoch.
lifecycle_state	Current authoritative lifecycle state.
allocator_lease_id	Current or last applicable allocator lease reference.
retirement_reason	Reclamation or retirement justification.
retirement_type	Resource reclamation, coordinate retirement, permanent engine retirement, or combined action.
deverification_reference	Required de-verification evidence.
sanitization_reference	Required sanitization evidence, if applicable.
tombstone_reference	Relevant coordinate tombstone evidence.
identity_history_reference	Identity history evidence.
authorization_reference	Applicable retirement authorization.
protocol_version	Approved reclamation and retirement procedure version.
specification_version	Applicable frozen QDH specification version.
independent_verifier	Assigned independent verifier.
Missing mandatory evidence must cause the process to enter a hold or rejection outcome.
12.7 Retirement classifications
12.7.1 Resource reclamation
Resource reclamation is the controlled recovery of resources when the QDH specification permits the operation.

It must not imply that an old identity coordinate is available for reuse.
12.7.2 Coordinate retirement
Coordinate retirement permanently prevents further use of the logical (class_id, engine_id) coordinate.

The corresponding history and tombstone evidence must remain available.
12.7.3 Permanent engine retirement
Permanent engine retirement establishes that the engine coordinate cannot return to service.

This is a terminal lifecycle outcome.
12.7.4 Physical asset retirement
Physical asset retirement is an infrastructure and asset-management operation.

It requires separate physical asset authorization and must not be confused with the logical QDH retirement decision.
12.7.5 Combined retirement
Where the approved decision requires both logical and physical retirement, the process must track each operation separately and retain the evidence for both.
12.8 Detailed workflow
12.8.1 Process initiation and authorization
Step	Action	Responsible	Time limit
12.01	Receive Stage 11 referral or authorized retirement request.	QDH Controller	10 seconds
12.02	Generate unique retirement_process_id.	QDH Controller	5 seconds
12.03	Verify the originating incident or authorization reference.	Incident Manager / Release Authority	30 seconds
12.04	Verify retirement reason and requested operation.	Lifecycle Management Agent	30 seconds
12.05	Authenticate requester and approving authority.	Security Officer	30 seconds
12.06	Assign responsible owner and independent verifier.	QDH Controller	30 seconds
12.07	Establish deadlines and escalation conditions.	Incident Manager	30 seconds
12.08	Record authorization and initial decision.	QDH Controller	15 seconds
Target: 3 minutes.

Possible outcomes:
- RETIREMENT_REQUEST_ACCEPTED
- RETIREMENT_REQUEST_REJECTED
- RETIREMENT_AUTHORITY_INVALID
- RETIREMENT_EVIDENCE_INCOMPLETE
- RETIREMENT_MANUAL_REVIEW_REQUIRED
No lifecycle state or coordinate is modified during request initiation.
12.8.2 Identity and lifecycle verification
Step	Action	Responsible	Time limit
12.09	Retrieve authoritative virtual_engines record.	Database Administrator	30 seconds
12.10	Verify exact class and engine coordinate.	QDH Verification Agent	15 seconds
12.11	Verify physical-node binding.	Infrastructure Engineer	30 seconds
12.12	Verify current generation epoch.	Allocation Authority	30 seconds
12.13	Verify current lifecycle state.	Lifecycle Management Agent	30 seconds
12.14	Retrieve identity history.	Database Administrator	1 minute
12.15	Retrieve relevant coordinate tombstones.	Database Administrator	1 minute
12.16	Verify predecessor and lineage references.	QDH Verification Agent	1 minute
12.17	Verify relevant audit sequence and hashes.	Audit Verification Agent	1 minute
12.18	Produce lifecycle verification report.	QDH Controller	1 minute
Target: 7 minutes.

The verification must establish that the requested engine is the correct engine and that the requested operation is permitted.

The absence of an identity record, tombstone, or lifecycle row must not be interpreted as permission to allocate or reclaim a coordinate.
12.8.3 Allocation containment and fencing
Before reclamation or permanent retirement, all affected allocation activity must be contained.
Step	Action	Responsible	Time limit
12.19	Retrieve current allocator authority status.	Allocation Authority	30 seconds
12.20	Verify lease ownership and validity.	Allocation Authority	30 seconds
12.21	Verify generation-epoch fencing.	Allocation Authority	30 seconds
12.22	Block new allocations through the authorized procedure.	QDH Operations Agent	1 minute
12.23	Prevent stale allocator operations.	Allocation Authority	1 minute
12.24	Verify no unauthorized active allocator remains.	Independent Verification Agent	1 minute
12.25	Read back authoritative engine state.	Database Administrator	30 seconds
12.26	Record containment evidence.	QDH Controller	30 seconds
Target: 5 minutes.

If the allocator cannot be fenced or the authoritative state cannot be established, reclamation must not proceed.
12.8.4 De-verification
De-verification confirms that the engine no longer meets the requirements for active operational service and that the required controls have been applied.

It is not an identity deletion operation.
Step	Action	Responsible	Time limit
12.27	Verify the engine is in a permitted de-verification state.	Lifecycle Management Agent	30 seconds
12.28	Retrieve the approved de-verification protocol.	QDH Controller	30 seconds
12.29	Verify protocol version and authorization.	Independent Verification Agent	30 seconds
12.30	Execute the permitted de-verification procedure.	Lifecycle Management Agent	Per protocol
12.31	Verify allocator remains contained.	Allocation Authority	30 seconds
12.32	Verify lifecycle state and generation epoch.	Database Verification Agent	30 seconds
12.33	Produce de-verification evidence.	Diagnostic Agent	2 minutes
12.34	Independently verify de-verification results.	Independent Verification Agent	2 minutes
12.35	Commit de-verification record.	QDH Controller	30 seconds
Possible outcomes:
- DEVERIFICATION_COMPLETED
- DEVERIFICATION_FAILED
- DEVERIFICATION_INCOMPLETE
- DEVERIFICATION_TIMEOUT
- DEVERIFICATION_NOT_PERMITTED
A failed de-verification procedure prevents progression unless the frozen lifecycle specification explicitly defines a separate authorized terminal procedure.
12.8.5 Sanitization
Sanitization requirements depend on the approved data-handling and security policies.

The process must establish:
- Which physical or logical resources require sanitization.
- Which approved sanitization protocol applies.
- Whether the operation is destructive.
- Whether evidence can be independently verified.
- Whether the operation affects shared physical resources.
- Whether any retained data or audit evidence must be preserved.
Sanitization must never destroy QDH identity history, coordinate tombstones, or required audit evidence.
Step	Action	Responsible	Time limit
12.36	Determine applicable sanitization requirements.	Security Officer	5 minutes
12.37	Identify affected storage and resources.	Infrastructure Engineer	5 minutes
12.38	Verify shared-resource impact.	Infrastructure Engineer	5 minutes
12.39	Select approved sanitization protocol.	Security Officer	5 minutes
12.40	Verify authorization and execution scope.	Independent Verification Agent	2 minutes
12.41	Execute approved sanitization.	Sanitization Agent	Per protocol
12.42	Collect sanitization evidence.	Sanitization Agent	5 minutes
12.43	Independently verify completion.	Independent Verification Agent	5 minutes
12.44	Commit sanitization record.	QDH Controller	30 seconds
Possible outcomes:
- SANITIZATION_COMPLETED
- SANITIZATION_FAILED
- SANITIZATION_INCOMPLETE
- SANITIZATION_TIMEOUT
- SANITIZATION_NOT_REQUIRED
- SANITIZATION_MANUAL_REVIEW_REQUIRED
If sanitization is not required, the reason and policy reference must be recorded.

If sanitization cannot be verified, the affected resource must remain restricted. The engine must not be represented as successfully sanitized.
12.8.6 Retirement decision
After verification, containment, de-verification, and required sanitization, the Release Authority must decide which terminal or reclamation path is authorized.
Step	Action	Responsible	Time limit
12.45	Review lifecycle and identity history.	QDH Verification Agent	5 minutes
12.46	Review de-verification evidence.	Independent Verification Agent	5 minutes
12.47	Review sanitization evidence or approved exemption.	Security Officer	5 minutes
12.48	Review tombstone and audit integrity.	Audit Verification Agent	5 minutes
12.49	Determine whether resource reclamation is permitted.	Lifecycle Management Agent	5 minutes
12.50	Determine whether coordinate retirement is required.	Allocation Authority / Release Authority	5 minutes
12.51	Determine whether permanent engine retirement is required.	Release Authority	5 minutes
12.52	Record final decision and rationale.	QDH Controller	1 minute
Decision outcomes:
- RECLAMATION_AUTHORIZED
- COORDINATE_RETIREMENT_AUTHORIZED
- PERMANENT_ENGINE_RETIREMENT_AUTHORIZED
- COMBINED_RETIREMENT_AUTHORIZED
- RETIREMENT_REJECTED
- RETIREMENT_DEFERRED
- RETIREMENT_MANUAL_REVIEW_REQUIRED
The decision must explicitly identify the permitted operation. A generic approval to “retire” is insufficient where the underlying operations have different effects.
12.8.7 Reclamation commit
Reclamation commit is a controlled lifecycle operation.

It must follow the exact transaction and state-transition rules defined by the frozen QDH specification.

The process must verify:
1. The current lifecycle state permits reclamation commit.
2. All required de-verification conditions are satisfied.
3. Required sanitization has passed or has an authorized exemption.
4. Allocator authority is contained and fenced.
5. The current generation epoch is verified.
6. Identity history remains intact.
7. Required coordinate tombstones remain intact.
8. The transition is authorized.
9. The database operation is atomic under the approved implementation.
10. The resulting state and epoch are independently verified.
Step	Action	Responsible	Time limit
12.53	Verify reclamation authorization.	QDH Controller	30 seconds
12.54	Verify all lifecycle prerequisites.	Lifecycle Management Agent	1 minute
12.55	Verify allocator containment and fencing.	Allocation Authority	30 seconds
12.56	Verify identity and tombstone preservation.	Database Verification Agent	1 minute
12.57	Execute authorized reclamation commit.	Database Operations Agent	1 minute
12.58	Read back authoritative lifecycle state.	Database Verification Agent	30 seconds
12.59	Verify generation-epoch behavior against QDH rules.	QDH Verification Agent	30 seconds
12.60	Verify permanent history and tombstone integrity.	Independent Verification Agent	1 minute
12.61	Commit reclamation evidence and audit event.	QDH Controller	30 seconds
Important generation-epoch rule: The epoch must change only as specified by the QDH reclamation procedure. The process must not invent an increment, reset, or replacement value.

A successful reclamation commit is not proof that the coordinate can be reused. Eligibility for any subsequent lifecycle operation must be established independently under the QDH specification.

If the transaction outcome is uncertain, the controller must perform authoritative readback and audit reconciliation. It must not blindly repeat the commit.
12.8.8 Permanent coordinate and engine retirement
Where permanent retirement is authorized, the process must establish the terminal state required by the QDH lifecycle specification.

The database schema defines STATE_RETIRED_PERMANENT as a lifecycle state. Its permitted entry conditions and transition rules remain governed by the QDH specification.
Step	Action	Responsible	Time limit
12.62	Verify permanent-retirement authorization.	Release Authority	30 seconds
12.63	Verify retirement prerequisites.	Lifecycle Management Agent	1 minute
12.64	Verify allocator containment.	Allocation Authority	30 seconds
12.65	Verify identity and tombstone preservation.	Database Verification Agent	1 minute
12.66	Execute authorized permanent-retirement transition.	Database Operations Agent	1 minute
12.67	Read back terminal lifecycle state.	Database Verification Agent	30 seconds
12.68	Verify coordinate is not eligible for reissue.	QDH Verification Agent	1 minute
12.69	Verify retired identity history remains intact.	Independent Verification Agent	1 minute
12.70	Commit permanent-retirement audit evidence.	QDH Controller	30 seconds
The terminal state must not be reversed through an administrative shortcut.

If the engine is already permanently retired, the process must verify that fact and preserve it. It must not attempt to repeat a transition that the state machine does not permit.
12.8.9 Physical asset disposition
Physical asset disposition is separate from logical QDH retirement.

Where the physical asset is being removed from service, the Asset Registry Agent must:
- Verify the asset identity.
- Verify physical ownership and custody.
- Record the disposition reason.
- Record whether the asset is being destroyed, transferred, stored, or repurposed.
- Preserve its asset history.
- Record relevant sanitization evidence.
- Link the physical disposition record to the logical retirement process.
- Ensure a replacement physical asset receives a distinct asset identity.
Step	Action	Responsible	Time limit
12.71	Determine physical asset disposition.	Infrastructure Engineer	5 minutes
12.72	Verify ownership and custody authorization.	Asset Registry Agent	5 minutes
12.73	Verify required physical sanitization evidence.	Security Officer	5 minutes
12.74	Update asset registry with disposition.	Asset Registry Agent	2 minutes
12.75	Independently verify asset record.	Independent Verification Agent	2 minutes
12.76	Link physical disposition to QDH retirement record.	QDH Controller	30 seconds
If the hardware is retained or reassigned, the record must clearly state that physical retirement did not occur.
12.8.10 Final verification and closure
Step	Action	Responsible	Time limit
12.77	Verify final lifecycle state.	Independent Verification Agent	1 minute
12.78	Verify allocator remains unable to issue unauthorized allocations.	Allocation Authority	1 minute
12.79	Verify identity history and tombstones.	Database Verification Agent	1 minute
12.80	Verify audit continuity and final event.	Audit Verification Agent	1 minute
12.81	Verify all approvals and evidence references.	Auditor	5 minutes
12.82	Approve final retirement record.	Release Authority	5 minutes
12.83	Commit final process record.	QDH Controller	30 seconds
12.84	Close Stage 12 workflow.	QDH Controller	30 seconds
A failed final verification prevents successful closure.
12.9 Failure handling
Failure	Required response
Retirement authorization invalid	Reject request; preserve evidence.
Engine identity mismatch	Stop; investigate coordinate and physical binding.
Lifecycle state uncertain	Stop all state-changing retirement operations.
Allocator authority unavailable	Keep allocation blocked; escalate.
Stale allocator cannot be fenced	Do not proceed with reclamation commit.
Identity history incomplete	Hold; investigate and reconcile through authorized procedure.
Tombstone missing or inconsistent	Fail closed; do not reclaim or reissue coordinate.
Audit chain invalid	Stop; initiate audit integrity investigation.
De-verification failed	Retain restricted lifecycle condition.
Sanitization failed	Retain resource restrictions and security escalation.
Reclamation commit uncertain	Read back authoritative state and reconcile audit before any retry.
Permanent-retirement transition rejected	Preserve current state and escalate; do not bypass state machine.
Physical asset record update failed	Keep physical disposition open and auditable.
Independent verification failed	Reject closure and retain restricted status.
12.9.1 No automatic reversal
A failure during reclamation or retirement must not automatically reverse a committed lifecycle transition.

Recovery must be based on authoritative state, the audit record, and the permitted QDH recovery procedure.
12.9.2 No silent cleanup
The system must not delete temporary records, incident evidence, or diagnostic information merely because the final lifecycle operation failed.

Retention and disposal must follow the applicable evidence and audit policies.
12.10 Time limits and escalation
The following are proposed workflow targets, excluding approved long-running sanitization, external dependencies, and formal change windows.
Activity	Target
Process initiation and authorization	3 minutes
Identity and lifecycle verification	7 minutes
Allocation containment and fencing	5 minutes
De-verification preparation and verification	5 minutes plus protocol execution
Sanitization preparation and verification	22 minutes plus protocol execution
Retirement decision	31 minutes
Reclamation commit	7 minutes
Permanent retirement	5 minutes
Physical asset disposition record	17 minutes
Final verification and closure	16 minutes
These targets are provisional engineering values. They must be validated through pilot operation and adjusted before being made normative.

Timeout rules:
- A timeout never implies success.
- The current authoritative state must be established before another state-changing operation.
- Unresolved operations remain open.
- A manual extension requires authorization and an audit record.
- A failed or unavailable verification blocks successful closure.
12.11 Audit and evidence requirements
All Stage 12 events must integrate with the authoritative qdh_audit_events stream.

Stage 12 must not create a competing lifecycle history.
12.11.1 Required audit fields
At minimum:
- retirement_process_id
- incident_id
- process_run_id
- asset_id
- physical_node_id
- class_id
- engine_id
- generation_epoch_before
- generation_epoch_after
- lifecycle_state_before
- lifecycle_state_after
- retirement_type
- retirement_reason
- authorization_reference
- allocator_lease_id
- authority_status
- fencing_verification
- identity_history_reference
- tombstone_reference
- deverification_reference
- sanitization_reference
- reclamation_commit_reference
- permanent_retirement_reference
- physical_asset_disposition_reference
- independent_verifier
- release_authority
- decision_timestamp
- decision_reason
- evidence_manifest_id
- previous_audit_hash
- event_hash
12.11.2 Required lifecycle events
The following events must be auditable:
1. Retirement request received.
2. Retirement process created.
3. Authorization verified.
4. Identity and lifecycle state verified.
5. Allocator containment initiated.
6. Allocator fencing verified.
7. De-verification started.
8. De-verification completed or failed.
9. Sanitization started.
10. Sanitization completed, failed, or declared not required.
11. Retirement decision authorized.
12. Reclamation commit initiated.
13. Reclamation commit completed or failed.
14. Permanent-retirement transition initiated.
15. Permanent-retirement transition completed or failed.
16. Physical asset disposition recorded.
17. Final lifecycle verification completed.
18. Final release decision recorded.
19. Stage 12 closed.
All events must preserve their ordering and hash-chain relationships under the frozen logging and lifecycle specification.
12.12 Terminal outcomes
Outcome	Meaning
RECLAMATION_COMPLETED	Authorized reclamation completed and verified.
COORDINATE_RETIRED_PERMANENTLY	Logical engine coordinate permanently retired.
ENGINE_RETIRED_PERMANENTLY	Engine reached its authorized terminal lifecycle state.
COMBINED_RETIREMENT_COMPLETED	Authorized combined retirement completed.
PHYSICAL_ASSET_RETIRED	Physical asset disposition completed.
PHYSICAL_ASSET_RETAINED	Physical hardware retained or reassigned.
RETIREMENT_REJECTED	Request rejected.
RETIREMENT_DEFERRED	Operation postponed pending evidence or authorization.
RECLAMATION_FAILED	Reclamation operation failed.
DEVERIFICATION_FAILED	De-verification failed.
SANITIZATION_FAILED	Sanitization failed.
TOMBSTONE_INTEGRITY_FAILURE	Tombstone integrity could not be established.
IDENTITY_HISTORY_INTEGRITY_FAILURE	Identity history could not be established.
ALLOCATOR_FENCING_FAILURE	Allocator fencing could not be verified.
AUDIT_INTEGRITY_FAILURE	Audit integrity could not be established.
RETIREMENT_TIMEOUT	Retirement workflow exceeded its deadline.
RETIREMENT_INCONCLUSIVE	Evidence is insufficient for a safe decision.
MANUAL_REVIEW_REQUIRED	Authorized human decision remains necessary.
STAGE_12_CLOSED	Final workflow closure criteria satisfied.
A terminal retirement outcome must be supported by the corresponding authoritative database state and audit evidence.
12.13 Final workflow diagram
12.14 Stage completion criteria
Stage 12 is complete only when all applicable requirements have been satisfied.
Reclamation completion
- [ ] Reclamation authorization is valid.
- [ ] Engine identity and lifecycle state are verified.
- [ ] Allocator authority and fencing are verified.
- [ ] Required de-verification is complete.
- [ ] Required sanitization is complete or an approved exemption is recorded.
- [ ] Identity history is preserved.
- [ ] Coordinate tombstones are preserved.
- [ ] Reclamation commit follows the frozen lifecycle specification.
- [ ] Generation-epoch behavior is verified.
- [ ] Independent verification passes.
- [ ] Audit evidence is committed.
Permanent retirement completion
- [ ] Permanent-retirement authorization is valid.
- [ ] Engine identity and lifecycle state are verified.
- [ ] Allocation is contained.
- [ ] Required de-verification and sanitization are complete.
- [ ] Permanent-retirement transition is permitted by the state machine.
- [ ] Terminal lifecycle state is verified.
- [ ] Coordinate cannot be reissued.
- [ ] Identity history and tombstones remain intact.
- [ ] Independent verification passes.
- [ ] Audit evidence is committed.
Physical asset disposition completion
- [ ] Physical asset identity is verified.
- [ ] Ownership and custody are authorized.
- [ ] Required physical sanitization evidence is available.
- [ ] Asset disposition is recorded.
- [ ] Physical asset history is preserved.
- [ ] QDH retirement record is linked to the asset record.
- [ ] Independent verification passes.
12.15 Final process closure
After Stage 12 closes, the QDH qualification and lifecycle workflow has reached its terminal process outcome.

The final record must identify:
- Original process and incident references.
- Physical asset and physical-node identity.
- Logical class and engine coordinate.
- Final generation epoch.
- Final lifecycle state.
- Reclamation or retirement classification.
- Identity history and tombstone references.
- Sanitization and de-verification evidence.
- Allocator containment and fencing evidence.
- Authorization and independent verification records.
- Final audit event and integrity reference.
- Closure timestamp and accountable authority.
No further operational stage follows Stage 12.

Any later action involving a new physical asset, a newly authorized logical engine, or a permitted new lifecycle generation must begin through the applicable authorized workflow. It must not reuse a permanently retired coordinate or erase the history of the previous engine.
12.16 Stage summary
Item	Definition
Stage	12
Name	Reclamation, Coordinate Retirement, and Permanent Engine Retirement
Entry	Authorized reclamation or retirement referral
Primary automation	QDH Controller and Lifecycle Management Agent
Technical authority	Allocation Authority and QDH Verification Agent
Security authority	Security Officer
Independent review	Independent Verification Agent
Final approval	Release Authority
Output	Final Reclamation and Retirement Record
Terminal result	Reclamation completed, coordinate retired, or engine permanently retired
Core safety rule	Never reuse retired identities or coordinates, and never discard permanent history
12.17 Overall 12-stage workflow closure
The complete process is now defined at the workflow-outline level.
The next work should be a consistency review across all 12 stages, particularly:
1. Exact lifecycle-state transition names and permitted paths against QDH-SPECIFICATION.md.
2. Reclamation and generation-epoch semantics against the frozen QDH rules.
3. Error-code mapping against ERROR-CODES.md and QDH-ERROR-CODES.md.
4. Audit event fields against QDH-LOGGING-AND-LIFECYCLE.md and the SQL schema.
5. All proposed time limits, retry policies, and escalation targets.
6. Separation between physical asset retirement and logical engine retirement.
The 12-stage process is a complete operational outline, but its proposed timings and detailed operational procedures should remain provisional until tested against the actual implementation and formally approved.
