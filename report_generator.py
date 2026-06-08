import os


def generate_html_report(app_data, components, threats, findings, risk_summary):
    """
    Generate an HTML threat modeling report.
    """

    os.makedirs("reports", exist_ok=True)

    app_name = app_data.get("application", {}).get("name", "Unknown Application")

    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>STRIDE Threat Model Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
            color: #333;
        }}

        h1, h2 {{
            color: #2c3e50;
        }}

        .section {{
            background: white;
            padding: 20px;
            margin-bottom: 20px;
            border-radius: 8px;
        }}

        .finding {{
            border-left: 5px solid #555;
            padding: 15px;
            margin-bottom: 15px;
            background: #fafafa;
        }}

        .High {{
            border-left-color: #c0392b;
        }}

        .Medium {{
            border-left-color: #f39c12;
        }}

        .Low {{
            border-left-color: #27ae60;
        }}

        .risk-box {{
            font-size: 18px;
            font-weight: bold;
        }}
    </style>
</head>
<body>

    <h1>STRIDE Threat Model Report</h1>

    <div class="section">
        <h2>Application</h2>
        <p><strong>Name:</strong> {app_name}</p>
    </div>

    <div class="section">
        <h2>Overall Risk Summary</h2>
        <p class="risk-box">Risk Level: {risk_summary["risk_level"]}</p>
        <p>Total Risk Score: {risk_summary["total_score"]}</p>
        <p>High Findings: {risk_summary["high_findings"]}</p>
        <p>Medium Findings: {risk_summary["medium_findings"]}</p>
        <p>Low Findings: {risk_summary["low_findings"]}</p>
    </div>

    <div class="section">
        <h2>Detected Components</h2>
        <ul>
"""

    for component in components:
        html += f"            <li>{component}</li>\n"

    html += """
        </ul>
    </div>

    <div class="section">
        <h2>Potential STRIDE Threats</h2>
"""

    for component, stride_threats in threats.items():
        html += f"        <h3>{component}</h3>\n"
        html += "        <ul>\n"

        for threat in stride_threats:
            html += f"            <li>{threat}</li>\n"

        html += "        </ul>\n"

    html += """
    </div>

    <div class="section">
        <h2>Generated Findings</h2>
"""

    if not findings:
        html += "        <p>No findings generated.</p>\n"

    else:
        for finding in findings:
            severity = finding["severity"]

            html += f"""
        <div class="finding {severity}">
            <h3>{finding["vulnerability"]}</h3>
            <p><strong>Component:</strong> {finding["component"]}</p>
            <p><strong>STRIDE Category:</strong> {finding["stride"]}</p>
            <p><strong>Severity:</strong> {finding["severity"]}</p>
            <p><strong>Threat:</strong> {finding["threat_statement"]}</p>
            <p><strong>Recommendation:</strong> {finding["recommendation"]}</p>
        </div>
"""

    html += """
    </div>

</body>
</html>
"""

    report_path = "reports/threat_model_report.html"

    with open(report_path, "w", encoding="utf-8") as file:
        file.write(html)

    return report_path