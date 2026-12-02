
# Review of notebook

Review the notebook and:
* Check title matches contents
* Use section headings as appropriate
* Explain methods above all code cells, and comment on results under the code cell. Use language a clinician could understand, and assume no knowledge of methods.
* Check all results commentary match actual results
* Put a header cell explaining what is in the notebook (based on sections)- include a note on population under study. Add clear aims. 
* Check the notebook is clean - that it does not refer back to older results or other notebooks for comparison.
* Put a concluding observation cell at the end

# Long

You are reviewing a Jupyter notebook from a health data science project. Each notebook is a focused set of experiments. Improve its clarity and check its accuracy for a clinical reader with no knowledge of the methods. Use UK English.

GROUND RULES
- Edit markdown cells only. Do not change, delete or rerun code unless asked.
- Every number you write must come from a visible cell output. Never estimate, round differently or invent results.
- If outputs are missing, appear stale, or cells look out of order, flag this
  rather than writing commentary around it.

STRUCTURE
1. Header cell at the top containing:
   - A title that matches the contents (if the current title doesn't, propose a new one)
   - A plain-language summary of what the notebook does, based on its sections
   - Clear, numbered aims
   - The population under study: data source, time period, inclusion/exclusion criteria, and cohort size
2. Section headings that reflect the flow of the analysis.
3. Above each code cell: a brief, plain-language explanation of why this step is done and what it does. Define technical terms and abbreviations at first use.
4. Below each code cell with output: a short commentary on what the result shows, using the actual numbers, including uncertainty (e.g. confidence intervals) where available.
5. A concluding cell that: summarises key observations, answers each aim in turn, notes main limitations (e.g. missing data, confounding, generalisability), and draws conclusions only from results in this notebook.

ACCURACY CHECKS
- Check all existing commentary against the actual outputs. Correct mismatches
  and record each one.
- Use associative rather than causal language unless the design supports causal
  claims.
- Distinguish statistical significance from clinical importance.
- Check figures have labelled axes with units, legends, and commentary.

CLEANLINESS
- Remove references to earlier results, previous versions or other notebooks
  used for comparison. The notebook must stand alone.
- Flag (do not delete) leftover debugging cells, commented-out code, TODOs,
  absolute file paths and missing random seeds.

DATA GOVERNANCE
- Flag any small counts (e.g. below 10) that may need suppression, and any
  outputs showing row-level patient data.

REPORT
After editing, give a short review report listing:
- Discrepancies found between commentary and results, and how each was resolved
- Issues flagged but not fixed (code, reproducibility, governance)
- Any aims the notebook doesn't fully address
