import os
import sys
import time
import random
import platform
import shutil
import subprocess
import webbrowser
from datetime import datetime


RESET = "\033[0m"
CYAN = "\033[96m"
GREEN = "\033[92m"
PURPLE = "\033[95m"
YELLOW = "\033[93m"
RED = "\033[91m"
WHITE = "\033[97m"
DIM = "\033[2m"
BOLD = "\033[1m"


BASE_DIR = os.path.expanduser("~/dmaxos")
WEB_DIR = os.path.join(BASE_DIR, "web")
WEB_APP = os.path.join(WEB_DIR, "app.py")
VAULT_APP = os.path.join(BASE_DIR, "vault", "vault.py")


def clear():
    os.system("clear")


def pause():
    try:
        input(f"\n{DIM}Press Enter to return to D-MAX...{RESET}")
    except (KeyboardInterrupt, EOFError):
        pass


def slow(text, delay=0.015):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()


def boot():
    clear()

    logo = f"""
{PURPLE}
██████╗       ███╗   ███╗ █████╗ ██╗  ██╗
██╔══██╗      ████╗ ████║██╔══██╗╚██╗██╔╝
██║  ██║█████╗██╔████╔██║███████║ ╚███╔╝
██║  ██║╚════╝██║╚██╔╝██║██╔══██║ ██╔██╗
██████╔╝      ██║ ╚═╝ ██║██║  ██║██╔╝ ██╗
╚═════╝       ╚═╝     ╚═╝╚═╝  ╚═╝╚═╝  ╚═╝
{RESET}
"""

    print(logo)
    print(f"{CYAN}D-MAX OS v2.0{RESET}")
    print(f"{DIM}Cyber Terminal Environment{RESET}\n")

    messages = [
        "Initializing core...",
        "Loading terminal modules...",
        "Checking system...",
        "Loading interface...",
        "Starting D-MAX OS..."
    ]

    for msg in messages:
        print(f"{GREEN}[ OK ]{RESET} {msg}")
        time.sleep(0.25)

    time.sleep(0.4)


def system_info():

    while True:

        clear()

        print(f"""
{PURPLE}╔══════════════════════════════════════╗
║        D-MAX SYSTEM MONITOR v2       ║
╠══════════════════════════════════════╣
║                                      ║
║  {CYAN}LIVE SYSTEM STATUS{PURPLE}               ║
║                                      ║
╚══════════════════════════════════════╝{RESET}
""")

        print(
            f"{GREEN}Time:{RESET} "
            f"{datetime.now().strftime('%H:%M:%S')}"
        )

        try:
            load = os.getloadavg()

            print(
                f"{CYAN}CPU Load:{RESET} "
                f"{load[0]:.2f} "
                f"(1m)"
            )

        except Exception:
            print(
                f"{CYAN}CPU Load:{RESET} unavailable"
            )

        try:

            usage = shutil.disk_usage("/")

            total = usage.total / (1024 ** 3)
            used = usage.used / (1024 ** 3)
            free = usage.free / (1024 ** 3)

            percent = (
                (used / total) * 100
                if total else 0
            )

            print(
                f"{CYAN}Storage:{RESET} "
                f"{used:.1f} GB / {total:.1f} GB "
                f"({percent:.1f}%)"
            )

            print(
                f"{GREEN}Free:{RESET} "
                f"{free:.1f} GB"
            )

        except Exception:
            print(
                f"{CYAN}Storage:{RESET} unavailable"
            )

        print(
            f"{CYAN}Python:{RESET} "
            f"{platform.python_version()}"
        )

        print(
            f"{CYAN}Machine:{RESET} "
            f"{platform.machine()}"
        )

        print(
            f"{CYAN}OS:{RESET} "
            f"{platform.system()} "
            f"{platform.release()}"
        )

        print(
            f"\n{DIM}Refreshing every 1 second...{RESET}"
        )

        print(
            f"{YELLOW}Press CTRL+C to return.{RESET}"
        )

        try:
            time.sleep(1)

        except KeyboardInterrupt:
            break

    clear()


def matrix():

    clear()

    chars = "01#$%@"

    print(f"{GREEN}D-MAX MATRIX MODE{RESET}\n")

    for _ in range(20):

        print(
            "".join(
                random.choice(chars)
                for _ in range(65)
            )
        )

        time.sleep(0.08)

    pause()


def terminal_sim():

    clear()

    print(f"{YELLOW}D-MAX TERMINAL SIMULATOR{RESET}")
    print("Type 'help' for commands.")
    print("Type 'back' or 'exit' to return.\n")

    while True:

        try:
            command = input(
                f"{PURPLE}root@dmax{RESET}:{CYAN}~{RESET}$ "
            ).strip()

        except KeyboardInterrupt:
            print()
            break

        if command.lower() in ("exit", "back"):
            break

        elif command == "help":

            print("""
Available commands:

  help       Show commands
  scan       Simulate network scan
  matrix     Matrix effect
  whoami     Show user
  sysinfo    System information
  clear      Clear screen
  back       Return to D-MAX OS
""")

        elif command == "whoami":

            print("D-MAX")

        elif command == "clear":

            clear()

        elif command == "matrix":

            matrix()

        elif command == "sysinfo":

            system_info()

        elif command == "scan":

            print(
                f"{YELLOW}Starting simulation...{RESET}"
            )

            for i in range(1, 6):

                time.sleep(0.4)

                print(
                    f"{GREEN}[+] Node-{i} detected{RESET}"
                )

            print(
                f"{CYAN}Simulation complete.{RESET}"
            )

        elif command == "":
            continue

        else:

            print(
                f"{RED}Command not found:{RESET} {command}"
            )


def start_web_desktop():

    clear()

    if not os.path.exists(WEB_APP):

        print(
            f"{RED}Web Desktop app.py not found.{RESET}"
        )

        pause()
        return

    print(
        f"{CYAN}Starting D-MAX Web Desktop...{RESET}"
    )

    print("URL: http://127.0.0.1:8080")
    print()

    print(
        f"{DIM}Press CTRL+C to return to D-MAX OS.{RESET}"
    )

    try:

        subprocess.run(
            [sys.executable, WEB_APP],
            cwd=WEB_DIR
        )

    except KeyboardInterrupt:
        pass

    clear()


def start_vault():

    clear()

    if not os.path.exists(VAULT_APP):

        print(
            f"{RED}Vault app not found.{RESET}"
        )

        pause()
        return

    print(
        f"{CYAN}Starting Secure Vault...{RESET}\n"
    )

    print(
        f"{DIM}Press CTRL+C to return to D-MAX OS.{RESET}"
    )

    try:

        subprocess.run(
            [sys.executable, VAULT_APP],
            cwd=BASE_DIR
        )

    except KeyboardInterrupt:
        pass

    clear()


def docker_manager():

    while True:

        clear()

        docker_path = shutil.which("docker")
        docker_available = docker_path is not None

        status_color = (
            GREEN if docker_available else RED
        )

        status_text = (
            "Docker CLI detected"
            if docker_available
            else "Docker unavailable"
        )

        print(f"""
{PURPLE}╔══════════════════════════════════════╗
║        D-MAX DOCKER MANAGER v2       ║
╠══════════════════════════════════════╣
║                                      ║
║  Status : {status_color}{status_text}{PURPLE}
║                                      ║
║  {CYAN}[1]{PURPLE}  Container List                   ║
║  {CYAN}[2]{PURPLE}  Start Container                  ║
║  {CYAN}[3]{PURPLE}  Stop Container                   ║
║  {CYAN}[4]{PURPLE}  Remove Container                 ║
║  {CYAN}[5]{PURPLE}  Images                           ║
║  {CYAN}[6]{PURPLE}  Docker Status                    ║
║  {CYAN}[0]{PURPLE}  Back                             ║
║                                      ║
╚══════════════════════════════════════╝{RESET}
""")

        choice = input(
            f"{GREEN}DOCKER{RESET} {CYAN}>{RESET} "
        ).strip()

        if choice == "0":
            break

        if not docker_available:

            print(
                f"\n{RED}Docker Engine/CLI is unavailable.{RESET}"
            )

            print(
                f"{YELLOW}Install/configure Docker in a "
                f"supported Linux environment first.{RESET}"
            )

            pause()
            continue

        try:

            if choice == "1":

                result = subprocess.run(
                    ["docker", "ps", "-a"],
                    capture_output=True,
                    text=True
                )

                print(result.stdout)
                print(result.stderr)

                pause()

            elif choice == "2":

                name = input(
                    "Container name: "
                ).strip()

                if not name:
                    continue

                result = subprocess.run(
                    ["docker", "start", name],
                    capture_output=True,
                    text=True
                )

                print(
                    result.stdout or result.stderr
                )

                pause()

            elif choice == "3":

                name = input(
                    "Container name: "
                ).strip()

                if not name:
                    continue

                result = subprocess.run(
                    ["docker", "stop", name],
                    capture_output=True,
                    text=True
                )

                print(
                    result.stdout or result.stderr
                )

                pause()

            elif choice == "4":

                name = input(
                    "Container name: "
                ).strip()

                if not name:
                    continue

                confirm = input(
                    f"Remove '{name}'? (y/N): "
                ).lower()

                if confirm != "y":
                    continue

                result = subprocess.run(
                    ["docker", "rm", name],
                    capture_output=True,
                    text=True
                )

                print(
                    result.stdout or result.stderr
                )

                pause()

            elif choice == "5":

                result = subprocess.run(
                    ["docker", "images"],
                    capture_output=True,
                    text=True
                )

                print(result.stdout)
                print(result.stderr)

                pause()

            elif choice == "6":

                result = subprocess.run(
                    ["docker", "info"],
                    capture_output=True,
                    text=True
                )

                print(
                    result.stdout or result.stderr
                )

                pause()

            else:

                print(
                    f"{RED}Invalid option.{RESET}"
                )

                time.sleep(0.7)

        except FileNotFoundError:

            print(
                f"{RED}Docker command not found.{RESET}"
            )

            pause()

        except Exception as e:

            print(
                f"{RED}Docker error: {e}{RESET}"
            )

            pause()


def cloud_panel():

    while True:

        clear()

        print(f"""
{PURPLE}╔══════════════════════════════════════╗
║          D-MAX CLOUD PANEL           ║
╠══════════════════════════════════════╣
║                                      ║
║  {CYAN}[1]{PURPLE}  System Dashboard                ║
║  {CYAN}[2]{PURPLE}  Storage Information             ║
║  {CYAN}[3]{PURPLE}  Network Information             ║
║  {CYAN}[4]{PURPLE}  Python Environment              ║
║  {CYAN}[0]{PURPLE}  Back                            ║
║                                      ║
╚══════════════════════════════════════╝{RESET}
""")

        choice = input(
            f"{GREEN}CLOUD{RESET} {CYAN}>{RESET} "
        ).strip()

        if choice == "0":
            break

        elif choice == "1":

            print(
                f"\n{CYAN}SYSTEM DASHBOARD{RESET}\n"
            )

            try:

                load = os.getloadavg()[0]

                print(
                    f"CPU Load     : {load:.2f}"
                )

            except Exception:

                print(
                    "CPU Load     : unavailable"
                )

            try:

                usage = shutil.disk_usage("/")

                total = usage.total / (1024 ** 3)
                used = usage.used / (1024 ** 3)
                free = usage.free / (1024 ** 3)

                print(
                    f"Storage      : {used:.1f} GB / {total:.1f} GB"
                )

                print(
                    f"Free Space   : {free:.1f} GB"
                )

            except Exception:

                print(
                    "Storage      : unavailable"
                )

            print(
                f"Python       : {platform.python_version()}"
            )

            print(
                f"Platform     : {platform.platform()}"
            )

            print(
                f"Machine      : {platform.machine()}"
            )

            print(
                f"Time         : "
                f"{datetime.now().strftime('%H:%M:%S')}"
            )

            pause()

        elif choice == "2":

            print(
                f"\n{CYAN}STORAGE INFORMATION{RESET}\n"
            )

            try:

                usage = shutil.disk_usage("/")

                total = usage.total / (1024 ** 3)
                used = usage.used / (1024 ** 3)
                free = usage.free / (1024 ** 3)

                print(f"Total : {total:.2f} GB")
                print(f"Used  : {used:.2f} GB")
                print(f"Free  : {free:.2f} GB")

            except Exception as e:

                print(
                    f"{RED}Error: {e}{RESET}"
                )

            pause()

        elif choice == "3":

            clear()

            print(
                f"{CYAN}NETWORK INFORMATION{RESET}\n"
            )

            try:

                result = subprocess.run(
                    ["sh", "-c", "ip addr"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )

                print(
                    result.stdout
                    or "Network information unavailable."
                )

            except Exception as e:

                print(
                    f"{RED}Error: {e}{RESET}"
                )

            pause()

        elif choice == "4":

            print(
                f"\n{CYAN}PYTHON ENVIRONMENT{RESET}\n"
            )

            print(
                f"Python : {platform.python_version()}"
            )

            print(
                f"Executable : {sys.executable}"
            )

            print(
                f"Platform : {platform.platform()}"
            )

            pause()

        else:

            print(
                f"{RED}Invalid option.{RESET}"
            )

            time.sleep(0.7)


def ai_assistant():

    knowledge = {
        "matrix": (
            "Matrix Mode is a visual terminal effect. "
            "It displays animated 0s, 1s and symbols in a "
            "Matrix-style interface."
        ),

        "system monitor": (
            "System Monitor displays live system information "
            "such as CPU load, storage usage, Python version, "
            "machine architecture and OS information."
        ),

        "command center": (
            "Command Center is the central control panel of "
            "D-MAX OS. It provides access to System Monitor, "
            "Web Desktop, Secure Vault, Cloud Panel, "
            "Docker Manager and Matrix Mode."
        ),

        "package manager": (
            "Package Manager shows installed D-MAX OS modules "
            "and provides module information and status."
        ),

        "secure vault": (
            "Secure Vault is the secure storage module of "
            "D-MAX OS. It launches the vault application."
        ),

        "web desktop": (
            "Web Desktop launches the web-based desktop "
            "interface of D-MAX OS."
        ),

        "docker manager": (
            "Docker Manager can manage Docker containers, "
            "images and Docker status when Docker is available."
        ),

        "terminal simulator": (
            "Terminal Simulator provides an interactive "
            "terminal environment with commands such as "
            "help, scan, matrix, whoami and sysinfo."
        ),

        "cloud panel": (
            "Cloud Panel provides system dashboard, storage, "
            "network and Python environment information."
        ),

        "settings": (
            "Settings provides system information and allows "
            "you to reload D-MAX OS."
        ),
    }

    option_info = {
        "1": "AI Assistant",
        "2": "Terminal Simulator",
        "3": "Web Desktop",
        "4": "Secure Vault",
        "5": "Cloud Panel",
        "6": "Docker Manager",
        "7": "System Monitor",
        "8": "Matrix Mode",
        "9": "Settings",
        "10": "Command Center",
        "11": "Package Manager",
    }

    def get_answer(question):

        q = question.lower().strip()

        if q in ("back", "exit", "quit"):
            return None

        if q in (
            "help",
            "commands",
            "show commands",
            "list commands"
        ):
            return (
                "I can explain these D-MAX OS modules:\n\n"
                "1. AI Assistant\n"
                "2. Terminal Simulator\n"
                "3. Web Desktop\n"
                "4. Secure Vault\n"
                "5. Cloud Panel\n"
                "6. Docker Manager\n"
                "7. System Monitor\n"
                "8. Matrix Mode\n"
                "9. Settings\n"
                "10. Command Center\n"
                "11. Package Manager\n\n"
                "Example: 'What is Matrix?'"
            )

        for number, name in option_info.items():

            if (
                q == number
                or f"option {number}" in q
                or f"number {number}" in q
            ):
                return (
                    f"Option {number} is {name}.\n\n"
                    f"Ask me 'What is {name}?' "
                    "for more information."
                )

        keys = sorted(
            knowledge.keys(),
            key=len,
            reverse=True
        )

        for key in keys:

            if key in q:
                return knowledge[key]

        return (
            "I don't have information about that in my "
            "D-MAX OS knowledge base.\n\n"
            "Try asking:\n"
            "• What is Matrix?\n"
            "• What does System Monitor do?\n"
            "• What is Command Center?\n"
            "• What is Package Manager?\n"
            "• Show commands"
        )

    clear()

    print(f"""
{PURPLE}╔══════════════════════════════════════╗
║          D-MAX AI ASSISTANT          ║
╠══════════════════════════════════════╣
║  {CYAN}Ask anything about D-MAX OS{PURPLE}        ║
║  Type 'back' to return               ║
╚══════════════════════════════════════╝{RESET}
""")

    while True:

        try:
            question = input(
                f"{GREEN}You{RESET} {CYAN}>{RESET} "
            ).strip()

        except KeyboardInterrupt:
            print()
            break

        if not question:
            continue

        response = get_answer(question)

        if response is None:
            break

        print(f"\n{PURPLE}D-MAX AI{RESET}:")
        print(response)
        print()

    clear()



def command_center():

    while True:

        clear()

        modules = {
            "Web Desktop": os.path.exists(WEB_APP),
            "Secure Vault": os.path.exists(VAULT_APP),
            "Docker CLI": shutil.which("docker") is not None,
        }

        print(f"""
{PURPLE}╔══════════════════════════════════════╗
║         D-MAX COMMAND CENTER         ║
╠══════════════════════════════════════╣
║                                      ║
║  {CYAN}[1]{PURPLE}  System Monitor                  ║
║  {CYAN}[2]{PURPLE}  Web Desktop                     ║
║  {CYAN}[3]{PURPLE}  Secure Vault                    ║
║  {CYAN}[4]{PURPLE}  Cloud Panel                     ║
║  {CYAN}[5]{PURPLE}  Docker Manager                  ║
║  {CYAN}[6]{PURPLE}  Matrix Mode                     ║
║  {CYAN}[7]{PURPLE}  Restart D-MAX                   ║
║  {CYAN}[8]{PURPLE}  Module Status                   ║
║  {CYAN}[0]{PURPLE}  Back                            ║
║                                      ║
╚══════════════════════════════════════╝{RESET}
""")

        choice = input(
            f"{GREEN}CENTER{RESET} {CYAN}>{RESET} "
        ).strip()

        if choice == "0":
            break

        elif choice == "1":
            system_info()

        elif choice == "2":
            start_web_desktop()

        elif choice == "3":
            start_vault()

        elif choice == "4":
            cloud_panel()

        elif choice == "5":
            docker_manager()

        elif choice == "6":
            matrix()

        elif choice == "7":
            clear()
            boot()

        elif choice == "8":

            clear()

            print(
                f"{CYAN}D-MAX MODULE STATUS{RESET}\n"
            )

            for name, available in modules.items():

                status = (
                    f"{GREEN}ONLINE{RESET}"
                    if available
                    else f"{RED}OFFLINE{RESET}"
                )

                print(
                    f"  {name:<20} {status}"
                )

            print()
            pause()

        else:

            print(
                f"{RED}Invalid option.{RESET}"
            )

            time.sleep(0.7)


def package_manager():

    modules = {
        "web": ("Web Desktop", WEB_APP),
        "vault": ("Secure Vault", VAULT_APP),
        "main": (
            "D-MAX Core",
            os.path.join(BASE_DIR, "main.py")
        ),
    }

    while True:

        clear()

        print(f"""
{PURPLE}╔══════════════════════════════════════╗
║       D-MAX PACKAGE MANAGER v1       ║
╠══════════════════════════════════════╣
║                                      ║
║  {CYAN}[1]{PURPLE}  Installed Modules              ║
║  {CYAN}[2]{PURPLE}  Module Info                   ║
║  {CYAN}[3]{PURPLE}  Refresh Status                ║
║  {CYAN}[0]{PURPLE}  Back                          ║
║                                      ║
╚══════════════════════════════════════╝{RESET}
""")

        choice = input(
            f"{GREEN}PKG{RESET} {CYAN}>{RESET} "
        ).strip()

        if choice == "0":
            break

        elif choice == "1":

            clear()

            print(
                f"{CYAN}INSTALLED MODULES{RESET}\n"
            )

            for key, (name, path) in modules.items():

                status = (
                    f"{GREEN}INSTALLED{RESET}"
                    if os.path.exists(path)
                    else f"{RED}MISSING{RESET}"
                )

                print(
                    f"  {key:<8} {name:<20} {status}"
                )

            pause()

        elif choice == "2":

            key = input(
                "Module name: "
            ).strip().lower()

            if key not in modules:

                print(
                    f"{RED}Module not found.{RESET}"
                )

                time.sleep(1)
                continue

            name, path = modules[key]

            print()
            print(
                f"{CYAN}Name:{RESET} {name}"
            )

            print(
                f"{CYAN}Path:{RESET} {path}"
            )

            if os.path.exists(path):

                size = os.path.getsize(path)

                print(
                    f"{CYAN}Size:{RESET} {size} bytes"
                )

                print(
                    f"{GREEN}Status:{RESET} Installed"
                )

            else:

                print(
                    f"{RED}Status:{RESET} Missing"
                )

            pause()

        elif choice == "3":

            print(
                f"\n{GREEN}Package status refreshed.{RESET}"
            )

            time.sleep(1)

        else:

            print(
                f"{RED}Invalid option.{RESET}"
            )

            time.sleep(0.7)


def settings():

    while True:

        clear()

        print(f"""
{PURPLE}╔══════════════════════════════════╗
║          D-MAX SETTINGS          ║
╠══════════════════════════════════╣
║                                  ║
║  {CYAN}[1]{PURPLE}  System Information          ║
║  {CYAN}[2]{PURPLE}  Reload D-MAX                ║
║  {CYAN}[0]{PURPLE}  Back                         ║
║                                  ║
╚══════════════════════════════════╝{RESET}
""")

        choice = input(
            f"{GREEN}SETTINGS{RESET} {CYAN}>{RESET} "
        ).strip()

        if choice == "1":
            system_info()

        elif choice == "2":
            boot()

        elif choice == "0":
            break

        else:

            print(
                f"{RED}Invalid option.{RESET}"
            )

            time.sleep(0.7)


# ============================================================
# D-MAX HOLLYWOOD MODE
# ============================================================

def hollywood_progress(label, width=30):

    for percent in range(0, 101, 5):

        filled = int(
            width * percent / 100
        )

        bar = (
            "█" * filled
            + "░" * (width - filled)
        )

        print(
            f"\r{CYAN}{label:<24}{RESET}"
            f"[{GREEN}{bar}{RESET}] "
            f"{percent:3d}%",
            end="",
            flush=True
        )

        time.sleep(0.04)

    print()


def hollywood_hex():

    chars = "0123456789ABCDEF"

    return " ".join(
        "".join(
            random.choice(chars)
            for _ in range(2)
        )
        for _ in range(24)
    )


def hollywood_mode():

    clear()

    print(f"{PURPLE}{BOLD}")

    print(
        "╔══════════════════════════════════════════════════════════════╗"
    )
    print(
        "║                 D-MAX // HOLLYWOOD MODE                    ║"
    )
    print(
        "║              CINEMATIC TERMINAL SIMULATION                 ║"
    )
    print(
        "╠══════════════════════════════════════════════════════════════╣"
    )

    print(f"{RESET}")

    time.sleep(0.5)

    boot_messages = [
        "Initializing cyber interface",
        "Loading visual core",
        "Synchronizing virtual nodes",
        "Rendering data stream",
        "Building digital matrix",
        "Starting simulation"
    ]

    for message in boot_messages:

        print(
            f"{GREEN}[+] {message}...{RESET}"
        )

        time.sleep(0.25)

    print()

    hollywood_progress(
        "SYSTEM INITIALIZATION"
    )

    print()

    print(
        f"{CYAN}VIRTUAL NODE STATUS{RESET}"
    )

    print()

    nodes = [
        "NODE-ALPHA",
        "NODE-BETA",
        "NODE-GAMMA",
        "NODE-DELTA",
        "NODE-OMEGA"
    ]

    for node in nodes:

        status = random.choice(
            ["ONLINE", "ONLINE", "ANALYZING"]
        )

        print(
            f"  {GREEN}●{RESET} "
            f"{WHITE}{node:<16}{RESET}"
            f"{CYAN}{status}{RESET}"
        )

        time.sleep(0.18)

    print()

    print(
        f"{PURPLE}DATA STREAM{RESET}"
    )

    print()

    for _ in range(10):

        print(
            f"{DIM}{hollywood_hex()}{RESET}"
        )

        time.sleep(0.08)

    print()

    hollywood_progress(
        "VIRTUAL ANALYSIS"
    )

    print()

    cinematic_messages = [
        "Decrypting visual stream...",
        "Synchronizing virtual nodes...",
        "Rendering cyber interface...",
        "Generating data matrix...",
        "Finalizing simulation..."
    ]

    for message in cinematic_messages:

        print(
            f"{YELLOW}>> {message}{RESET}"
        )

        time.sleep(0.3)

    print()

    print(f"{GREEN}{BOLD}")

    print(
        "╔══════════════════════════════════════════════════════════════╗"
    )
    print(
        "║                  SIMULATION COMPLETE                        ║"
    )
    print(
        "║                                                              ║"
    )
    print(
        "║                     ACCESS GRANTED                           ║"
    )
    print(
        "║                                                              ║"
    )
    print(
        "║                 D-MAX CYBER CORE ONLINE                     ║"
    )
    print(
        "╚══════════════════════════════════════════════════════════════╝"
    )

    print(f"{RESET}")

    pause()


def menu():

    while True:

        clear()

        print(f"""
{PURPLE}╔══════════════════════════════════════╗
║          D - M A X   O S             ║
║          CYBER TERMINAL v2.0         ║
╠══════════════════════════════════════╣
║                                      ║
║  {CYAN}[1]{PURPLE}  AI Assistant                    ║
║  {CYAN}[2]{PURPLE}  Terminal Simulator              ║
║  {CYAN}[3]{PURPLE}  Web Desktop                     ║
║  {CYAN}[4]{PURPLE}  Secure Vault                    ║
║  {CYAN}[5]{PURPLE}  Cloud Panel                     ║
║  {CYAN}[6]{PURPLE}  Docker Manager                  ║
║  {CYAN}[7]{PURPLE}  System Monitor                  ║
║  {CYAN}[8]{PURPLE}  Matrix Mode                     ║
║  {CYAN}[9]{PURPLE}  Settings                        ║
║  {CYAN}[10]{PURPLE} Command Center                  ║
║  {CYAN}[11]{PURPLE} Package Manager                 ║
║  {CYAN}[12]{PURPLE} Hollywood Mode                  ║
║  {CYAN}[0]{PURPLE}  Shutdown                        ║
║                                      ║
╚══════════════════════════════════════╝{RESET}
""")

        choice = input(
            f"{GREEN}D-MAX{RESET} {CYAN}>{RESET} "
        ).strip()

        if choice == "1":

            ai_assistant()

        elif choice == "2":

            terminal_sim()

        elif choice == "3":

            start_web_desktop()

        elif choice == "4":

            start_vault()

        elif choice == "5":

            cloud_panel()

        elif choice == "6":

            docker_manager()

        elif choice == "7":

            system_info()

        elif choice == "8":

            matrix()

        elif choice == "9":

            settings()

        elif choice == "10":

            command_center()

        elif choice == "11":

            package_manager()

        elif choice == "12":

            hollywood_mode()

        elif choice == "0":

            clear()

            slow(
                "D-MAX OS shutting down...",
                0.03
            )

            time.sleep(0.5)

            clear()

            sys.exit(0)

        else:

            print(
                f"\n{RED}Invalid option.{RESET}"
            )

            time.sleep(0.7)


if __name__ == "__main__":

    boot()
    menu()
