# Scam Spotters

An interactive cyber security training platform written in Python designed to simulate real-world phishing attacks and social engineering vectors via text, email, and voice transcripts.

## Project Architectural Overview
Developed as a collaborative hackathon prototype by a 4-member engineering team, Scam Spotters is an interactive training simulation designed to mitigate social engineering vulnerabilities. By algorithmically parsing interactive user inputs against simulated phishing indicators—including malicious domain patterns, high-pressure communication strategies, and credential harvesting scripts—the system evaluates user security awareness in real time.

### Key Software Engineering Patterns Featured:
* **Interactive Simulation Engine:** Employs a branching state machine logic to drive user interactions across complex email and voice social engineering transcripts.
* **Algorithmic Risk Profiling:** Parses user detection metrics against embedded social engineering indicators to generate an instant security posture score.
* **Collaborative Version Control Architecture:** Structured and deployed under rigid agile deadlines, leveraging distributed Git workflows for seamless multi-developer code integration.

## Tech Stack & Technical Domain
* **Language:** Python 3.x
* **Core Paradigms:** Functional programming, interactive CLI flows, state-driven execution.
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
1. Clone the clean code repository:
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
