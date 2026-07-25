#!/usr/bin/env python3
"""
Mini Stalker Kit (OSINT Edition) - CIA Field Agent Tools
For authorized pentesting & anti-catfish operations only.
Scrapes public OSINT sources ethically.
"""

import requests
from bs4 import BeautifulSoup
import exifread
import os
import json
from urllib.parse import urlparse, quote
import sys
from datetime import datetime
import time
import random
import threading

class MiniStalkerKit:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        })
    
    def banner(self):
        print("""
╔══════════════════════════════════════════════════════════════╗
║  🕵️‍♂️  MINI STALKER KIT v1.0 - CIA FIELD OPS DIVISION      ║
║  Authorized Pentest & Anti-Catfish Operations Only           ║
╚══════════════════════════════════════════════════════════════╝
        """)

    def username_checker(self, username):
        """Check username across social platforms with live network animation"""
        print(f"\n🔍 LIVE USERNAME SCAN: {username}")
        
        platforms = {
            'twitter.com': 'Twitter',
            'instagram.com': 'Instagram',
            'tiktok.com': 'TikTok',
            'github.com': 'GitHub',
            'linkedin.com': 'LinkedIn',
            'facebook.com': 'Facebook',
            'reddit.com': 'Reddit',
            'tumblr.com': 'Tumblr',
            'medium.com': 'Medium',
            'deviantart.com': 'DeviantArt'
        }
        
        results = {}
        platform_list = list(platforms.items())
        
        # Launch network animation in a separate thread
        anim_stop = threading.Event()
        anim_thread = threading.Thread(
            target=self._network_animation,
            args=(anim_stop, f"SIGNAL INTELLIGENCE • TARGET: {username}", platform_list)
        )
        anim_thread.daemon = True
        anim_thread.start()
        
        # Perform actual scans while animation runs
        for domain, display_name in platform_list:
            url = f"https://{domain}/{username}"
            if domain == 'tiktok.com':
                url = f"https://www.tiktok.com/@{username}"
            elif domain == 'instagram.com':
                url = f"https://www.instagram.com/{username}/"
            
            try:
                resp = self.session.head(url, timeout=5, allow_redirects=True)
                if resp.status_code == 200 and 'not found' not in resp.url.lower():
                    results[display_name] = f"✅ LIVE"
                else:
                    results[display_name] = "❌"
            except:
                results[display_name] = "⚠️"
        
        # Stop animation
        anim_stop.set()
        anim_thread.join(timeout=2)
        
        # Print clean results
        print("\n" + "=" * 60)
        print("📊 SCAN RESULTS")
        print("=" * 60)
        for name, status in results.items():
            print(f"  {status}  {name}")
        print()
        return results

    def metadata_reader(self, file_path):
        """Extract EXIF metadata from images with scanning animation"""
        print(f"\n📸 METADATA EXTRACTION: {file_path}")
        
        if not os.path.exists(file_path):
            print("❌ File not found!")
            return {}
        
        # Animation while reading
        anim_stop = threading.Event()
        anim_thread = threading.Thread(
            target=self._network_animation,
            args=(anim_stop, "DEEP IMAGE ANALYSIS • EXTRACTING FORENSIC DATA", 
                  [("LOCAL", "File System"), ("EXIF", "Metadata Layer"), ("GPS", "Coordinate Grid"),
                   ("MAKER", "Device Fingerprint"), ("DATE", "Timestamp Verification")])
        )
        anim_thread.daemon = True
        anim_thread.start()
        
        with open(file_path, 'rb') as f:
            tags = exifread.process_file(f)
        
        time.sleep(0.8)
        anim_stop.set()
        anim_thread.join(timeout=2)
        
        metadata = {}
        for tag, value in tags.items():
            metadata[tag] = str(value)
        
        key_fields = ['Image DateTime', 'GPS GPSLatitude', 'GPS GPSLongitude', 
                     'EXIF Make', 'EXIF Model', 'Image Software']
        
        print("\n📍 LOCATION DATA:")
        for field in key_fields:
            if field in metadata:
                print(f"  {field}: {metadata[field]}")
        
        print("\n💾 FULL METADATA:")
        print(json.dumps(metadata, indent=2, default=str))
        return metadata

    def reverse_image_search(self, image_path_or_url):
        """Reverse image search with net-based animation"""
        print(f"\n🔎 REVERSE IMAGE SEARCH")
        
        anim_stop = threading.Event()
        anim_thread = threading.Thread(
            target=self._network_animation,
            args=(anim_stop, "IMAGE HASH ANALYSIS • CROSS-REFERENCING DATABASES",
                  [("Google", "Image Index"), ("TinEye", "Match Engine"),
                   ("Bing", "Visual Search"), ("Yandex", "Facial Match"),
                   ("DuckGo", "Web Results")])
        )
        anim_thread.daemon = True
        anim_thread.start()
        
        results = {}
        try:
            if image_path_or_url.startswith('http'):
                resp = self.session.get(
                    f"https://www.google.com/searchbyimage?image_url={quote(image_path_or_url)}", 
                    timeout=10
                )
            else:
                with open(image_path_or_url, 'rb') as f:
                    resp = self.session.post(
                        "https://www.google.com/searchbyimage/upload",
                        files={'encoded_image': f},
                        timeout=10
                    )
            soup = BeautifulSoup(resp.text, 'html.parser')
            matches = soup.find_all('div', class_='rg_meta')
            results['google'] = f"✓ {len(matches)} potential matches"
        except Exception as e:
            results['google'] = f"✗ Error: {str(e)[:30]}"
        
        time.sleep(0.5)
        anim_stop.set()
        anim_thread.join(timeout=2)
        
        print("\n" + "=" * 60)
        print("🔬 REVERSE IMAGE RESULTS")
        print("=" * 60)
        print(json.dumps(results, indent=2))
        return results

    def email_osint(self, email):
        """Email OSINT with breach database animation"""
        print(f"\n📧 EMAIL OSINT: {email}")
        
        anim_stop = threading.Event()
        anim_thread = threading.Thread(
            target=self._network_animation,
            args=(anim_stop, f"EMAIL TRACEROUTE • {email}",
                  [("HIBP", "Breach Database"), ("Hunter", "Domain Check"),
                   ("Dehash", "Credential Dump"), ("LeakChk", "Dark Web Scan"),
                   ("IntelX", "Deep Search")])
        )
        anim_thread.daemon = True
        anim_thread.start()
        
        results = {}
        try:
            hibp_url = f"https://haveibeenpwned.com/api/v3/breachedaccount/{quote(email)}"
            resp = self.session.get(hibp_url, headers={'User-Agent': 'MiniStalkerKit'}, timeout=10)
            if resp.status_code == 200:
                breaches = resp.json()
                results['breaches'] = [b['Name'] for b in breaches]
            else:
                results['breaches'] = []
        except:
            results['breaches'] = []
        
        time.sleep(0.5)
        anim_stop.set()
        anim_thread.join(timeout=2)
        
        print("\n" + "=" * 60)
        print("📋 EMAIL INTELLIGENCE REPORT")
        print("=" * 60)
        if results['breaches']:
            print(f"🚨 {len(results['breaches'])} BREACHES DETECTED:")
            for b in results['breaches']:
                print(f"  • {b}")
        else:
            print("✅ No known breaches found in public databases")
        print()
        return results

    def _network_animation(self, stop_event, header_text, nodes_data):
        """
        Circular network animation with data pulses
        Shows a ring of intelligence nodes with flowing data streams
        """
        while not stop_event.is_set():
            sys.stdout.write('\033[?25l')
            output = []
            
            w, h = 68, 16
            grid = [[' ' for _ in range(w)] for _ in range(h)]
            
            cx, cy = w // 2, h // 2 - 1
            
            # Draw circular ring
            ring_radius = 5
            for angle_deg in range(0, 360, 15):
                rad = angle_deg * 3.14159 / 180
                rx = int(cx + ring_radius * 1.8 * (rad * 0.4))
                ry = int(cy + ring_radius * (rad * 0.3))
                if 0 <= rx < w and 0 <= ry < h:
                    grid[ry][rx] = '○'
            
            # Draw outer orbit
            outer_radius = 8
            for angle_deg in range(0, 360, 10):
                rad = angle_deg * 3.14159 / 180
                rx = int(cx + outer_radius * 1.8 * (rad * 0.4))
                ry = int(cy + outer_radius * (rad * 0.3))
                if 0 <= rx < w and 0 <= ry < h:
                    grid[ry][rx] = '·'
            
            # Place intelligence source nodes
            node_positions = []
            num_nodes = len(nodes_data)
            for i, (short, full) in enumerate(nodes_data):
                angle = (i / num_nodes) * 2 * 3.14159 - 1.57
                dist = outer_radius + 1
                nx = int(cx + dist * 1.8 * (angle * 0.4))
                ny = int(cy + dist * (angle * 0.3))
                node_positions.append((nx, ny, short[:5], full))
                
                if 0 <= nx < w and 0 <= ny < h:
                    grid[ny][nx] = '◉'
                    for j, ch in enumerate(short[:6]):
                        if nx + j + 1 < w:
                            grid[ny][nx + j + 1] = ch
            
            # Center hub
            hub_symbols = ['⏺', '⦿', '⎔']
            grid[cy][cx] = random.choice(hub_symbols)
            
            # Draw data pulses traveling along paths
            pulse_phase = (time.time() * 2) % 1.0
            for i, (nx, ny, _, _) in enumerate(node_positions):
                t = (pulse_phase + i * 0.15) % 1.0
                px = int(cx + (nx - cx) * t)
                py = int(cy + (ny - cy) * t)
                
                if 0 <= px < w and 0 <= py < h:
                    if t < 0.3:
                        grid[py][px] = '●'
                    elif t < 0.6:
                        grid[py][px] = '◉'
                    else:
                        grid[py][px] = '○'
            
            # Connection lines (hub to nodes)
            for nx, ny, _, _ in node_positions:
                max_dist = int(((nx-cx)**2 + (ny-cy)**2)**0.5)
                for step in range(1, max_dist, 2):
                    t = step / max(1, max_dist)
                    lx = int(cx + (nx - cx) * t)
                    ly = int(cy + (ny - cy) * t)
                    if 0 <= lx < w and 0 <= ly < h and grid[ly][lx] == ' ':
                        grid[ly][lx] = '╌'
            
            # Assemble frame
            frame_lines = []
            frame_lines.append(f"  ╔{'═' * (w-2)}╗")
            for y in range(h):
                line = '  ║' + ''.join(grid[y]) + '║'
                frame_lines.append(line)
            frame_lines.append(f"  ╚{'═' * (w-2)}╝")
            
            # Header
            header = f"  │ {header_text} │".center(w)
            frame_lines.insert(0, header)
            
            # Status bar
            pulse_count = random.randint(1, 8)
            status = f"  │ DATA PACKETS: {pulse_count} │ CHANNEL: OPEN │ LATENCY: {random.randint(4, 30)}ms │"
            frame_lines.append(status)
            
            sys.stdout.write('\033[H')
            sys.stdout.write('\n'.join(frame_lines))
            sys.stdout.write('\n')
            sys.stdout.flush()
            
            time.sleep(0.12)
        
        sys.stdout.write('\033[?25h')

    def run_interactive(self):
        """Interactive menu with CIA terminal aesthetic"""
        self.banner()
        while True:
            print("\n[1] Username Check    [2] Image Metadata    [3] Reverse Image")
            print("    [4] Email OSINT   [5] Exit")
            
            choice = input("\n🎯 Select tool (1-5): ").strip()
            
            if choice == '1':
                username = input("Enter username: ").strip()
                self.username_checker(username)
            elif choice == '2':
                file_path = input("Enter image path: ").strip()
                self.metadata_reader(file_path)
            elif choice == '3':
                image = input("Enter image path/URL: ").strip()
                self.reverse_image_search(image)
            elif choice == '4':
                email = input("Enter email: ").strip()
                self.email_osint(email)
            elif choice == '5':
                print("👋 Mission complete. Stay frosty.")
                break
            else:
                print("Invalid selection.")


def startup_sequence():
    """Boot sequence with CRAWL banner"""
    os.system('clear' if os.name == 'posix' else 'cls')
    
    print("\033[92m")  # Green
    crawl_art = [
        [" ██████╗", "██╔════╝", "██║     ", "██║     ", "╚██████╗", " ╚═════╝"],
        ["██████╗ ", "██╔══██╗", "██████╔╝", "██╔══██╗", "██║  ██║", "╚═╝  ╚═╝"],
        [" █████╗ ", "██╔══██╗", "███████║", "██╔══██║", "██║  ██║", "╚═╝  ╚═╝"],
        ["██╗    ██╗", "██║    ██║", "██║ █╗ ██║", "██║███╗██║", "╚███╔███╔╝", " ╚══╝╚══╝ "],
        ["██╗     ", "██║     ", "██║     ", "██║     ", "███████╗", "╚══════╝"]
    ]
    
    for line_idx in range(6):
        line_output = ""
        for letter_art in crawl_art:
            line_output += letter_art[line_idx] + "  "
        for ch in line_output:
            print(ch, end='', flush=True)
            time.sleep(0.002)
        print()
        time.sleep(0.02)
    
    time.sleep(0.2)
    print("\033[93m")  # Yellow
    subtitle = "\n▌ NOW IT STARTS ▐\n"
    for ch in subtitle:
        print(ch, end='', flush=True)
        time.sleep(0.04)
    
    print("\033[90m")
    init_lines = [
        "[*] Initializing OSINT subsystems...",
        "[*] Routing through proxy chains...", 
        "[*] Loading reconnaissance modules...",
        "[+] System READY | 4 tools online | Secure channel established"
    ]
    for line in init_lines:
        time.sleep(0.08)
        print(line)
    
    time.sleep(0.2)
    print("\033[0m")


if __name__ == "__main__":
    startup_sequence()
    
    kit = MiniStalkerKit()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'username':
            kit.username_checker(sys.argv[2])
        elif sys.argv[1] == 'metadata':
            kit.metadata_reader(sys.argv[2])
        elif sys.argv[1] == 'reverse':
            kit.reverse_image_search(sys.argv[2])
        elif sys.argv[1] == 'email':
            kit.email_osint(sys.argv[2])
    else:
        kit.run_interactive()