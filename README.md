<p align="center"><img src="https://raw.githubusercontent.com/open-orbit/orbit/main/docs/brand/orbit-logo.png" width="420" alt="Open ORBIT logo"></p>

# ORBIT Registry

An independently usable catalog of standards, technologies, ontologies,
research, and interoperability assessments for digital twins in the built
environment. The initial migration preserves all 235 identifier records from
the founding ORBIT catalog.

| Read | Use |
| --- | --- |
| [Registry manifest](registry.json) | Category files, schema and validation entry points |
| [Standards](standards/entries.json) | Standards, specifications and reference systems |
| [Publications](publications/bibliography.json) | Structured bibliography |
| [Phase 1 evidence baseline](assessments/phase-one.md) | Seven domains with primary sources and test questions |
| [Coverage matrix](assessments/coverage.json) | Evidence for all 12 initial requirements |
| [Gap assessment](assessments/gap-evidence.json) | 14 evidence records across 13 approach families |
| [Source policy](sources/README.md) | Verification status, provenance and permissions |
| [Release procedure](RELEASING.md) | Check the catalog and prepare a pinned snapshot |

The [ORBIT specification](https://github.com/open-orbit/orbit) owns normative
terms and requirement identifiers. This registry publishes research evidence
independently of any specification version.

Use Python 3.12, install `tools/requirements.txt`, and run
`python tools/check.py`. See [license terms](LICENSE.md).
