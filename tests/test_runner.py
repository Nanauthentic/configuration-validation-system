import json, os, datetime
from app.validators import validate_config

SAMPLES_DIR = "examples"
REPORT_DIR = "reports"
os.makedirs(REPORT_DIR, exist_ok=True)


def run_tests():
    summary = {
        "total": 0,
        "passed": 0,
        "failed": 0,
        "details": []
    }

    for fname in os.listdir(SAMPLES_DIR):
        if not fname.endswith(".json"):
            continue

        fpath = os.path.join(SAMPLES_DIR, fname)
        try:
            with open(fpath, "r") as f:
                data = json.load(f)
        except Exception as e:
            summary["total"] += 1
            summary["failed"] += 1
            summary["details"].append({
                "file": fname,
                "valid": False,
                "violations": [{"path": "file", "message": f"invalid_json: {e}"}],
            })
            continue

        schema_key = data.get("schemaKey", "default")
        config = data.get("config", {})
        violations = validate_config(schema_key, config)

        case_result = {
            "file": fname,
            "valid": len(violations) == 0,
            "violations": [v.model_dump() for v in violations],
        }

        summary["total"] += 1
        if case_result["valid"]:
            summary["passed"] += 1
        else:
            summary["failed"] += 1
        summary["details"].append(case_result)

 
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    json_report = os.path.join(REPORT_DIR, f"report_{timestamp}.json")
    html_report = os.path.join(REPORT_DIR, f"report_{timestamp}.html")

    with open(json_report, "w") as f:
        json.dump(summary, f, indent=2)

    with open(html_report, "w") as f:
        f.write(generate_html_report(summary))

    print(f"✅ Test Report generated → {html_report}")
    print(f"Total {summary['total']} | Passed {summary['passed']} | Failed {summary['failed']}")


def generate_html_report(summary):
    rows = ""
    for c in summary["details"]:
        color = "#d4edda" if c["valid"] else "#f8d7da"
        rows += f"""
        <tr style='background:{color}'>
          <td>{c['file']}</td>
          <td>{'PASS' if c['valid'] else 'FAIL'}</td>
          <td><pre>{json.dumps(c['violations'], indent=2)}</pre></td>
        </tr>"""

    return f"""
    <html>
    <head><meta charset='utf-8'><title>Validation Report</title></head>
    <body>
      <h2>Configuration Validation Summary</h2>
      <p><b>Total:</b> {summary['total']}  
         <b>Passed:</b> {summary['passed']}  
         <b>Failed:</b> {summary['failed']}</p>
      <table border='1' cellspacing='0' cellpadding='4'>
        <tr><th>File</th><th>Status</th><th>Violations</th></tr>
        {rows}
      </table>
    </body>
    </html>
    """

if __name__ == "__main__":
    run_tests()