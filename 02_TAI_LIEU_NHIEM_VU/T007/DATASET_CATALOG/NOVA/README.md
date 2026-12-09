# NOVA — Urban Settlements and Built Environment Dataset Guide

**Working domain:** urban form, population distribution, built-up areas and infrastructure context.  
**Status:** provisional data domain aligned with the repository's urban/built-environment description; confirm the specific T006 research question and AOI.

## Candidate datasets

### NOVA-01 — European Commission JRC Global Human Settlement Layer (GHSL)

GHSL is a family of products, not one interchangeable raster. Select the exact product and epoch:
- **GHS-POP:** gridded population distribution.
- **GHS-BUILT-S:** built-up surface.
- **GHS-BUILT-V:** built-up volume.
- **GHS-SMOD:** degree of urbanisation / settlement classification.
- **UCDB:** urban centre database.

**Potential use:** urban growth visualization, population exposure, settlement classification and broad built-environment context.

**Limitations:** products have different epochs, resolutions, CRS and methods. Population and built-up estimates are not building-level cadastral truth. GHSL does not provide full road, sewer, drainage, power or building structural networks.

**Official source:** https://human-settlement.emergency.copernicus.eu/datasets.php  
**Catalog status:** CANDIDATE.

### NOVA-02 — OpenStreetMap (OSM) as a vector infrastructure lead

- **What it is:** collaboratively mapped geographic features, including roads, buildings and selected infrastructure tags.
- **Potential use:** visual context and network topology where coverage is sufficiently complete.
- **Limitations:** completeness, positional accuracy, tag semantics and update times vary geographically. OSM is not an authoritative inventory of all assets; check the ODbL license and attribution/share-alike obligations before redistribution.
- **Official source:** https://www.openstreetmap.org/ and https://planet.openstreetmap.org/
- **Catalog status:** CANDIDATE; select an extract and document ODbL implications before use.

## Recommended combination

GHSL can provide consistent population/built-up context; OSM can add selected mapped vector features. For building-scale simulation, obtain authoritative local building footprints, road/drainage networks, land-use plans and asset data from the relevant Vietnamese/local authorities where access is permitted.

## Vietnam-first acquisition lead

Start with a selected city/district AOI. Search for local planning, cadastral/building, road, drainage and population datasets. The National Statistics Office and provincial/municipal portals may provide statistical context, but aggregate statistics do not replace geospatial infrastructure data.

## Critical scale warning

Global precipitation grids and global settlement grids are not sufficient for street-level flood simulation. That requires detailed terrain, rainfall observations/radar where available, drainage network geometry and capacities, imperviousness, boundary conditions and calibration observations.
