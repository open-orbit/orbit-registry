# Phase 1 evidence baseline

Review date 2026-12-07. The registry retains 235 catalog records. A
`source-checked` record documents the scope supported by its cited primary
sources. Other records remain leads. The catalog and the assessment do not
measure production adoption.

| Area | Sources reviewed | Exchange question |
| --- | --- | --- |
| BIM and geometry | [IFC 4.3](https://standards.buildingsmart.org/IFC/RELEASE/IFC4_3/), [glTF](https://registry.khronos.org/glTF/), [OpenUSD](https://openusd.org/release/intro.html) | Can a renderer trace a representation to a model element and revision? |
| Geospatial | [GeoJSON](https://www.rfc-editor.org/rfc/rfc7946), [GeoPackage](https://www.geopackage.org/), [OGC API Features](https://docs.ogc.org/is/17-069r4/17-069r4.html) | Do identifiers, coordinate order and spatial references survive exchange? |
| Construction ontologies | [cSite](https://digiconstructlab-tu-delft.github.io/cSiteOntology/index-en.html), [DiCon](https://research.aalto.fi/en/publications/a-shared-ontology-suite-for-digital-construction-workflow/), [DTC](https://dtc-ontology.cms.ed.tum.de/ontology/v2/), [BOT](https://w3c-lbd-cg.github.io/bot/) | Which existing vocabularies already link activities, locations and resources? |
| Scheduling and execution | [Microsoft Project XML](https://learn.microsoft.com/en-us/office-project/xml-data-interchange/task-elements-and-xml-structure?view=project-client-2016), [Advanced Work Packaging](https://www.construction-institute.org/awp-overview), [Last Planner System](https://leanconstruction.org/wp-content/uploads/2023/10/2023_LCI_LeanConstructionPlannerStandard-Work.pdf) | Can independent tools preserve link type, calendar basis and constraint evidence? |
| Manufacturing | [ISO 23247](https://www.iso.org/standard/75066.html), [Asset Administration Shell](https://industrialdigitaltwin.org/en/content-hub/aasspecifications/specification-of-the-asset-administration-shell-part-1-metamodel-idta-number-01001), [MTConnect](https://model.mtconnect.org/Version2.3/DeviceInformationModel/) | Which asset identities and telemetry can be mapped to construction activities? |
| Platforms and open-source implementations | [BIM2TWIN](https://cordis.europa.eu/project/id/958398/results), [ASHVIN](https://cordis.europa.eu/project/id/958161/reporting), [IfcOpenShell](https://github.com/IfcOpenShell/IfcOpenShell), [CesiumJS](https://cesium.com/platform/cesiumjs/) | Which integrations are demonstrated, and which facts can an independent consumer verify? |
| United States | [NBIMS-US v4](https://nibs.org/nbims/v4/), [NOAA NGS datums](https://geodesy.noaa.gov/datums/), [NIST survey foot guidance](https://www.nist.gov/pml/us-surveyfoot) | Can an exchange declare a horizontal realization, vertical datum and legacy units without guessing? |

The [bibliography](../publications/bibliography.json) provides persistent IDs,
source links and DOI metadata for the selected papers. The [coverage
matrix](coverage.json) links every initial ORBIT requirement to candidate
standards. Each row records a documented outcome and the test still needed.
The [gap evidence](gap-evidence.json) keeps domain coverage, independently
reproduced exchange and adoption evidence separate. The DTC ontology row
expands the BIM2TWIN evidence family and is not an independent comparator.
