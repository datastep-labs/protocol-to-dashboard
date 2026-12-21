# Public teaching data

The lab reads 13 SDTM domains from the [PhUSE CDISC pilot at revision 8a2c15d](https://github.com/phuse-org/phuse-scripts/tree/8a2c15d843a88f01299904b8aae0a7cbd5cf3239/data/sdtm/cdiscpilot01) (MIT licence). It uses the public **cdiscpilot01** example.

Run `bash tools/get-data.sh` from the lab root. The script downloads the original transport files unchanged and checks their bytes against [the lab manifest](../../tools/pilot.sha256). It leaves an existing file in place if its contents differ and reports `DATA CHECK`. Inspect the source or try a fresh lab folder. Keep your own data elsewhere.

For the fictional blood pressure example, use the [practice file](../../practice/synhtn01-placebo.csv) instead.
