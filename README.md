# From Protocol to Dashboard

**A table says 50 people received placebo. Why did only 43 contribute to the mean?** Follow one fictional result from its source rows to Sapling's dashboard, check it yourself, then try a separate public protocol.

[Start in the browser](https://sapling-sap.pages.dev/lab.html) · [Run the lab in VS Code](START-HERE.md) · [Read the book](https://protocol-to-dashboard.pages.dev/) · [Open the manual](https://sapling-sap.pages.dev/get-started.html)

| Choose your first task | What you will do | What you need |
| --- | --- | --- |
| [Inspect a result](https://sapling-sap.pages.dev/lab.html) | Look for a missing baseline and catch an error that rounding hides | A browser. No account or installation |
| [Rebuild the dashboard](START-HERE.md#2-build-a-fictional-dashboard) | Start with a statistical analysis plan (SAP), run R, inspect the analysis datasets and tables, verify a result | The lab in VS Code locally or in a Codespace |
| [Check the result in R](https://datastep-studio-r.pages.dev/docs/sapling.html) | Run a short calculation, compare it with pharmaverse's admiral and read the batch log | R and DataStep Studio for R |
| [Draft a plan](START-HERE.md#4-start-from-a-public-protocol) | Compile the CDISC pilot protocol and separate the next coding task from the next human decision | The lab and the public pilot files |

## Open the coding lab

**On your computer**, choose **Code → Download ZIP**, extract the archive and open the folder containing [START-HERE.md](START-HERE.md). Install [VS Code](https://code.visualstudio.com/), [Sapling SAP](https://marketplace.visualstudio.com/items?itemName=datastep-labs.sapling-sap), [DataStep Studio for R](https://marketplace.visualstudio.com/items?itemName=datastep-labs.datastep-r), Node.js 22.18+, Python 3 and R 4.4+. The dashboard check needs a Chrome-compatible browser. [Check the setup](START-HERE.md#1-check-the-workspace) before opening a plan.

**In a hosted VS Code workspace**, read the [container settings](.devcontainer/devcontainer.json) and [setup script](.devcontainer/setup.sh) first. Setup installs system libraries, R and Python packages, a headless browser, the optional Claude Code CLI and public pilot files. The template turns off Sapling's model requests. No AI login or SAS server is needed for the exercises.

[Open in GitHub Codespaces](https://codespaces.new/datastep-labs/protocol-to-dashboard) with a GitHub account. Check [compute and storage charges](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces) before you create one. When finished, save any work you want to keep and [stop the Codespace](https://docs.github.com/en/codespaces/developing-in-a-codespace/stopping-and-starting-a-codespace). Stored data can continue to count toward billing.

## Two studies, two questions

| Folder or source | What it contains |
| --- | --- |
| `MyFirstStudy/` | Fictional study SYNHTN01. The SAP is supplied. The preview creates dummy data, then derives the analysis datasets and results. |
| [practice/synhtn01-placebo.csv](practice/synhtn01-placebo.csv) | A saved projection of that example. The [exercise](START-HERE.md#3-check-a-number) explains all four columns. |
| [tools/check_preview.py](tools/check_preview.py) | A read-only check of your run, its trace and one table against the saved rows. Uses the Python standard library. |
| [protocol/usdm.json](protocol/SOURCE.md) | The CDISC pilot's structured protocol from CDISC 360i (MIT licence). It starts a **different** study in `pilot/`. |
| [data/sdtm/](data/sdtm/SOURCE.md) | Public CDISC pilot SDTM transport files from PhUSE (MIT licence). Downloaded and verified on demand. |

Use the supplied training materials only. Keep real study files and credentials outside this lab. A dummy preview can never be final.

© 2026 DataStep Labs. The data licences apply to the source material identified above. The book has separate terms.
