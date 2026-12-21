"""Read-only check of the default fictional R preview from START-HERE.md."""
import csv
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def preview(root, *args):
    cli = shutil.which("sapling")
    require(cli, "Open a new terminal in the editor with Sapling SAP installed.")
    result = subprocess.run(
        [cli, "preview", *args, "--json"], cwd=root, capture_output=True, text=True
    )
    try:
        info = json.loads(result.stdout)
    except json.JSONDecodeError:
        raise ValueError("Run sapling preview --status in the study and check its first error.") from None
    if info.get("status") == "STALE":
        raise ValueError(
            "Stale preview. Return to the editor terminal that built it. Run sapling preview "
            "--status in the study folder. If the inputs or tools changed, rerun sapling preview."
        )
    require(result.returncode == 0 and info.get("status") == "COMPLETE",
            "Preview incomplete. Check sapling preview --status in the study folder.")
    require(info.get("purpose") == "DUMMY" and info.get("final") is False,
            "This exercise accepts a non-final dummy preview only.")
    return info


def check(root):
    require((root / "out/preview/latest.json").is_file(),
            "Choose the example folder containing sap.qmd after the preview has run.")
    info = preview(root, "--status")
    parameters = info["parameters"]
    run = info["run"]
    require(info["study"] == "SYNHTN01" and re.fullmatch(r"[0-9]{17}-[A-Za-z0-9]{6}", run),
            "Expected the fictional SYNHTN01 example and its run ID.")
    require(parameters["seed"] == 20260101 and parameters["perArm"] == 50,
            "Use the default example with seed 20260101 and 50 people per arm.")
    print("SYNHTN01 | DUMMY DATA | Run", run)
    copy = root / "out/preview/runs" / run / "study"
    require((copy / "sdtm/DUMMY.md").is_file(), "Missing dummy marker. Stop and inspect the study.")
    table = "T14_3_1"
    trace = preview(root, "--trace", table, "--snapshot", run)
    require(trace["run"] == run and trace["trace"]["output"] == table,
            "The table and the active preview differ. Copy a current trace.")
    analyses = trace["trace"]["analyses"]
    means = [a for a in analyses if a["id"] == "T14_3_1_CHG_SUMM"]
    require(len(means) == 1 and means[0]["dataset"] == "ADVS"
            and means[0]["variable"] == "CHG" and means[0]["population"] == "ITT",
            "Inspect the population and variable for the change summary.")
    ard = copy / "out/ard/t14_3_1.csv"
    require(ard.is_file(), "Use the R example from START-HERE.md. This check needs its ARD.")
    with ard.open(encoding="utf-8-sig", newline="") as file:
        records = list(csv.DictReader(file))

    def cell(analysis, operation):
        found = [r for r in records if r["analysis_id"] == analysis
                 and r["op_id"] == operation and r["colname"] == "Placebo"]
        require(len(found) == 1, f"Expected one Placebo cell for {analysis} / {operation}.")
        return found[0]

    # Recompute the mean without taking CHG, the denominator or the sum from Sapling.
    fixture = Path(__file__).resolve().parents[1] / "practice/synhtn01-placebo.csv"
    with fixture.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    require(len(rows) == 50 and sorted(int(d["row"]) for d in rows) == list(range(1, 51)),
            "Check the 50 practice rows for missing or duplicate keys.")
    visits = [d for d in rows if d["AVAL"]]
    require(all(d["selected"] == ("1" if d["AVAL"] else "0") for d in rows),
            "The practice file has inconsistent selection flags.")
    changes = [int(d["AVAL"]) - int(d["BASE"]) for d in visits if d["BASE"]]
    counts = (len(rows), len(visits), len(changes))
    require(counts == (50, 44, 43) and sum(changes) == 52,
            "The practice rows have changed. Check missing baselines and readings.")
    saved = (
        float(cell("T14_3_1_N", "COUNT_1_n")["raw"]),
        float(cell("T14_3_1_V_SUMM", "CONT_SUMM_1_n")["raw"]),
        float(cell("T14_3_1_CHG_SUMM", "CONT_SUMM_1_n")["raw"]),
    )
    require(counts == saved, "Counts differ. Check the release, inputs and selected records.")
    mean = sum(changes) / len(changes)
    result = cell("T14_3_1_CHG_SUMM", "CONT_SUMM_2_Mean")
    require(math.isclose(float(result["raw"]), mean, rel_tol=0, abs_tol=1e-12)
            and result["formatted"] == f"{mean:.1f}",
            "Mean differs. Check the operation, arm and unrounded result.")
    report = info["summary"]
    require(report["tables"] > 0 and report["numeric"] > 0 and report["missing"] == 0,
            "Check the preview dashboard and any missing result cells.")
    print(f"Table 14.3.1 | Placebo | {counts[0]} assigned | {counts[1]} readings | {counts[2]} changes")
    print(f"Sum {sum(changes)} | Mean {mean:.8f} | Display {mean:.1f} mmHg")
    print(f"Dashboard | {report['numeric']} matches | {report['missing']} missing cells")
    print("LAB PASS | One descriptive mean checked. Model review remains open. Never final.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("From the lab root run python3 tools/check_preview.py MyFirstStudy")
    try:
        check(Path(sys.argv[1]).resolve())
    except (OSError, KeyError, TypeError, csv.Error, ValueError) as error:
        sys.exit(f"LAB CHECK | {error}")
