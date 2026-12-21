# Your first dashboard

Start at the folder containing this file. You will make a dashboard, check a mean by hand and leave a question for a reviewer. **All results here are fictional.** To try the table without installing software, open the [interactive exercise](https://sapling-sap.pages.dev/lab.html).

## 1. Check the workspace

In a Codespace wait for **Ready. Open START-HERE.md.** If setup reports a problem, read `~/.sapling-lab/setup.log`. On your computer, use the [local setup](README.md#open-the-coding-lab). Review the files and any workspace trust prompt before you proceed.

For a first run without AI, verify **Sapling › AI › Provider** is `none` and **Sapling › AI › Prepare** is off in Settings before opening a plan. The lab container sets both. On your computer look up `sapling.ai.provider` and `sapling.ai.prepare`. Other settings can allow background requests as a plan opens.

Select **Terminal → New Terminal** and run these lines in order.

```sh
node --version
sapling doctor
```

Look for Node 22.18 or newer and **DOCTOR: OK**. Check any lines about R, Python, the browser and DataStep Studio for R. You can skip the optional SAS connection. If `sapling` is missing, verify both extensions are enabled in this window and open a **new** terminal.

## 2. Build a fictional dashboard

**Question to keep in mind** — If the column heading says 50, must every mean use 50 observations?

Run this once in the lab root. It creates `MyFirstStudy/`. The supplied plan specifies the analysis. Sapling makes dummy source data, derives the analysis datasets (ADaM), produces tables, listings and figures (TLFs), and checks the dashboard. R runs through DataStep Studio for R. The last flag generates SAS programs for reading offline.

```sh
sapling preview --example MyFirstStudy --sas-programs
cd MyFirstStudy
sapling preview --status
```

**Checkpoint.** Look for `SAPLING PREVIEW COMPLETE` and `DUMMY DATA`. In the example with seed 20260101 and 50 people per arm, the run produced 3 ADaM datasets, 9 tables, 2 listings and 2 figures. The dashboard matched 570 numeric cells. **SAS generated only** means SAS has yet to run.

Open the printed `index.html` in a browser. In a remote workspace, a path on the remote computer may not open locally. You can follow the same rows in the [browser exercise](https://sapling-sap.pages.dev/lab.html) and check your own files in the terminal.

1. In **Results**, open **14.3.1**. The first highlighted cell may be the p-value.
2. Under **Change from baseline to Week 12**, select **Placebo → Mean**, displayed as **1.2**. Find the count above it.
3. In **Result trace**, open **Result identifiers**. Record **Raw value**, **Operation** and **Snapshot** (your run ID). Which population and variable produced it?
4. In the terminal, still in `MyFirstStudy/`, read the whole table trace.

```sh
sapling preview --trace T14_3_1
sapling show T14_3_1
```

Find `T14_3_1_CHG_SUMM` in the trace. It summarises `ADVS.CHG` in the intention-to-treat population (`ITT`). Use `T14_3_1` with `show` because the table contains the analysis. The model comparison has its own ID and a different question.

## 3. Check a number

Go back to the lab root. The checker reads the latest preview, checks that the table trace belongs to that run, and recomputes the mean from [50 saved practice rows](practice/synhtn01-placebo.csv).

```sh
cd ..
python3 tools/check_preview.py MyFirstStudy
```

The run ID varies. Compare the next lines.

```text
Table 14.3.1 | Placebo | 50 assigned | 44 readings | 43 changes
Sum 52 | Mean 1.20930233 | Display 1.2 mmHg
Dashboard | 570 matches | 0 missing cells
LAB PASS | One descriptive mean checked. Model review remains open. Never final.
```

**Try to disprove the result.** In the CSV, `row` is an exercise number, `selected` marks a selected Week 12 record, `BASE` is the baseline value and `AVAL` the visit value. Find rows 3 and 14. Which can contribute to the Week 12 reading count? Which can contribute to change?

<details>
<summary>Show the reasoning and the error that rounding hides</summary>

Row 3 has a reading of 167 and no baseline. Row 14 has no selected visit. Among 50 people, six lack a selected reading. Of the 44 with a reading, 43 also have a baseline. Add the 43 differences (visit minus baseline) to get 52.

Dividing 52 by 44 gives 1.181818…, which also displays as 1.2. The count and unrounded result expose the error. This check compares a saved projection with one output. It does not validate the derivation of the visit, the model, or any study conclusion.

</details>

To recompute from your **own ADVS dataset**, follow the [DataStep Studio for R exercise](https://datastep-studio-r.pages.dev/docs/sapling.html). For a trace to share with a colleague, use the [review note in the book](https://protocol-to-dashboard.pages.dev/start/trace-a-number/).

## 4. Start from a public protocol

This is a **separate exercise**. Stay in the lab root. The script checks or downloads approximately 97 MiB of [public pilot data](data/sdtm/SOURCE.md). The protocol file uses CDISC's Unified Study Definitions Model (USDM). Here you start with the question of what belongs in the plan.

```sh
bash tools/get-data.sh
sapling new pilot --protocol protocol/usdm.json --sdtm data/sdtm --no-open
cd pilot
sapling round --note "First draft from the public protocol"
sapling next --n 1
```

Look for **DATA PASS** with 13 domains, **SAPLING CHECK PASS**, then **NOT READY**. In Sapling 0.20.1 the first draft scored 85/100 with 22 open decisions. Compare the listed items if your score differs. A passing compiler checks the structure of the plan. Only a statistician can judge its decisions.

Open `pilot/sap.qmd` in Explorer. Read the first missing-data question alongside the protocol. Which words support a rule? If the protocol is silent, leave the question open. A code suggestion cannot choose a statistical assumption.

Continue with [the first draft](https://protocol-to-dashboard.pages.dev/sap/new-study/) or [the human and agent workflow](https://sapling-sap.pages.dev/explanation/agentic-workflow.html).

## When a checkpoint differs

| What you see | Check this first |
| --- | --- |
| The study folder already exists | For an existing run, enter its folder and use `sapling preview --status`. For a new run, choose a fresh name and use it in the checker too. |
| You chose **Try the SAP-to-Dashboard Example** | The editor creates `sapling-dashboard-example`, possibly with a suffix. Use its folder name as the checker's argument. The separate **Open the Sample Study** exercise has only 30 people per arm. |
| `LAB CHECK` or a stale trace | In the editor that created the example, go back to `MyFirstStudy` and run `sapling preview --status`. Different Node.js versions can make the same study appear stale. If the inputs or tools changed, rerun `sapling preview` there. Use the new run ID. Leave the old run intact. |
| `DATA CHECK` | A pilot file differs. Verify the source or download the lab to a fresh folder. Keep the existing file for diagnosis. |
| Dashboard checks pass and decisions remain | Record what was checked, what is unresolved and who must decide. Never mark the dummy run final. |

When finished in a Codespace, save any work you want to keep, then [stop the Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace). [Storage may still count toward billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces).
