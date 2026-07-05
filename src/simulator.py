"""
Scam Spotters - Cyber Security Training Platform
Authors: AyoOluwa Boluwaji, Michael Curbeam, Mark Davis, & Nowah Quanteh
Description: An interactive terminal-driven simulator modeling social engineering 
             and phishing vectors using functional state matrices.
"""

import random
import time

# --- Structural Visual Configuration ---
RESET = "\033[0m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
MAGENTA = "\033[95m"

# --- In-Memory Scenario Knowledge Matrix ---
SCENARIOS = [
    {
        "type": "email",
        "sender": "support@fakeuniversity.edu.phish.biz",
        "subject": "URGENT: Your student account will be suspended",
        "body": "Please verify your account immediately.",
        "correct": "scam",
        "reason": [
            "The domain ends in .biz — universities do NOT use this.",
            "Scammers use URGENT threats to scare you.",
            "Real schools never suspend accounts through random emails."
        ]
    },
    {
        "type": "email",
        "sender": "offers@cheapcrypto.io",
        "subject": "Claim your prize now",
        "body": "You are a winner! Claim your prize today.",
        "correct": "scam",
        "reason": [
            "Prize scams often say you 'won' something you never entered.",
            "Crypto domains like .io are commonly used in scams.",
            "High-pressure language like 'claim now' is a red flag."
        ]
    },
    {
        "type": "email",
        "sender": "itdesk@university.edu",
        "subject": "Action required",
        "body": "Click here to verify: http://185.234.12",
        "correct": "scam",
        "reason": [
            "IP address login links are almost always phishing.",
            "Real universities use official .edu login pages.",
            "Scammers try to steal passwords using fake login pages."
        ]
    },
    {
        "type": "email",
        "sender": "alex@gmail.com",
        "subject": "Meeting tomorrow",
        "body": "Here’s the schedule.\n\nRegards,\nAlex",
        "correct": "safe",
        "reason": [
            "Normal sender address.",
            "No threats, no pressure, no links.",
            "Has a natural, friendly signature."
        ]
    },
    {
        "type": "email",
        "sender": "teacher@school.edu",
        "subject": "Homework reminder",
        "body": "Don't forget your assignment is due Friday.",
        "correct": "safe",
        "reason": [
            "Legitimate .edu domain.",
            "Normal school communication.",
            "No suspicious links or requests."
        ]
    },
    {
        "type": "call",
        "caller": "Unknown Number",
        "message": "This is the IRS. You owe money. Pay now or face arrest.",
        "correct": "scam",
        "reason": [
            "Government agencies do NOT threaten arrest by phone.",
            "Scammers use fear to force quick decisions.",
            "No real agency demands immediate payment."
        ]
    },
    {
        "type": "call",
        "caller": "Bank Security",
        "message": "Your account is locked. Tell me your PIN to unlock it.",
        "correct": "scam",
        "reason": [
            "Banks NEVER ask for PINs over the phone.",
            "Scammers impersonate banks to steal information.",
            "Pressure + personal info request = scam."
        ]
    },
    {
        "type": "call",
        "caller": "Grandma",
        "message": "Hi honey, just checking in. Love you.",
        "correct": "safe",
        "reason": [
            "Normal family call.",
            "No threats, no money requests.",
            "Friendly tone."
        ]
    },
    {
        "type": "call",
        "caller": "Doctor's Office",
        "message": "Reminder: Your appointment is tomorrow at 3 PM.",
        "correct": "safe",
        "reason": [
            "Legitimate appointment reminder.",
            "No personal info request.",
            "No pressure or threats."
        ]
    }
]

# --- Graphical Interface Layout Components ---
def render_banner(text):
    """Renders a structured, high-visibility UI section header."""
    print("\n" + MAGENTA + "=" * 60 + RESET)
    print(MAGENTA + text.center(60) + RESET)
    print(MAGENTA + "=" * 60 + RESET)

def render_email_container(sender, subject, body):
    """Renders a stylized terminal container mapping email vectors."""
    print("\n" + CYAN + "-" * 60 + RESET)
    print(f"📧 {CYAN}EMAIL FROM:{RESET} {sender}")
    print(f"📌 {CYAN}SUBJECT:{RESET} {subject}")
    print(CYAN + "-" * 60 + RESET)
    print(body)
    print(CYAN + "-" * 60 + RESET)

def render_call_container(caller, message):
    """Renders a stylized terminal container mapping voice vectors."""
    print("\n" + CYAN + "-" * 60 + RESET)
    print(f"📞 {CYAN}CALL FROM:{RESET} {caller}")
    print(CYAN + "-" * 60 + RESET)
    print(message)
    print(CYAN + "-" * 60 + RESET)

def output_indicators(reason_list):
    """Outputs structured diagnostic breakdown notes for each scenario."""
    print(YELLOW + "\n💡 Here's what you should notice:" + RESET)
    for reason in reason_list:
        print(f"   • {reason}")

# --- Core Algorithmic Validation Modules ---
def execute_scam_radar(text):
    """Scans structural content records to match nested threat dictionaries."""
    threat_score = 0
    red_flags = [
        "money", "urgent", "pay", "gift card", "arrest", "virus",
        "remote access", "click", "verify", "pin", "password",
        "bank", "account locked", "winner", "prize"
    ]
    normalized_text = text.lower()
    for flag in red_flags:
        if flag in normalized_text:
            threat_score += 1
    return threat_score

def run_voice_analyzer():
    """Manages the analytics stream evaluating user-provided transcripts."""
    render_banner("VOICE TRANSCRIPT ANALYZER")
    print("Type what the caller said (or paste a transcript).")
    print("This does NOT record audio — it just analyzes text.\n")

    user_text = input("Caller said: ")
    radar_score = execute_scam_radar(user_text)

    print(f"\n📡 Scam Radar Score: {radar_score}")

    if radar_score >= 3:
        print(RED + "⚠ This message contains multiple scam red flags." + RESET)
    elif radar_score == 2:
        print(YELLOW + "⚠ This message has some suspicious elements." + RESET)
    else:
        print(GREEN + "✔ This message appears mostly safe." + RESET)

    print(YELLOW + "\nThis tool teaches you how to spot scam patterns in what people say." + RESET)

def play_simulation_round(balance):
    """Executes a decoupled structural tracking layer for interactive scenarios."""
    scenario = random.choice(SCENARIOS)

    if scenario["type"] == "email":
        render_email_container(scenario["sender"], scenario["subject"], scenario["body"])
    else:
        render_call_container(scenario["caller"], scenario["message"])

    print("\nIs this SAFE or a SCAM?")
    print("1 = SAFE")
    print("2 = SCAM")

    choice = input("Your answer: ").strip()
    input_mapping = {"1": "safe", "2": "scam"}

    if choice not in input_mapping:
        print(RED + "Invalid choice — counting as incorrect." + RESET)
        print("\a")  # Alert audio chime
        output_indicators(scenario["reason"])
        return balance - 20

    player_answer = input_mapping[choice]
    correct_classification = scenario["correct"]

    if player_answer == correct_classification:
        print(GREEN + "\n✔ Correct! +$10 added to your bank." + RESET)
        print("\a")
        output_indicators(scenario["reason"])
        return balance + 10
    else:
        print(RED + "\n✘ Incorrect! -$20 lost from your bank." + RESET)
        print("\a")
        print(YELLOW + f"The correct answer was: {correct_classification.upper()}" + RESET)
        output_indicators(scenario["reason"])
        return balance - 20

def run_test_mode():
    """Initializes the verification test engine loop tracking financial state constraints."""
    render_banner("TEST MODE — PROTECT YOUR MONEY")
    print("You start with $100 in your bank account.")
    print("Correct answer: +$10")
    print("Wrong answer: -$20\n")

    balance = 100
    total_rounds = 7

    for current_round in range(total_rounds):
        print(f"\n--- ROUND {current_round + 1} of {total_rounds} ---")
        balance = play_simulation_round(balance)
        print(f"💰 {CYAN}Current Balance:{RESET} ${balance}")
        time.sleep(1)

        if balance <= 0:
            print(RED + "\n🛑 Your bank account hit $0! Game over." + RESET)
            break

    render_banner("FINAL RESULTS")
    print(f"Your final balance: ${balance}")

def run_training_mode():
    """Triggers the static ingestion layout sequence displaying safe vs threat records."""
    render_banner("TRAINING MODE — LEARN THE SIGNS")
    print("You’ll see examples of safe and scam messages.\n")

    for scenario in SCENARIOS:
        if scenario["type"] == "email":
            render_email_container(scenario["sender"], scenario["subject"], scenario["body"])
        else:
            render_call_container(scenario["caller"], scenario["message"])

        input("\nPress ENTER to reveal classification...")
        print(GREEN + f"\n🧠 Correct Classification: {scenario['correct'].upper()}" + RESET)
        output_indicators(scenario["reason"])
        print("\n" + CYAN + "-" * 60 + RESET)
        time.sleep(1)

# --- Executive Flow Framework ---
def trigger_start_menu():
    """Main terminal command controller steering platform application states."""
    while True:
        render_banner("🎮 SCAM DEFENDER — SECURITY TRAINING 🎮")
        print("1. Start Training")
        print("2. Start Test")
        print("3. Voice Transcript Analyzer")
        print("4. Quit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            run_training_mode()
            input("\nPress ENTER to return to menu...")
        elif choice == "2":
            run_test_mode()
            input("\nPress ENTER to return to menu...")
        elif choice == "3":
            run_voice_analyzer()
            input("\nPress ENTER to return to menu...")
        elif choice == "4":
            render_banner("GOODBYE — STAY SAFE OUT THERE!")
            break
        else:
            print(RED + "Invalid choice. Please select a valid option." + RESET)

if __name__ == "__main__":
    trigger_start_menu()