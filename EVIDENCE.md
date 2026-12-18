# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: df24e72aa60f7f7d1ca44aa592b0e21e9d47f534
- Reused lab files, tests and examples: batch_calculator.py, batch_runner.py, calculator.py, check.sh, ci.yml, Dockerfile, EVIDENCE.md, exam.uraz, math_exam.py, README.md, REQUIREMENTS.md, requirements-dev.txt, test_batch_calculator.py, test_calculator.py, watch_deployment.py, .gitignore, .Rhistory
- Feature branch and PR: [name, URL and saved PR file in evidence/]
Name: coursework
URL: github.com/chloe-keys/calculator/tree/coursework
- Self-review: [what you checked in the diff and the outcome]
///////////////

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: 
Rs: R1, R2
File: test_batch_calculator.py
Function: test_procession_calculation()
- Expected result and actual failure: "OK", 5, "" would have been returned if the test was successful, however error code 'NotImplementedError' was received.
- Before/fix commits: 
Before: f7bba4b840e840d38a071dff08adec476aa89499
After: 1536666fea03f2d3a921aeeb071fbd1d30d0bcd9
- Failing/passing local runs:
Command: pytest
Failing outcome: NotImplementedError
Failing log path: evidence/local-before.txt
Passing outcome: "OK", 5, ""
Passing log path: evidence/local-after.txt
- Failing/passing CI runs: 
Failed CI URL: https://github.com/chloe-keys/calculator/actions/runs/49415155847
Failed CI hash: f7bba4b
Failure file path: evidence/ci-before.pdf
Passing CI URL: https://github.com/chloe-keys/calculator/actions/runs/49530303928
Passing CI hash: 1536666
Passing file path: evidence/ci-after.pdf
- CI diagnosis:
Event: push to main
Runner: ubuntu-latest
Job: tests
Failed step: run the tests
- Cause and implementation fix: The problem was I had no yet implemented process_calculation so I implemented it, which fixed the problems.

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
Path: check.sh
- Prerequisites and hook installation: [commands or README reference]
README.md URL: https:///github.com/chloe-keys/calculator/blob/main/README.md
- Blocked commit attempt: [short transcript, base commit and working-tree state]
Failed commit output path: evidence/pre-commit-stops-commit.txt
- Permitted commit after the fix:
Allowed commit output path: evidence/pre-commit-allows-commit.txt
Hash: e582c2f643b594496760f7108dfcd19623b904fa
- Hook limitations and independent CI checks: [your explanation]

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
- Python version and Docker environment: [what you used]

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
