import sys
import yaml

from component_detector import get_components
from stride_mapper import get_stride_threats
from questionnaire_engine import ask_questions
from finding_generator import generate_findings
from risk_score import calculate_risk_score
from report_generator import generate_html_report


def load_yaml(file_path):
    """
    Reads a YAML file and converts it into Python data.
    """

    with open(file_path, "r") as file:
        data = yaml.safe_load(file)

    return data


def main():
    """
    Main starting point of the tool.
    """

    if len(sys.argv) < 2:
        print("Usage: python main.py <yaml_file>")
        return

    yaml_file = sys.argv[1]

    app_data = load_yaml(yaml_file)

    print("YAML file loaded successfully.")

    components = get_components(app_data)

    print("\nDetected Components:")

    for component in components:
        print(f"- {component}")

    threats = get_stride_threats(components)

    print("\nPotential STRIDE Threats:")

    for component, stride_threats in threats.items():

        print(f"\n{component}")

        for threat in stride_threats:
            print(f"  - {threat}")

    answers = ask_questions(components)

    print("\nCollected Answers:")

    for question_id, answer in answers.items():
        print(f"{question_id}: {answer}")

    findings = generate_findings(
        components,
        threats,
        answers
    )

    print("\nGenerated Findings:")

    if not findings:
        print("No findings generated.")

    else:

        for finding in findings:

            print("\n----------------------------")
            print(f"Component: {finding['component']}")
            print(f"STRIDE: {finding['stride']}")
            print(f"Severity: {finding['severity']}")
            print(f"Vulnerability: {finding['vulnerability']}")
            print(f"Threat: {finding['threat_statement']}")
            print(f"Recommendation: {finding['recommendation']}")

    risk_summary = calculate_risk_score(findings)

    print("\n====================================")
    print("OVERALL RISK SUMMARY")
    print("====================================")

    print(f"Risk Level: {risk_summary['risk_level']}")
    print(f"Total Risk Score: {risk_summary['total_score']}")

    print(f"High Findings: {risk_summary['high_findings']}")
    print(f"Medium Findings: {risk_summary['medium_findings']}")
    print(f"Low Findings: {risk_summary['low_findings']}")

    report_path = generate_html_report(
        app_data,
        components,
        threats,
        findings,
        risk_summary
    )

    print(f"\nHTML report generated successfully: {report_path}")


if __name__ == "__main__":
    main()