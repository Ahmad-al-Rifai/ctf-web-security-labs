<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=00ff00&height=220&section=header&text=CTF%20Web%20Security%20Labs&fontSize=60&animation=fadeIn&fontAlignY=35&desc=Recon%20.%20Exploit%20.%20Patch&descAlignY=55&descAlign=50&fontColor=0d1117" width="100%" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Standard](https://img.shields.io/badge/Standard-OWASP_Top_10-00ff00?style=for-the-badge&logo=owasp&logoColor=black)
![Type](https://img.shields.io/badge/Type-Research_Lab-red?style=for-the-badge&logo=hack-the-box&logoColor=white)

<br/>

**A comprehensive lab environment for auditing web applications, analyzing vulnerabilities, and automating security reconnaissance.**
<br/>
_Documenting the journey from CTF challenges to real-world defense._

[📂 Browse Labs](#-the-lab-modules) · [🛡️ View Checklists](#-defense-protocols)

</div>

---

> [!CAUTION]
> **⚠️ ETHICAL USE ONLY**
>
> These scripts and labs are designed for **Educational Purposes** (e.g., CTFs, Bug Bounties, Localhost). Targeting systems without permission is illegal.

---

## 🎯 Lab Objectives

This repository acts as my personal **DevSecOps Playground**. It is not just a collection of scripts, but a structured environment where I:

1.  **Deconstruct** vulnerabilities (SQLi, XSS, Misconfigurations).
2.  **Automate** detection using custom Python tooling.
3.  **Remediate** flaws by writing secure patches (Defense-in-Depth).

---

## 🧪 The Lab Modules

A collection of focused Python utilities designed for the Reconnaissance and Analysis phases.

### 1. 🌐 Web Recon (`/web-recon`)
Scripts to analyze the target's surface area.

| Tool File | Description | Tech Stack |
| :--- | :--- | :--- |
| `header_scan.py` | **Header Auditor.** Checks response headers for missing security links (CSP, HSTS, X-Frame). | `requests` |
| `sub_fuzz.py` | **Subdomain Enumerator.** Simple DNS fuzzer to find hidden staging environments. | `dns` |

### 2. 🛡️ Infrastructure (`/infra-audits`)
Tools to inspect lower-level network exposure.

| Tool File | Description | Tech Stack |
| :--- | :--- | :--- |
| `port_scanner.py` | **Threaded Scanner.** Multi-threaded TCP scanner to find exposed admin panels or databases. | `socket` |
| `log_parser.py` | **Access Log Analyzer.** Detects potential brute-force attempts in server logs. | `regex` |

### 3. 🔐 Cryptography (`/crypto-labs`)
Experiments in breaking weak encryption.

| Tool File | Description | Tech Stack |
| :--- | :--- | :--- |
| `xor_tool.py` | **XOR Breaker.** Bruteforces single-byte XOR obfuscation commonly used in CTFs. | `bitwise` |
| `entropy.py` | **Entropy Check.** Detects packed executables or high-randomness data blobs. | `math` |

---

## 💻 Code Experiment: Header Analysis

A concise script that acts as a "Health Check" for any URL, flagging missing security headers immediately.

```python
# web-recon/header_scan.py
import requests

REQUIRED_HEADERS = {
    'X-Frame-Options': 'Prevents Clickjacking',
    'Strict-Transport-Security': 'Enforces HTTPS (HSTS)',
    'Content-Security-Policy': 'Mitigates XSS',
    'X-Content-Type-Options': 'Prevents MIME Sniffing'
}

def scan_headers(url):
    print(f"[*] Auditing: {url}")
    try:
        response = requests.get(url, timeout=3)
        headers = response.headers
        
        score = 0
        for header, purpose in REQUIRED_HEADERS.items():
            if header in headers:
                print(f"✅ [PASS] {header}")
                score += 1
            else:
                print(f"❌ [FAIL] Missing {header} ({purpose})")
        
        print(f"\nSecurity Score: {score}/{len(REQUIRED_HEADERS)}")
        
    except Exception as e:
        print(f"[!] Error: {e}")

# Usage: scan_headers("http://localhost:8000")
