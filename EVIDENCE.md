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

- Starting commit: 0372dfe17eff434ce0125faf8ebcd5cea9754ea5
- Reused lab files, tests and examples: calculator.py, test_calculator.py, requirements-dev.txt, ci.yml, deployment.yml & release.yml
- Feature branch and PR: coursework, https://github.com/KyRec005/calculator/pull/5, evidence/pr-review.pdf
- Self-review: I managed to create the pull request with minimal problems. I did this by adding in extra code to the test_batch_calculator.py file to test the whole of the batch calculator fully. I had 2 minor syntax errors which were swiftly resolved. I then managed to push the altered files and create a pull request which is now merged with main.

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: R1-R3: calculation operations, division by zero and input validation, test_batch_calculator/test_process_calculation
- Expected result and actual failure: I expected process calculation to return the correct numerical answer based upon the supplied test cases, however the function was empty and therefore returned NotImplementedError
- Before/fix commits: Before: 8ef17831510cf452fc53bf7c17f0284d4ee8b573, after: a6a92b87f5a0f9a9c6dc2a07c82ac4e386777ec2
- Failing/passing local runs: python3 -m pytest -v was used to see if the local runs failed or passed, The evidence of this is in my evidence folder
- Failing/passing CI runs: https://github.com/KyRec005/calculator/actions/runs/49405266292 (before fix),https://github.com/KyRec005/calculator/actions/runs/49575263819 (after fix) , 8ef17831510cf452fc53bf7c17f0284d4ee8b573 (failed commit hash), a6a92b87f5a0f9a9c6dc2a07c82ac4e386777ec2 (fixed commit hash). I have presented two different CIs here. One of which was a failed one as there was no code in the batch_calculator.py. I then went into the file and added the nessecary code to make sure that the second commit worked perfectly and passed. 
- CI diagnosis: Pull/push request, ubuntu shell, tests, running the tests, these logs can be found in the evidence folder in files such as ci-before.txt
- Cause and implementation fix: batch calculator lacked any code to be able to perform the tests successfully. I then added in the needed code and completed the file for it to work

## 3. Repeatable checks and local hook

- Common check script: scripts/check.sh, this runs pytest with a set -euo pipefail, .github/workflows/ci.yml executes scripts/check.sh, local checks and CI checks match
- Prerequisites and hook installation: Commands for doing this included chmod +x scripts/check.sh scripts/pre-commit
- Blocked commit attempt: I broke the hook in batch_calculator.py by changing add(a, b) to be add(a, b) + 1. This caused a blocked hook, git commit -m "Test broken addition" > evidence/hook-blocked.txt 2>&1 || true and working-tree state
- Permitted commit after the fix: I reverted the changes from batch_calculator.py and committed this which git allowed and 17048a4
- Hook limitations and independent CI checks: Hooks are local which live in a hidden holder (.git). This means that git does not automatically enforce these. This allows developers to be able to bypass the hook using certain commands (such as git commit --no-verify). However a CI check runs on GitHub actions making sure that it is all checked

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: python3 batch_runner.py data/normal.csv evidence/native-normal-results.csv, python3 batch_runner.py data/mixed.csv evidence/native-mixed-results.csv and evidence/native-normal-results.csv, evidence/native-mixed-results.csv, evidence/native-mixed-stdout.txt, and evidence/native-mixed-stderr.txt 
- Container build/run commands and image tag: Commands include:docker build -t localhost/batch-calculator:latest, docker run --rm -v
- Input/output transfer: [The read only input bind (-v "$(pwd)/data:/data:ro,Z") is how files get inputted into the container, and the read-write output bind (-v "$(pwd)/evidence:/out:Z") is how files get out of the container
- Mixed-run interpretation: Processed 8 records: 4 succeeded, 4 failed, row 2 failed with status=ERROR and error_code=DIVISION_BY_ZERO and row 3 returned OK,20.0
- Python version and Docker environment: Python 3.12.3, podman version 4.9.3

## 5. Container checks in CI during development

- Checked-out source commit and CI run: dda252a , https://github.com/KyRec005/calculator/actions/runs/49626636309 evidence/contain/smoke-test-pass.png
- Test gate, image build and smoke-test outcomes: I ran scripts/check.sh which passed first try, along with a docker build that created the image cleanly. the containerised smoke test also passed without any errors
- Smoke fixture and expected-output check: data/normal.csv and data/mixed.csv, Record 2: DIVISION_BY_ZERO Record 4: UNKNOWN_OPERATION Record 5: INVALID_NUMBER Record 8: INVALID_NUMBER
- Failure handling: If the check.sh fails inside the tests job then the pytest will return a 1 causing the test to fail. This is because tests is required to check the status on main and gitHub blocks failed tests from merging. Additionally, if docker build fails then docker run will crash and any grep check will also fail to find the csv information (row, error code, summary line)

## 6. Reproduction notes

- Checkout tested during development: 4b15a5ad7665a18f19a223a2e5aa8a6619a775b8 - cloned fresh into /tmp/calc-clean-test
- Documented setup and commands tried: The commands used are listed in the README.md file
- Outcome and any limitations: There were very few limitations that I faced during this project. This was due to the startup, tests, native batch runs and container all ran smoothly with no problems. However the podman did cause some problems, neding the localhost/ image prefix. Overall the outcome was successfull

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
