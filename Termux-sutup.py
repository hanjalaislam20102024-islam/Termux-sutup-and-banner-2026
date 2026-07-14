#!/usr/bin/env python3
# termux-setup.py – Interactive Termux Setup with Auto Telegram Invite (Updated)
# Version: 2.0 | Last updated: 2026-07-14
# developed by MD HANJALA ISLAM 
import subprocess
import sys
import os
import time
import signal

# -------------------------------------------------------------------
#  Color definitions
# -------------------------------------------------------------------
RED     = '\033[91m'
GREEN   = '\033[92m'
YELLOW  = '\033[93m'
BLUE    = '\033[94m'
MAGENTA = '\033[95m'
CYAN    = '\033[96m'
WHITE   = '\033[97m'
BOLD    = '\033[1m'
RESET   = '\033[0m'

# -------------------------------------------------------------------
#  Signal handler for graceful exit
# -------------------------------------------------------------------
def signal_handler(sig, frame):
    print("\n" + YELLOW + "⏹️  Interrupted by user. Exiting gracefully..." + RESET)
    sys.exit(0)
signal.signal(signal.SIGINT, signal_handler)

# -------------------------------------------------------------------
#  Clean, colorful ASCII Logo (fixed alignment)
# -------------------------------------------------------------------
logo = f"""
{RED}███████{GREEN}███████{YELLOW}██████ {BLUE}███   ███{MAGENTA}██   ██{CYAN}██  ██{RESET}
{RED}╚══██╔══╝{GREEN}██╔════╝{YELLOW}██╔══██{BLUE}██████╗{MAGENTA}██   ██{CYAN}╚██ ██╔╝{RESET}
{RED}   ██║   {GREEN}███████╗ {YELLOW}██████╔╝{BLUE}██╔══██╗{MAGENTA}██   ██{CYAN} ╚███╔╝ {RESET}
{RED}   ██║   {GREEN}██╔════╝  {YELLOW}██╔══██╗{BLUE}██║  ██║{MAGENTA}██   ██{CYAN}  ██╔╝  {RESET}
{RED}   ██║   {GREEN}█████████{YELLOW}██████╔╝{BLUE}██║  ██║{MAGENTA}╚██████╔╝{CYAN} ██║   {RESET}
{RED}   ╚═╝   {GREEN}╚════════╝{YELLOW}╚═════╝ {BLUE}╚═╝  ╚═╝{MAGENTA} ╚═════╝ {CYAN} ╚═╝   {RESET}
                                                                
{RED}   ██╗   ██╗{GREEN}███████╗ {YELLOW}██████╗  {BLUE}███████╗ {MAGENTA}████████╗{CYAN}████████╗{RESET}
{RED}   ██║   ██║{GREEN}██╔════╝ {YELLOW}██╔══██╗ {BLUE}██╔════╝ {MAGENTA}╚══██╔══╝{CYAN}╚══██╔══╝{RESET}
{RED}   ██║   ██║{GREEN}███████╗ {YELLOW}██████╔╝ {BLUE}█████╗   {MAGENTA}   ██║   {CYAN}   ██║   {RESET}
{RED}   ██║   ██║{GREEN}██╔════╝ {YELLOW}██╔══██╗ {BLUE}██╔══╝   {MAGENTA}   ██║   {CYAN}   ██║   {RESET}
{RED}   ╚██████╔╝{GREEN}███████╗ {YELLOW}██████╔╝ {BLUE}███████╗ {MAGENTA}   ██║   {CYAN}   ██║   {RESET}
{RED}    ╚═════╝ {GREEN}╚══════╝ {YELLOW}╚═════╝  {BLUE}╚══════╝ {MAGENTA}   ╚═╝   {CYAN}   ╚═╝   {RESET}
{RED}    -------------------------------------------------------------------------------------------------------------------------------{RESET}

"""

print(logo)
print(BOLD + CYAN + "="*60 + RESET)
print(BOLD + WHITE + "      TERMUX INTERACTIVE SETUP – CHOOSE YOUR TASK" + RESET)
print(CYAN + "="*60 + RESET)
print(BOLD + MAGENTA + "  Version 2.0 (Updated 2026-07-14)" + RESET)

# -------------------------------------------------------------------
#  Telegram Channel Invitations (auto-open both links)
# -------------------------------------------------------------------
def open_link(url):
    """Try to open a URL using termux-open or xdg-open."""
    try:
        subprocess.run(["termux-open", url], check=False)
        return True
    except FileNotFoundError:
        try:
            subprocess.run(["xdg-open", url], check=False)
            return True
        except:
            return False

def show_channels():
    channels = [
        ("📢 404 HACKER COMMUNITY", "https://t.me/addtr32"),
        ("📢 AMJA1W COMMUNITY", "https://t.me/amja1w")
    ]
    print("\n" + BOLD + YELLOW + "🔰  JOIN OUR TELEGRAM CHANNELS  🔰" + RESET)
    for name, url in channels:
        print(MAGENTA + f"  {name}" + RESET)
        print(BLUE + f"   {url}" + RESET)
    print(YELLOW + "🔄 Opening links automatically..." + RESET)
    for _, url in channels:
        if open_link(url):
            print(GREEN + f"✅ Opened: {url}" + RESET)
        else:
            print(RED + f"❌ Could not open {url}. Please copy manually." + RESET)
        time.sleep(1.5)

show_channels()
time.sleep(1)
print("\n" + CYAN + "─"*60 + RESET)

# -------------------------------------------------------------------
#  Helper functions
# -------------------------------------------------------------------
def run_cmd(cmd, critical=False):
    print(f"\n▶ Running: {' '.join(cmd)}")
    try:
        result = subprocess.run(cmd, check=False)
        if result.returncode == 0:
            print(GREEN + "✅ Done" + RESET)
            return True
        else:
            print(YELLOW + f"⚠️  Failed (return code {result.returncode})" + RESET)
            if critical:
                print(RED + "❌ Critical – aborting." + RESET)
                sys.exit(1)
            return False
    except FileNotFoundError:
        print(RED + f"❌ Command not found: {cmd[0]}" + RESET)
        if critical:
            sys.exit(1)
        return False
    except Exception as e:
        print(RED + f"❌ Unexpected error: {e}" + RESET)
        if critical:
            sys.exit(1)
        return False

def install_pkg(pkg):
    return run_cmd(["pkg", "install", pkg, "-y"])

def install_pip(mod):
    return run_cmd(["pip", "install", "--upgrade", mod])

def ensure_git():
    try:
        subprocess.run(["git", "--version"], check=True, capture_output=True)
        return True
    except:
        print(YELLOW + "⚠️  Git is not installed. Installing now..." + RESET)
        return install_pkg("git")

def clone_and_setup(repo_url, friendly_name):
    repo_name = repo_url.split('/')[-1].replace('.git', '')
    print(f"\n{BLUE}📦 Cloning {friendly_name} ({repo_name})...{RESET}")
    if not ensure_git():
        print(RED + "❌ Git installation failed. Cannot clone." + RESET)
        return False
    if not run_cmd(["git", "clone", repo_url]):
        return False
    os.chdir(repo_name)
    if os.path.exists("install.sh"):
        print(YELLOW + "🔧 Found install.sh – running it..." + RESET)
        run_cmd(["bash", "install.sh"])
    elif os.path.exists("setup.sh"):
        print(YELLOW + "🔧 Found setup.sh – running it..." + RESET)
        run_cmd(["bash", "setup.sh"])
    else:
        print(MAGENTA + "ℹ️  No install/setup script found. You can manually run the setup from the README." + RESET)
    os.chdir("..")
    return True

# -------------------------------------------------------------------
#  Menu functions
# -------------------------------------------------------------------
def update_termux():
    print("\n" + CYAN + "🔄 Updating Termux..." + RESET)
    run_cmd(["pkg", "update", "-y"], critical=True)
    run_cmd(["pkg", "upgrade", "-y"], critical=True)
    print(GREEN + "✅ Termux is up to date!" + RESET)

def banner_submenu():
    repos = [
        {"url": "https://github.com/mayTermux/myTermux.git", "name": "myTermux"},
        {"url": "https://github.com/Bhai4You/Termux-Banner.git", "name": "Termux-Banner"},
        {"url": "https://github.com/h4ck3r0/Termux-os.git", "name": "Termux-os"}
    ]
    while True:
        print("\n" + BOLD + CYAN + "╔" + "═"*46 + "╗" + RESET)
        print(BOLD + CYAN + "║" + WHITE + "  BANNER INSTALLATION OPTIONS" + CYAN + "          ║" + RESET)
        print(BOLD + CYAN + "╠" + "═"*46 + "╣" + RESET)
        for idx, repo in enumerate(repos, start=1):
            print(BOLD + CYAN + "║" + GREEN + f"  {idx}) {repo['name']}" + CYAN + " "*(36-len(repo['name'])) + "║" + RESET)
        print(BOLD + CYAN + "║" + YELLOW + f"  {len(repos)+1}) Install All" + CYAN + "                ║" + RESET)
        print(BOLD + CYAN + "║" + RED + f"  {len(repos)+2}) Back to Main Menu" + CYAN + "          ║" + RESET)
        print(BOLD + CYAN + "╚" + "═"*46 + "╝" + RESET)
        
        choice = input(GREEN + f"Enter choice [1-{len(repos)+2}]: " + RESET).strip()
        if choice.isdigit():
            choice = int(choice)
            if 1 <= choice <= len(repos):
                repo = repos[choice-1]
                clone_and_setup(repo["url"], repo["name"])
            elif choice == len(repos)+1:
                for repo in repos:
                    clone_and_setup(repo["url"], repo["name"])
            elif choice == len(repos)+2:
                break
            else:
                print(RED + "❌ Invalid choice." + RESET)
        else:
            print(RED + "❌ Please enter a number." + RESET)
        input(GREEN + "\nPress ENTER to continue..." + RESET)

def install_system_packages():
    system_packages = [
        "python", "python-pip", "git", "curl", "wget", "openssh",
        "vim", "nano", "tree", "htop", "clang", "make", "cmake",
        "gcc", "nodejs", "ruby", "php", "perl", "openssl-tool",
        "tar", "zip", "unzip", "nmap", "net-tools", "termux-api",
        "termux-tools"
    ]
    print("\n" + YELLOW + "📦 Installing system packages..." + RESET)
    for pkg in system_packages:
        install_pkg(pkg)

def install_python_modules():
    python_modules = [
        # Basic & Web
        "requests", "urllib3", "certifi", "chardet", "idna",
        "beautifulsoup4", "lxml", "mechanize", "selenium",
        "scrapy", "httpx", "aiohttp", "aiofiles", "trio",
        # Web frameworks
        "flask", "django", "fastapi", "uvicorn",
        # Data science
        "numpy", "scipy", "pandas", "matplotlib", "seaborn",
        "scikit-learn", "jupyter", "sympy",
        # Networking
        "paramiko", "netmiko", "scapy", "faker",
        # Automation
        "pyautogui", "keyboard", "mouse",
        # Database
        "sqlalchemy", "pymongo", "mysqlclient", "psycopg2",
        # Async
        "asyncio", "websockets",
        # System
        "psutil", "pygments", "colorama", "tqdm", "rich",
        "click", "argparse", "python-dotenv",
        # Telegram bots
        "pyrogram", "telethon", "python-telegram-bot",
        # File handling
        "openpyxl", "xlrd", "pdfplumber", "Pillow",
        # Cryptography
        "cryptography", "pycryptodome", "rsa", "ecdsa", "passlib", "bcrypt",
        # Testing
        "pytest", "unittest2",
        # Utilities
        "python-dateutil", "pytz", "regex",
        # Extra modern tools
        "playwright", "pyfiglet", "termcolor", "emoji", "python-magic",
        "dnspython", "whois", "pyopenssl", "qrcode", "pyotp"
    ]
    print("\n" + YELLOW + "📦 Installing Python modules..." + RESET)
    for mod in python_modules:
        install_pip(mod)

def install_all_packages():
    print("\n" + CYAN + "📦 Installing all system packages and Python modules..." + RESET)
    install_system_packages()
    install_python_modules()
    print(GREEN + "✅ All packages installed!" + RESET)

# -------------------------------------------------------------------
#  Main menu
# -------------------------------------------------------------------
while True:
    print("\n" + BOLD + CYAN + "╔" + "═"*46 + "╗" + RESET)
    print(BOLD + CYAN + "║" + WHITE + "  SELECT AN OPTION:" + CYAN + "                        ║" + RESET)
    print(BOLD + CYAN + "╠" + "═"*46 + "╣" + RESET)
    print(BOLD + CYAN + "║" + GREEN + "  1) Update & Upgrade Termux" + CYAN + "              ║" + RESET)
    print(BOLD + CYAN + "║" + YELLOW + "  2) Install Banners (submenu)" + CYAN + "            ║" + RESET)
    print(BOLD + CYAN + "║" + BLUE + "  3) Install ALL packages & modules" + CYAN + "       ║" + RESET)
    print(BOLD + CYAN + "║" + MAGENTA + "  4) Install system packages only" + CYAN + "        ║" + RESET)
    print(BOLD + CYAN + "║" + CYAN + "  5) Install Python modules only" + CYAN + "          ║" + RESET)
    print(BOLD + CYAN + "║" + RED + "  6) Exit" + CYAN + "                                ║" + RESET)
    print(BOLD + CYAN + "╚" + "═"*46 + "╝" + RESET)
    
    choice = input(GREEN + "Enter your choice [1-6]: " + RESET).strip()
    
    if choice == '1':
        update_termux()
    elif choice == '2':
        banner_submenu()
    elif choice == '3':
        install_all_packages()
    elif choice == '4':
        install_system_packages()
    elif choice == '5':
        install_python_modules()
    elif choice == '6':
        print(MAGENTA + "\n👋 Exiting. Thanks for using the setup!" + RESET)
        break
    else:
        print(RED + "❌ Invalid choice. Please enter 1-6." + RESET)
    
    input(GREEN + "\nPress ENTER to return to menu..." + RESET)
