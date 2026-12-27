# Project 3 – Software-Defined Telecommunication Networks
## Scenario B: O-RAN Intelligent RAN Monitoring and Resource Management

## Abstract
This project implements and evaluates a software-defined O-RAN architecture for intelligent RAN monitoring and resource-management recommendations. The implementation uses the OCUDU gNB, Open5GS 5G Core and FlexRIC Near-RT RIC. Three Python components were developed for KPM data processing, rule-based Edge-AI analysis and observe-only resource-management recommendations.

The infrastructure integration and E2/E42 connectivity were verified. A separate simulated dataset was used to test the monitoring and analysis pipeline. Full UE attachment, live KPM indication delivery and E2 control execution remain future work.

## 1. Introduction
Open Radio Access Network (O-RAN) introduces open interfaces and disaggregated network functions to support flexible and intelligent radio access networks. The Near-Real-Time RAN Intelligent Controller (Near-RT RIC) enables applications to monitor network performance and support resource-management decisions through standardized service models.

The objective of this scenario is to establish an O-RAN monitoring architecture, verify communication between the gNB and Near-RT RIC, and implement software components for performance analysis and resource recommendations.

## 2. Objectives
- Deploy an Open5GS 5G Core.
- Build and configure an OCUDU gNB.
- Deploy FlexRIC as the Near-RT RIC.
- Establish E2 connectivity between the gNB and FlexRIC.
- Load KPM and RC service models.
- Verify xApp connectivity through E42.
- Implement KPM processing and Edge-AI analysis.
- Generate explainable resource-management recommendations.
- Evaluate the processing pipeline using labelled simulated datasets.

## 3. System Architecture

The implemented architecture consists of:

1. **5G Core:** Open5GS provides core-network functions, including AMF, SMF, UPF, NRF, AUSF, UDM and other supporting services.
2. **gNB:** OCUDU provides the 5G radio access network node.
3. **Near-RT RIC:** FlexRIC provides the RAN intelligent controller.
4. **E2 interface:** Connects the gNB to FlexRIC using SCTP.
5. **E42 interface:** Provides the xApp connection to FlexRIC.
6. **KPM monitoring:** Processes performance measurement records.
7. **Edge-AI:** Applies rule-based load classification.
8. **Resource management:** Produces recommendations in observe-only mode.

### Main interface configuration

| Component | Address / Port |
|---|---|
| Open5GS AMF | 172.22.0.10 |
| FlexRIC | 10.20.11.30 |
| E2 interface | SCTP 36421 |
| E42 interface | 36422 |
| KPM service model ID | 2 |
| RC service model ID | 3 |

## 4. Implementation

### 4.1 Open5GS Core
The existing Open5GS deployment was restarted successfully. The required services, including MongoDB, NRF, SCP, AMF, SMF, UPF, AUSF, UDM, UDR, PCF, BSF and NSSF, were running.

The AMF address was verified as 172.22.0.10.

### 4.2 OCUDU gNB
The OCUDU source was compiled successfully with ZeroMQ support enabled. The gNB configuration used:
- NR band: n3
- DL ARFCN: 368500
- Channel bandwidth: 20 MHz
- Subcarrier spacing: 15 kHz
- PCI: 1
- PLMN: 00101
- TAC: 1

The gNB successfully connected to the Open5GS AMF and established E2 connectivity with FlexRIC.

### 4.3 FlexRIC Near-RT RIC
FlexRIC was compiled and deployed in Docker. The Near-RT RIC loaded the KPM and RC service models.

The gNB sent an E2 Setup Request. FlexRIC accepted the KPM and RC RAN functions.

### 4.4 xApp Connectivity
The FlexRIC monitoring xApp test successfully completed E42 setup. The saved test log confirms:
- E42 Setup Request transmitted.
- E42 Setup Response received.
- xApp ID: 7.
- Registered E2 nodes: 1.
- KPM RAN function ID: 2.
- RC RAN function ID: 3.

This verifies xApp connectivity and E2 node discovery. It does not prove that live KPM indications were received.

## 5. Software Components

### 5.1 KPM Monitor
File: `xapps/kpm-monitor/kpm_monitor.py`

The component reads measurement records from a CSV file, converts numeric values and exports processed records to JSON.

Output: `results/kpm_processed.json`

### 5.2 Edge-AI Analysis
File: `xapps/edge-ai/edge_ai.py`

The component applies rule-based analysis to available measurement records. It identifies high-load conditions when downlink or uplink PRB usage reaches 80% or higher.

Output: `results/edge_ai_analysis.json`

This is a rule-based prototype, not a trained machine-learning model.

### 5.3 Resource Management
File: `xapps/resource-management/resource_manager.py`

The component generates resource-management recommendations based on the Edge-AI classification.

The implementation operates in OBSERVE_ONLY mode. It does not execute E2 control actions or change radio-resource allocation.

Output: `results/resource_recommendations.json`

## 6. Experimental Evaluation

Four simulated scenarios were created:
- Baseline
- Low load
- Normal load
- High load

Each scenario contains two samples. The values are illustrative simulated measurements used to test the software pipeline. They are not measurements collected from the live gNB.

### 6.1 Average Results

| Scenario | DL PRB (%) | UL PRB (%) | DL throughput | UL throughput |
|---|---:|---:|---:|---:|
| Baseline | 32.5 | 16.5 | 47.0 | 13.5 |
| Low load | 22.5 | 11.0 | 51.0 | 15.5 |
| Normal load | 57.5 | 36.5 | 33.5 | 9.5 |
| High load | 91.5 | 80.0 | 12.5 | 4.5 |

Throughput values are in the arbitrary units of the simulated dataset and must not be interpreted as Mbps.

### 6.2 Discussion
The simulated results illustrate the expected relationship between resource utilization and throughput. The high-load scenario has the highest average PRB utilization and the lowest average throughput. The low-load scenario has the lowest PRB utilization and highest throughput in the generated dataset.

The Edge-AI component identifies high-load records using the configured 80% PRB threshold. The resource-management component then produces recommendations for review without executing network-control actions.

These results demonstrate the software-processing workflow, not measured performance of a live radio network.

## 7. Verification Results

| Test | Result |
|---|---|
| OCUDU gNB compilation | Successful |
| Open5GS core startup | Successful |
| gNB connection to AMF | Successful |
| gNB E2 connection to FlexRIC | Successful |
| FlexRIC KPM service model loading | Successful |
| FlexRIC RC service model loading | Successful |
| xApp E42 setup | Successful |
| E2 node discovery by xApp | One node discovered |
| KPM and RC function discovery | IDs 2 and 3 |
| Python processing pipeline | Successful on simulated data |
| Edge-AI classification | Successful on simulated data |
| Resource recommendations | Successful in observe-only mode |

## 8. Limitations
- UE registration and PDU-session establishment were not verified.
- Live KPM subscriptions and measurement indications were not demonstrated.
- The Python monitoring pipeline was tested using simulated CSV records rather than live E2 measurements.
- Edge-AI uses threshold-based rules rather than a trained machine-learning model.
- E2SM-RC control actions were not executed.
- The experiments contain two simulated samples per scenario and are not sufficient for statistical performance conclusions.

## 9. Future Improvements
- Integrate a compatible 5G Standalone UE and verify registration.
- Establish a user-plane PDU session and generate real traffic.
- Verify live KPM subscriptions and indications.
- Connect the KPM processing component to live measurements.
- Train and evaluate an Edge-AI model using collected network data.
- Implement and validate E2SM-RC resource-control procedures.
- Perform repeated experiments using measured traffic and larger datasets.

## 10. Conclusion
Scenario B demonstrates a working software-defined O-RAN infrastructure integration at the gNB, 5G Core and Near-RT RIC connectivity level. The OCUDU gNB successfully connected to the Open5GS AMF and FlexRIC through E2. FlexRIC loaded the KPM and RC service models, and the xApp successfully connected through E42 and discovered one E2 node with RAN function IDs 2 and 3.

The additional Python components demonstrate KPM record processing, rule-based Edge-AI classification and observe-only resource-management recommendations using simulated datasets.

Although UE attachment, live KPM indications and active E2 control remain unverified, the project establishes the infrastructure and software foundation for further O-RAN intelligent RAN monitoring and management.
