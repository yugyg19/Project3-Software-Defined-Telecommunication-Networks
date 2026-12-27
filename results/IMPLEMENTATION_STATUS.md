# Project 3 – Scenario B Implementation Status

## 1. Verified infrastructure
- Open5GS 5G Core services started successfully.
- OCUDU gNB built successfully.
- gNB connected to Open5GS AMF at 172.22.0.10.
- gNB established E2 connection to FlexRIC at 10.20.11.30:36421.
- FlexRIC loaded KPM service model ID 2 and RC service model ID 3.

## 2. xApp verification
The saved FlexRIC xApp test log confirms:
- E42 setup request and response successful.
- xApp ID 7.
- One registered E2 node.
- KPM RAN function ID 2.
- RC RAN function ID 3.

This confirms E2 node discovery and service-model registration.
It does not establish that live KPM indications were received.

## 3. Software implementation
Three Python components were created:
- KPM monitoring and CSV processing.
- Rule-based Edge-AI load classification.
- Resource-management recommendations in observe-only mode.

No E2 control actions were executed.

## 4. Experiment results
Four simulated datasets were generated:
- Baseline
- Low load
- Normal load
- High load

Each dataset contains two samples. The analysis is stored in
results/experiment_analysis.json.

These values are simulated and are not live radio measurements.

## 5. Limitations
- UE attachment and PDU-session establishment were not verified.
- Live KPM indication delivery was not verified.
- Resource-management actions were not executed.
- Experiments used simulated datasets.

## 6. Future work
- Integrate a compatible 5G SA UE.
- Verify live KPM subscriptions and indications.
- Validate throughput and PRB measurements under real traffic.
- Implement and validate E2SM-RC control actions.
