#!/usr/bin/env python3
"""
Cyber Field Notes: ARP Watcher
------------------------------
A passive monitor that listens for ARP packets and flags any new 
MAC addresses appearing on the local network.

Author: [Your Name/Handle]
Project: Cyber Field Notes
Disclaimer: Educational purposes only.
"""

import sys
import signal
from scapy.all import sniff, ARP, conf

# --- Configuration ---
INTERFACE = conf.iface  # Automatically detects default interface
# You could hardcode this if needed, e.g., "eth0" or "wlan0"

# Set to store unique MAC addresses found during this session
known_macs = set()

def signal_handler(sig, frame):
    """
    Handle Ctrl+C gracefully.
    """
    print(f"\n[+] Stopping ARP Watcher.")
    print(f"[+] Total unique devices detected: {len(known_macs)}")
    sys.exit(0)

def packet_callback(packet):
    """
    Callback function executed for every captured packet.
    Checks if the packet is ARP and if the MAC is new.
    """
    if packet.haslayer(ARP):
        # Extract the Source MAC address from the ARP header
        mac = packet[ARP].hwsrc
        
        if mac not in known_macs:
            print(f"[!] New Device Detected: {mac}")
            known_macs.add(mac)
            
            # [Optional Extension]
            # You could write this to a log file here:
            # with open("known_devices.txt", "a") as f:
            #     f.write(f"{mac}\n")

def main():
    # Register the Ctrl+C signal handler
    signal.signal(signal.SIGINT, signal_handler)

    print(f"--- [ Cyber Field Notes: ARP Watcher ] ---")
    print(f"[*] Interface: {INTERFACE}")
    print("[*] Listening for ARP traffic... (Press Ctrl+C to stop)")
    
    # Start sniffing
    # store=False: Don't keep packets in memory (saves RAM)
    # prn: The function to apply to each packet
    # filter: BPF filter to only capture ARP packets
    try:
        sniff(store=False, prn=packet_callback, filter="arp")
    except PermissionError:
        print("\n[X] Error: Permission denied. Please run with sudo.")
        sys.exit(1)

if __name__ == "__main__":
    main()
