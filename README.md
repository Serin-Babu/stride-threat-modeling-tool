# STRIDE Threat Modeling Tool

## Overview

This project is an automated threat modeling tool that uses YAML configuration files and the STRIDE methodology to identify potential security threats in web applications.

The tool analyzes application components, maps them to relevant STRIDE threat categories, asks security-related questions, generates security findings, calculates risk scores, and produces an HTML report.

The goal of this project is to simplify the threat modeling process and help developers identify security weaknesses early in the software development lifecycle.

An example YAML file has been provided under the `examples/` directory to demonstrate the expected input format. Users can refer to this file as a template and create their own YAML files describing the architecture of their web applications. The tool is designed to analyze any supported YAML-based web application architecture provided by the user.

---

## Features

- YAML-based application architecture input
- Automatic component detection
- STRIDE threat mapping
- Dynamic security questionnaire
- Rule-based finding generation
- Risk scoring system
- HTML report generation
- Modular and extensible design

---

## System Workflow

```text
YAML File
    ↓
Component Detection
    ↓
STRIDE Mapping
    ↓
Questionnaire + Finding Rules
    ↓
Findings
    ↓
Risk Score
    ↓
HTML Report
```

---

## Technologies Used

- Python
- YAML
- STRIDE Threat Modeling Methodology

---

## Project Structure

```text
stride-threat-modeling-tool/

│
├── main.py
├── component_detector.py
├── stride_mapper.py
├── questionnaire.py
├── questionnaire_engine.py
├── finding_generator.py
├── risk_score.py
├── html_report_generator.py
│
├── examples/
│   └── student_portal.yaml
│
├── reports/
│
└── README.md
```

---

## How to Run

### Clone the Repository

```bash
git clone https://github.com/Serin-Babu/stride-threat-modeling-tool.git
```

### Navigate to the Project Folder

```bash
cd stride-threat-modeling-tool
```

### Install Required Package

```bash
pip install pyyaml
```

### Run the Tool Using the Example YAML File

```bash
python main.py examples/student_portal.yaml
```

> **Note:** The `student_portal.yaml` file is provided as an example. You can create your own YAML file describing the architecture of your web application and provide it as input to the tool.

### Run the Tool Using Your Own YAML File

```bash
python main.py my_application.yaml
```

---

## Example YAML Structure

```yaml
application:
  name: My Web Application

components:

  frontend:
    framework: React

  backend:
    framework: Flask

  authentication:
    method: JWT

  database:
    type: PostgreSQL
```

---

## Example Output

The tool generates:

- Detected Components
- STRIDE Threat Categories
- Security Findings
- Recommendations
- Risk Score
- HTML Report

---

## Future Improvements

Some planned improvements include:

- PDF report generation
- Improved HTML report styling
- Finding deduplication
- Web-based user interface
- Additional STRIDE rules
- CI/CD integration
- AI-assisted threat generation

---

## Author

**Serin Babu**
