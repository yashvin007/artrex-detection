# ARTEX-Style Attack Detection: A GRC Project

A defensive lab project: detect and respond to fast, automated behaviour reported in ARTEX (AI-agent) campaigns, and map each detection to security controls.

> **Status:** the data generator runs. The Splunk searches and dashboard still need to be tested in the lab; see [testing](docs/testing.md). All events are simulated. This project does not use ARTEX and contains no attack code.

## What is covered
| ID | Behaviour | MITRE ATT&CK | Search |
|----|-----------|--------------|--------|
| D1 | Password spraying | T1110.003 | [d1](detections/d1_password_spray.spl) |
| D2 | Web exploitation attempt | T1190 | [d2](detections/d2_web_exploit.spl) |
| D3 | Possible web shell | T1505.003 | [d3](detections/d3_web_shell.spl) |
| D4 | Privileged group change | T1098.007 | [d4](detections/d4_priv_change.spl) |
| D5 | Unusual outbound traffic | T1571 | [d5](detections/d5_outbound.spl) |

## Lab
```mermaid
flowchart LR
  subgraph Isolated network 192.168.56.0/24
    K["Kali host .1<br>Splunk + data script"]
    M["Metasploitable 2 .20"]
  end
  M -- syslog --> K
```
Metasploitable 2 is deliberately vulnerable: keep it on an isolated network, never bridged.

## Run it
1. In Splunk, create an index named `artex`.
2. Generate the events: `python3 scripts/make_events.py`
3. Upload `artex_events.log` once (Add Data > Upload), sourcetype `artex:sim`, index `artex`.
4. Check: `index=artex sourcetype=artex:sim | stats count` (last 24 hours) should return 31.
5. Run each search in `detections/`.
6. Create a new dashboard, open the source editor and paste `dashboard/artex_dashboard.xml`.

To collect real syslog from Metasploitable (optional), add a UDP 514 input in Splunk, add `*.* @192.168.56.1` to `/etc/syslog.conf`, and run `sudo /etc/init.d/sysklogd restart`.

## Documents
- [Project scope](docs/scope.md)
- [Detections explained](docs/detections.md)
- [Incident response playbook](docs/playbook.md)
- [Testing and limitations](docs/testing.md)
- [Risk register](grc/risk_register.csv) and [control mapping](grc/control_mapping.csv)

## Background
Microsoft Security Blog (6 Nov 2026) on ARTEX abuse, and CrowdStrike's blog on the VAPOR PANDA ARTEX campaign.
