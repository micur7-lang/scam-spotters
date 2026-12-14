# Scam Spotters

An interactive cybersecurity training tool written in Python designed to simulate real-world phishing and social engineering scams via text, email, and voice transcripts.

## Project Architectural Overview
Developed as a collaborative hackathon prototype (1st Place Winner - M&T Bank Challenge at MorganHacks 2026) by a 4-person engineering team, Scam Spotters is an interactive training simulation designed to mitigate social engineering vulnerabilities. By algorithmically parsing interactive user inputs against simulated phishing indicators—including malicious domain patterns, high-pressure communication strategies, and credential harvesting scripts—the system evaluates user security awareness in real time.

### Key Software Engineering Patterns Featured:
* **Interactive Simulation Engine:** Uses branching quiz logic to guide users through realistic email, text, and voice scam scenarios.
* **Algorithmic Risk Scoring:** Evaluates user choices against common phishing red flags to calculate an instant awareness score.
* **Collaborative Version Control Architecture:** Developed on a 4-person team using Git and Github to merge features cleanly using tight hackathon deadlines.

## Tech Stack & Technical Domain
* **Language:** Python 3.x
* **Concepts:** Input Parsing, Rule-Based Pattern Detection, Unit Testing (unittest), CLI Interaction.
* **Domains Addressed:** Cyber Security, Security Informatics, Social Engineering Mitigation.

## Structural Layout
```text
scam-spotters/
│
├── src/
│   ├── __init__.py         <-- Package initialization file
│   ├── simulator.py        <-- Main simulation script
│   └── test_simulator.py   <-- Automated test suite
│
├── .gitignore              <-- Excludes compilation and system cache files
└── README.md               <-- Professional system documentation
```

## Installation and Execution
1. Clone the repository:
   ```bash
   git clone https://github.com/micur7-lang/scam-spotters.git
   ```
2. Step inside the application scope:
   ```bash
   cd scam-spotters
   ```
3. Boot up the training simulator via CLI:
   ```bash
   python3 src/simulator.py
   ```

## Automated Testing
The platform includes an automated unit test suite utilizing Python's built-in `unittest` framework to guarantee data structural integrity and keyword scanner reliability.

To execute the verification test suite, run:
```bash
python3 -m unittest src.test_simulator
```
