# Salesforce Tools & Platforms

**Purpose**: Document Salesforce-specific tools, platforms, and how they work. This knowledge persists across all conversations.

## CI/CD & Build Systems

### Falcon
**What it is**: Salesforce's CI/CD platform

**Key concepts**:
- Addon-based deployment model
- Bazel for builds
- Integration with Argus for metrics
- _(add more as you share)_

**How Temporal uses it**:
- _(to be populated)_

---

## Monitoring & Observability

### Argus
**What it is**: Salesforce's time-series metrics database and query system

**Key concepts**:
- Query language with aggregators and downsampling
- All services emit metrics to Argus
- Integrates with Grafana for visualization
- High cardinality support

**Query patterns**: See `argus_query_language.md`

**How Temporal uses it**:
- All service metrics
- Replication monitoring
- Alert definitions

### Grafana
**What it is**: Visualization layer for metrics

**Integration**: Connects to Argus as data source

---

## Work Tracking

### GUS
**What it is**: _(to be documented)_

---

## Feature Management

### GrowthBook
**What it is**: Feature flag management platform

**Team convention**: Always wrap new features in feature flags

---

## Infrastructure

### Kubernetes / Container Platform
**What it is**: _(to be documented)_

---

## Other Tools

_(Add as you encounter them: ICD, WardenAIOps, etc.)_

---

**Maintenance**: Add tools as you mention them in conversations. Claude will reference this automatically.
