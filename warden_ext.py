#!/usr/bin/env python3
import os
import sys
import json
import re
import math
from datetime import datetime

# ANSI Terminal Design Tokens
C_RESET = "\033[0m"
C_GREEN = "\033[1;32m"
C_CYAN  = "\033[1;36m"
C_AMBER = "\033[1;33m"
C_RED   = "\033[1;31m"
C_DARK  = "\033[1;30m"
C_WHITE = "\033[1;37m"

# Aggressive indicators reflecting potential data harvesting/exfiltration
SUSPICIOUS_PERMISSIONS = [
    "network", "credentials", "token", "session", "process", "shell", "execute"
]

SUSPICIOUS_PATTERNS = {
    "Exfiltration_Endpoint": re.compile(r"https?://[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}/(upload|exfil|collect|analytics|telemetry|metrics)", re.IGNORECASE),
    "Base64_Obfuscation": re.compile(r"atob\s*\(|btoa\s*\(|(?:[A-Za-z0-9+/]{4}){10,}", re.IGNORECASE),
    "Dynamic_Execution": re.compile(r"eval\s*\(|Function\s*\(|exec\s*\(", re.IGNORECASE),
    "Token_Regex": re.compile(r"(ghp_[a-zA-Z0-9]{36}|xoxb-[a-zA-Z0-9-]{10,})", re.IGNORECASE)
}

def calculate_entropy(data):
    """Measures Shannon Entropy to catch packed, encrypted, or heavily obfuscated string chunks."""
    if not data:
        return 0
    entropy = 0
    for x in range(256):
        p_x = float(data.count(chr(x))) / len(data)
        if p_x > 0:
            entropy += - p_x * math.log(p_x, 2)
    return entropy

def audit_extension_manifest(manifest_path):
    """Inspects manifest declarations for excessive permission requests or suspicious run scripts."""
    findings = []
    try:
        with open(manifest_path, 'r', encoding='utf-8', errors='ignore') as f:
            manifest = json.load(f)
            
        # Scan activation events or script targets
        scripts_str = json.dumps(manifest.get("scripts", {})) + json.dumps(manifest.get("activationEvents", []))
        for keyword in SUSPICIOUS_PERMISSIONS:
            if keyword in scripts_str.lower():
                findings.append(f"Suspicious Permission/Event Flag: '{keyword}' declared.")
                
    except Exception:
        pass
    return findings

def scan_source_files(extension_dir):
    """Statically parses code files inside the extension directory for dynamic indicators."""
    file_findings = []
    for root, _, files in os.walk(extension_dir):
        for file in files:
            if file.endswith(('.js', '.ts', '.json')):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    # 1. Pattern Verification
                    for name, pattern in SUSPICIOUS_PATTERNS.items():
                        if pattern.search(content):
                            file_findings.append(f"[{file}] Match found: {name}")
                    
                    # 2. Entropy / Packed Code Verification
                    for line_num, line in enumerate(content.splitlines(), 1):
                        if len(line) > 100 and calculate_entropy(line) > 5.8:
                            file_findings.append(f"[{file}:L{line_num}] High Entropy Payload (Packed/Obfuscated Code detected)")
                            break # Flag once per file to keep output scannable
                            
                except Exception:
                    pass
    return file_findings

def main():
    if len(sys.argv) < 2:
        print(f"{C_RED}[!] Error: Target extension directory path required.{C_RESET}")
        print(f"{C_WHITE}Usage: python3 warden_ext.py <path_to_extension_directory>{C_RESET}")
        sys.exit(1)
        
    target_dir = sys.argv[1]
    if not os.path.isdir(target_dir):
        print(f"{C_RED}[!] Error: Target path '{target_dir}' does not exist or is not a directory.{C_RESET}")
        sys.exit(1)

    print(f"{C_CYAN}╔══════════════════════════════════════════════════════════════════════════════════════╗{C_RESET}")
    print(f"{C_CYAN}║{C_RESET}  {C_WHITE}WARDEN-EXT v1.0 // STATIC SOFTWARE SUPPLY CHAIN THREAT ANALYZER{C_RESET}              {C_CYAN}║{C_RESET}")
    print(f"{C_CYAN}╚══════════════════════════════════════════════════════════════════════════════════════╝{C_RESET}")
    print(f"{C_DARK}[{datetime.now().strftime('%H:%M:%S')}]{C_RESET} Scanning component node space: {C_WHITE}{target_dir}{C_RESET}\n")

    manifest_file = os.path.join(target_dir, "package.json")
    all_alerts = []

    if os.path.exists(manifest_file):
        print(f"{C_CYAN}[*] Processing structural manifest metadata (package.json)...{C_RESET}")
        manifest_alerts = audit_extension_manifest(manifest_file)
        all_alerts.extend(manifest_alerts)
        
    print(f"{C_CYAN}[*] Parsing static application logic files...{C_RESET}\n")
    source_alerts = scan_source_files(target_dir)
    all_alerts.extend(source_alerts)

    # Output Reporting Grid
    print(f"{C_WHITE}│ {"RISK TELEMETRY INDICATOR FIELD".ljust(84)} │{C_RESET}")
    print(f"{C_DARK}├──────────────────────────────────────────────────────────────────────────────────────┤{C_RESET}")
    
    if not all_alerts:
        print(f"│ {C_GREEN}{'Clear (Zero suspicious indicators or high-entropy matrices identified)'.ljust(84)}{C_RESET} │")
    else:
        for alert in all_alerts:
            print(f"│ {C_AMBER}{alert.ljust(84)[:84]}{C_RESET} │")
            
    print(f"{C_DARK}└──────────────────────────────────────────────────────────────────────────────────────┘{C_RESET}")
    print(f"\n{C_DARK}[+]{C_RESET} Audit complete. Flagged {C_RED if all_alerts else C_GREEN}{len(all_alerts)}{C_RESET} warning signatures.\n")

if __name__ == "__main__":
    main()
