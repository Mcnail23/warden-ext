# 🛡️ warden-ext

A terminal-native **Static Software Supply Chain Threat Analyzer** engineered in pure Python to audit developer environments for malicious, compromised, or high-risk IDE extensions.

`warden-ext` parses installation trees to evaluate structural configurations, compute Shannon entropy metrics, and detect packed code or data-exfiltration mechanics without executing the untrusted payloads.

---

## ⚙️ Static Engine Analysis Matrix

* **Heuristic Permission Auditing:** Dissects structural metadata (`package.json`) to catch anomalies and aggressive pipeline run declarations.
* **Heuristic Match Framework:** Utilizes optimized regex evaluation matrices targeting high-risk operations (`eval`, `atob`, data extraction, leaked authentication hashes).
* **Shannon Entropy Verification:** Calculates character-frequency ratios to detect packed or dynamically encrypted obfuscated scripts.
* **Zero Overhead Stack:** Operates entirely inside native standard runtime libraries (`os`, `json`, `re`, `math`).

---

## 🚀 Execution Guide

### 1. Configure System Permissions
```bash
chmod +x warden_ext.py 

#2. Run Extension Audits
./warden_ext.py /path/to/target-extension-directory

#📊 Telemetry Output Map
╔══════════════════════════════════════════════════════════════════════════════════════╗
║  WARDEN-EXT v1.0 // STATIC SOFTWARE SUPPLY CHAIN THREAT ANALYZER              ║
╚══════════════════════════════════════════════════════════════════════════════════════╝
[*] Processing structural manifest metadata (package.json)...
[*] Parsing static application logic files...

│ RISK TELEMETRY INDICATOR FIELD                                                       │
├──────────────────────────────────────────────────────────────────────────────────────┤
│ [exfil.js] Match found: Base64_Obfuscation                                           │
│ [exfil.js] Match found: Dynamic_Execution                                            │
└──────────────────────────────────────────────────────────────────────────────────────┘
[+] Audit complete. Flagged 2 warning signatures.


## This Tool is developed by Sudais Ahmad Durani for Educational purpose 

