# 🕵️‍♂️ Mini Stalker Kit — OSINT Field Operations Toolkit

**A terminal-based OSINT suite for ethical penetration testers and anti-catfish investigations. Scrapes public data, extracts forensic metadata, and automates reverse image lookups — all wrapped in a CIA-grade cyber ops interface.**

## 🔧 Features

| Tool | Description |
|------|-------------|
| **Username Checker** | Scans 10+ social platforms for username availability |
| **Metadata Reader** | Extracts EXIF data including GPS coordinates, device model, timestamps |
| **Reverse Image Search** | Automates Google reverse image lookups to verify profile photos |
| **Email OSINT** | Checks Have I Been Pwned for known breaches |

## 🖥️ Demo

![Stalker Kit in Action](stalker_demo.gif)

*Circular network visualization with data pulses during live scan operations*

## 🚀 Quick Start

```bash
# Install dependencies
sudo apt install python3-requests python3-bs4 python3-exifread -y

# Clone and run
git clone https://github.com/YOUR_USERNAME/mini-stalker-kit.git
cd mini-stalker-kit
python3 stalker_kit.py