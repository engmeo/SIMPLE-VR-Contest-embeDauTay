# ENERGIA — Hệ thống điện và chuyển dịch năng lượng

**Spec:** ENERGIA-SCI-001 | **Status:** BASELINE_SPECIFIED / SITE_PENDING / NOT_CALIBRATED

## Câu hỏi
Cơ cấu nguồn điện, nhu cầu, công suất, nhập/xuất và cường độ phát thải thay đổi thế nào theo kịch bản chuyển dịch? Tăng nguồn biến thiên cần flexibility, storage, transmission và demand management nào?

**Baseline:** national/regional electricity transition and emissions. Grid operation/dispatch là scope fidelity cao hơn, tách biệt.

## Biên và cơ chế
Country/market zone; annual cho transition, monthly/hourly cho variability/adequacy. Demand + installed capacity + availability/resource + fuel/storage/network constraints → dispatch/generation mix → imports/exports/curtailment/reliability → operational emissions/cost. Capacity MW khác generation MWh. Operational emissions khác lifecycle emissions.

## Biến cốt lõi
Installed capacity (MW), generation (MWh/time), demand (MW hoặc MWh/time), imports/exports (MWh), capacity factor (0–1), curtailment (MWh), storage charge/discharge/SOC (MW/MWh/%), emissions (tCO2e hoặc pollutant mass), intensity (gCO2e/kWh).

## Mô hình
National transition accounting: annual capacity/generation/emission-factor scenarios. Hourly adequacy/dispatch: time-series balance/optimization khi có hourly demand, availability, fuel and storage constraints. Grid operation dùng pandapower/PyPSA hoặc tool tương đương chỉ khi có topology, line parameters, generator/load nodes, limits and dispatch rules. Emissions = generation × factor với technology/boundary rõ; LCA tách riêng.

## Dataset mapping
Ember monthly/yearly: country-level generation/demand/emissions, không plant dispatch. IRENA: renewable capacity/generation. OPSD: selected European time series, không phải Vietnam grid. Vietnam cần EVN/system operator/official sources; review rights, definitions and temporal resolution. Dispatch cần generator availability/cost, hourly demand, topology, line limits, reserves, storage and interconnector constraints.

## Can thiệp/KPI
Renewables, storage, demand response, efficiency, transmission, flexible generation, interconnection. KPI: emissions intensity, renewable share, curtailment, unserved energy chỉ khi adequacy model đủ, peak demand, system cost, import dependence. Annual mix không đủ để kết luận reliability.

## Cross-world
ENERGIA → ATMOS plant emissions; ENERGIA → OMEGA material requirements/ash/end-of-life; ATMOS → ENERGIA weather availability and heat demand; NOVA → ENERGIA urban load/distributed generation; OMEGA → ENERGIA waste-to-energy with explicit efficiency and boundary.

## Uncertainty/review
Demand growth, costs, capacity factor, fuel, policy, weather, emission factors, degradation, network constraints and scenario assumptions. Scenario output không phải forecast. Reconcile generation/demand/flows and get power-system engineer review for dispatch claims.

## Sources
Ember monthly https://ember-energy.org/data/monthly-electricity-data/  
Ember yearly https://ember-energy.org/data/yearly-electricity-data/  
IRENA https://www.irena.org/Data/Downloads/Tools  
OPSD https://open-power-system-data.org/data-sources/  
PyPSA https://pypsa.org/  
pandapower https://www.pandapower.org/
