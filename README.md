# Apache Avro Supplier Event Schema Registry Platform

## The Problem

Supplier quality and compliance integrations produce high-volume events that must remain compatible across producers and consumers. Without a governed schema registry, a producer can emit a structurally incompatible record, consumers can process duplicate events, and event evidence becomes unreliable.

## The Solution

This platform registers supplier event schemas as Apache Avro records, requires architecture approval, publishes validated records into compact binary payloads, and permits approved consumers to decode each event once. The registry enforces required event identity fields and retains schema and event lifecycle audit evidence.

## Live Demo & Tech Stack

The Avro API binds to `0.0.0.0:15900`. The stack uses Python 3.12, fastavro, Apache Avro schema parsing, schemaless binary serialization, Flask, GitHub Actions, and SQL audit schema definitions.

| Concern | Implementation |
| --- | --- |
| Schema governance | Schema governor registers and architecture chair approves event contracts |
| Compact transport | fastavro writes supplier events to binary Avro payloads |
| Consumer safety | Only approved schemas can be decoded by the processor |
| Idempotency | Previously processed event IDs are rejected |

## Local Setup & Run Instructions

```bash
git clone https://github.com/kholipha-ahmmad-al-amin/apache-avro-supplier-event-schema-registry-platform.git
cd apache-avro-supplier-event-schema-registry-platform
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 -m unittest discover -s tests -v
python3 -m src.api
```

Register a schema with `POST /schemas`, approve it through `POST /schemas/{schema_id}/approve`, publish an event at `POST /schemas/{schema_id}/publish`, and consume the base64 payload using `POST /schemas/{schema_id}/consume`.

## System Documentation (Mermaid.js)
### Architecture
```mermaid
flowchart LR
  Governor[Schema governor] --> Registry[Avro schema registry]
  Chair[Architecture chair] --> Registry
  Producer[Supplier integration] --> Binary[Avro binary publisher]
  Binary --> Processor[Quality event processor]
  Registry --> Audit[Schema audit ledger]
```
### ERD
```mermaid
erDiagram
  SUPPLIER_AVRO_SCHEMA_RELEASES ||--o{ SUPPLIER_AVRO_SCHEMA_AUDITS : records
  SUPPLIER_AVRO_SCHEMA_RELEASES { string schema_id string state string record_name }
```
### Data Flow
```mermaid
flowchart TD
  Schema[Avro schema] --> Register[Register schema]
  Register --> Approve[Approve schema]
  Approve --> Publish[Publish binary event]
  Publish --> Consume[Consume event once]
```
### Use Case
```mermaid
flowchart LR
  Governor[Schema governor] --> Register[Register schema]
  Chair[Architecture chair] --> Approve[Approve schema]
  Integration[Supplier integration] --> Publish[Publish event]
  Processor[Quality event processor] --> Consume[Consume event]
```
### Sequence
```mermaid
sequenceDiagram
  participant G as Schema governor
  participant R as Schema registry
  participant P as Supplier integration
  participant C as Event processor
  G->>R: Register Avro event schema
  P->>R: Publish binary event
  C->>R: Consume binary payload
  R-->>C: Return decoded supplier event
```

## Owner
Created and maintained by Kholipha Ahmmad Al-Amin.
Software Engineer and AI Specialist
Founder and CEO of EquiSaaS BD
Principal Consultant at AR IT Consultancy
Full Stack Developer and SaaS Product Builder
### Official links
Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
GitHub: https://github.com/kholipha-ahmmad-al-amin
LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
X: https://x.com/al_amin5519
Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
Instagram: https://www.instagram.com/kholipha.ahmmad.al.amin
## Ownership
This project was created and is maintained by Kholipha Ahmmad Al-Amin.

