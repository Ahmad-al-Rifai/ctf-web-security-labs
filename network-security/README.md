<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0d1117&height=220&section=header&text=Cyber%20Field%20Notes&fontSize=70&animation=fadeIn&fontAlignY=35&desc=Research%20.%20Automate%20.%20Defend&descAlignY=55&descAlign=50&fontColor=39ff14" width="100%" />

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Security](https://img.shields.io/badge/Focus-Network_Ops-39ff14?style=for-the-badge&logo=kalilinux&logoColor=black)
![Type](https://img.shields.io/badge/Type-Research_Lab-ff0000?style=for-the-badge&logo=read-the-docs&logoColor=white)

<br/>

**A living compendium of security concepts, custom automation scripts, and CTF analyses.**
<br/>
_Documenting the journey from theory to tool development._

<br/>

[![](https://img.shields.io/badge/📂_Explore-Network_Tools-39ff14?style=flat-square)](./network-security)
[![](https://img.shields.io/badge/📂_Read-CTF_Writeups-39ff14?style=flat-square)](./ctf-writeups)

</div>

---

> [!WARNING]
> **⚠️ DISCLAIMER: Educational Use Only**
>
> All scripts and information in this repository are designed for controlled, authorized environments (e.g., local home labs, legal CTF platforms). Usage against unauthorized targets is strictly prohibited and illegal. **Always obtain permission before scanning any network.**

---

## 🎯 Mission Protocol

In cybersecurity, "using tools" is not enough. You must understand the underlying mechanics. This repository serves as my **Digital Lab**, deconstructing security concepts through Python implementation.

### Core Objectives:
* 📡 **Network Protocol Analysis:** Understanding TCP/IP headers via raw socket programming.
* 🤖 **Automation:** Replacing manual reconnaissance tasks with custom Python scripts.
* 🔐 **Cryptography:** Implementing and breaking weak ciphers to understand entropy.

---

## 🛠️ The Toolkit (Intel & Scripts)

*Click the headers below to expand the tool details.*

<details>
<summary><h3>📡 Network Watcher (`/network-security`)</h3></summary>
<br/>
A collection of scripts utilizing <b>Scapy</b> for passive and active traffic analysis.

| Tool File | Description | Status |
| :--- | :--- | :--- |
| `arp_watcher.py` | **Passive Monitor.** Listens for ARP packets and flags new MAC addresses on the LAN. (Basic IDS). | ✅ Active |
| `port_scanner.py` | **TCP Connect Scanner.** A threaded scanner built from scratch to understand the 3-Way Handshake. | 🔄 In Dev |
</details>

<details>
<summary><h3>🔓 Crypto Breaker (`/cryptography`)</h3></summary>
<br/>
Tools for analyzing and breaking classic or weak encryption implementations.

| Tool File | Description | Status |
| :--- | :--- | :--- |
| `xor_tool.py` | **XOR Bruteforcer.** Utility to break single-byte XOR keys commonly used in malware obfuscation. | ✅ Active |
| `entropy_check.py` | **File Analyzer.** Calculates Shannon entropy to detect packed executables or encrypted data blobs. | ✅ Active |
</details>

---

## 💻 Code Focus: Passive Reconnaissance

Unlike active scanners (like Nmap) that generate noise, this script uses **Scapy** to listen silently to broadcast traffic on the local network.

```python
# network-security/arp_watcher.py
from scapy.all import sniff, ARP

known_macs = set()

def packet_callback(packet):
    # Filter only for Address Resolution Protocol (ARP)
    if packet.haslayer(ARP):
        mac = packet[ARP].hwsrc
        ip = packet[ARP].psrc
        
        if mac not in known_macs:
            print(f"[!] NEW DEVICE DETECTED: IP: {ip} -> MAC: {mac}")
            known_macs.add(mac)

# Start sniffing quietly (store=0 saves RAM)
print("[*] Silent ARP Monitor Active...")
sniff(store=0, prn=packet_callback, filter="arp")
