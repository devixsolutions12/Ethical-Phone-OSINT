import requests
import sys
import os
import time

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def print_banner():
    banner = """\033[1;36m
    ███████╗████████╗██╗  ██╗██╗ ██████╗ █████╗ ██╗     
    ██╔════╝╚══██╔══╝██║  ██║██║██╔════╝██╔══██╗██║     
    █████╗     ██║   ███████║██║██║     ███████║██║     
    ██╔══╝     ██║   ██╔══██║██║██║     ██╔══██║██║     
    ███████╗   ██║   ██║  ██║██║╚██████╗██║  ██║███████╗
    ╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝ ╚═════╝╚═╝  ╚═╝╚══════╝
                                                        
     ██████╗ ██████╗ ██████╗ ███╗   ██╗ ██████╗ ███████╗
    ██╔════╝██╔═══██╗██╔══██╗████╗  ██║██╔═══██╗╚══███╔╝
    ██║     ██║   ██║██║  ██║██╔██╗ ██║██║   ██║  ███╔╝ 
    ██║     ██║   ██║██║  ██║██║╚██╗██║██║   ██║ ███╔╝  
    ╚██████╗╚██████╔╝██████╔╝██║ ╚████║╚██████╔╝███████╗
     ╚═════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝ ╚═════╝ ╚══════╝
\033[0m"""
    print(banner)
    print("\033[1;90m" + "═" * 65 + "\033[0m")
    print("\033[1;37m" + "           PHONE NUMBER INTEL \033[1;31m[\033[1;32mETHICAL CODNOZ\033[1;31m]" + "\033[0m")
    print("\033[1;37m" + "               [ Educational Purposes Only ]" + "\033[0m")
    print("\033[1;90m" + "═" * 65 + "\033[0m\n")

def fetch_data(number):
    url = f"https://sher-osint-india-num-info.vercel.app/api?number={number}"
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"HTTP {response.status_code}"}
    except Exception as e:
        return {"error": str(e)}

def display_info(data):
    if "error" in data:
        print(f"\n\033[1;31m[!] Error retrieving data: {data['error']}\033[0m")
        return
    
    if "status" in data and data["status"] is False:
        print(f"\n\033[1;31m[!] {data.get('message', 'No info found')}\033[0m")
        return

    print("\n\033[1;32m[+] TARGET ACQUIRED. PARSING INTEL...\033[0m\n")
    print("\033[1;36m┌" + "─" * 63 + "┐\033[0m")
    
    def parse_dict(d, indent=0):
        for key, val in d.items():
            if key == "status":
                continue
            
            clean_key = str(key).replace("_", " ").title()
            
            if isinstance(val, dict):
                print("\033[1;36m│\033[0m" + " " * indent + f" \033[1;33m[{clean_key}]\033[0m".ljust(72 - indent) + "\033[1;36m│\033[0m")
                parse_dict(val, indent + 2)
            elif isinstance(val, list):
                print("\033[1;36m│\033[0m" + " " * indent + f" \033[1;33m[{clean_key}]\033[0m".ljust(72 - indent) + "\033[1;36m│\033[0m")
                for item in val:
                    if isinstance(item, dict):
                        parse_dict(item, indent + 2)
                    else:
                        print("\033[1;36m│\033[0m" + " " * indent + f"   \033[1;90m-\033[0m \033[1;37m{item}\033[0m".ljust(72 - indent) + "\033[1;36m│\033[0m")
            else:
                if not str(val).strip():
                    val = "N/A"
                row = f" \033[1;90m>\033[0m \033[1;37m{clean_key:<20}:\033[0m \033[1;32m{val}\033[0m"
                visible_len = len(f" > {clean_key:<20}: {val}")
                padding = max(0, 61 - indent - visible_len)
                print("\033[1;36m│\033[0m" + " " * indent + row + " " * padding + " \033[1;36m│\033[0m")

    parse_dict(data)
    print("\033[1;36m└" + "─" * 63 + "┘\033[0m")

def main():
    clear_screen()
    print_banner()
    
    number = input("\033[1;33m[?] Enter Target Number (e.g. 919876543210): \033[0m").strip()
    
    if not number.isdigit():
        print("\n\033[1;31m[!] Invalid format. Digits only.\033[0m")
        sys.exit(1)
        
    print(f"\n\033[1;90m[*] Executing OSINT query for {number}...\033[0m")
    
    # Loading animation for the video aesthetic
    animation = ["[■□□□□□□□□□]", "[■■□□□□□□□□]", "[■■■□□□□□□□]", "[■■■■□□□□□□]", "[■■■■■□□□□□]", "[■■■■■■□□□□]", "[■■■■■■■□□□]", "[■■■■■■■■□□]", "[■■■■■■■■■□]", "[■■■■■■■■■■]"]
    for i in range(len(animation)):
        time.sleep(0.08)
        sys.stdout.write("\r\033[1;34m" + animation[i] + " Intercepting routing data...\033[0m")
        sys.stdout.flush()
    print()

    data = fetch_data(number)
    display_info(data)
    
    print("\n\033[1;90m[*] Operation completed.\033[0m")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\033[1;31m[!] Operation cancelled by user.\033[0m")
        sys.exit(0)
