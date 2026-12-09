# Replacement integration matrix — Python Dataset Lab

| Capability | Python substitute | GAMA parity | Unity parity | Evidence produced |
|---|---|---|---|---|
| SHA-256 integrity | hashlib streaming hash | Not applicable | Not applicable | hash + verify JSON |
| CSV/GeoJSON structural QA | Python csv/json parser | Partial preflight | Partial preflight | inspect output |
| Raster/NetCDF scientific QA | Not implemented in core; optional specialist readers are a future extension | No | No | Must be added per selected product |
| License evidence tracking | Manifest completeness checks | No legal interpretation | No legal interpretation | audit report with NOT_APPROVED state |
| Small scalar-field simulation | Explicit 2D diffusion demo | Demonstrates numerical loop only | Demonstrates data-driven field output only | CSV frames + JSON metrics |
| Agent/point interchange | CSV export | Import-ready shape, not model-specific GAML | JSON interchange, not a Unity scene | exported files |
| 3D rendering / VR | Not included | No | No | Requires a renderer/target app |
| Scientific validation | Human + domain-specific tests | No | No | Independent validation evidence |

## Important interpretation

“Replacement” here means an independent pre-integration workbench so that data acquisition, integrity, metadata, basic QA, simple numerical tests and interchange can proceed without GAMA/Unity. It does not claim feature equivalence with either platform.

For the current candidate list, the next engineering increment should be selected from actual downloaded formats: GeoTIFF, NetCDF/GRIB, GeoJSON, CSV or HDF. A generic reader cannot safely infer every scientific variable's units, vertical level, scale factor, calendar, nodata convention or quality flag.
