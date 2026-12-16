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

- Starting commit: 3a2d3575415db80a77d04aec8dad1abc1c6278c0
- Reused lab files, tests and examples: Reused tests include the pytest function and it's implementation / the calculator and test_calculator.py scripts are referenced in my new scripts / The yamal file used for continuous integration is reused from the calculator directory
- Feature branch and PR: The branch I am using is named coursework, url = https://github.com/KaiHarrison08/calculator/tree/coursework
- Self-review: New files have been added to the repository in the new coursework branch

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: The test was to implement the function from batch_calculator into a new script and run a set of parameters through it to ensure that it was running correctly.
- Expected result and actual failure: The expected result from the parameters ("multiply", "4", "3") was ("OK", "12.0", ""), however the actual result was a NotImplementedError
- Before/fix commits: d04fae3208e95f17f9ad07715cdb6f60f12f4906
- Failing/passing local runs: The commands (python3 -m pytest -v > evidence/local-after.txt 2>&1) and (cat evidence/local-after.txt) were used to run the tests which initally gave 6 passes and 1 fail (the fail being the test from batch_calculator.py), after the fix all 7 tests were passed.
- Failing/passing CI runs: The url for the CI run before the fix is = https://github.com/KaiHarrison08/calculator/actions/runs/45422318795/job/138544882536 and the url from after the fix is https://github.com/KaiHarrison08/calculator/actions/runs/45424354198/job/138552145972, these have both been saved in the evidence folder alongside the corresponding hashes.
- CI diagnosis: Originally the CI merge failed due to the error raised in the test for the batch_calculator, I was required to fix this step before being able to merge the branch to main.
- Cause and implementation fix: I moved the raise of the error beneath the code that processed a calculation so it ran after the return and is not raised unless something fails with the function.

## 3. Repeatable checks and local hook

- Common check script: the script /h-drive/calculator/check.sh is run before a commit using the pre commit file in .git/hooks/pre-commit
- Prerequisites and hook installation: source /opt/python-venv/sccm-4910/bin/activate must be run as the environment contains pytest which is necessary for running check.sh, otherwise run pip install -U pytest to gain access to pytest
- Blocked commit attempt: git commit -m "Pre commit test 5" was run which returned two failed tests (intentionally placed within the code to check the hook) and blocked the commit, git status still showed that calculator.py needed to be committed to the main branch (screenshot of this in the evidence folder)
- Permitted commit after the fix: Once the change was fixed and I attempted to commit the file again the test was run passed and the working tree came up clean after git status was run, hash = 6abcf65a699537d436c37b9503821143ee762f9a
- Hook limitations and independent CI checks: the hook will only check errors specified within the test files meaning some logic errors can still be committed under the radar

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: running the image using podman run returned the output that is shown in the screenshot podmanRunOut.png in the evidence folder
- Container build/run commands and image tag: podman build -t eam:1.0.0 . and the image tag is 1.1.3
- Input/output transfer: the files enter the container through the file dockerfile1
- Mixed-run interpretation: Running the image using podman returned a set of correct answers to pair with the question set provided by exam.uraz
- Python version and Docker environment: python version = 3.12.3 docker environment = 4.9.3

## 5. Container checks in CI during developmentssssss

- Checked-out source commit and CI run: url = https://github.com/KaiHarrison08/calculator/actions/runs/48482813297 / hash = eb87cd7ed386a892a82407ecf12d396f499368f7 / the files are all submitted on moodle
- Test gate, image build and smoke-test outcomes: To build the smoke test, I created a file python that imported the process calculation function from batch_calculator.py as well as two variables of calculations and expected results which get compared and printed out when run. To build the image I followed the steps from the week 8 lab whilst replacing the related files with the ones I had modified.
- Smoke fixture and expected-output check: The inputted calculations for the smoke check were, [3, "+", 5], [4, "-", 1], [12, "*", 2], [16, "/", 4], [9, "/", 0], the expected outcomes were ("OK", 8, ""), ("OK", 3, ""), ("OK", 24, ""), ("OK", 4, ""), ("ERROR", "", "DIVISION_BY_ZERO")
- Failure handling: If a test fails the pre commit hook is still in place to stop the changes being committed to github.

## 6. Reproduction notes

- Checkout tested during development: a0c8e4cf3e170105cc21e80001d32148dfe970f5
- Documented setup and commands tried: README.md is within the calculator repository
- Outcome and any limitations: The batch calculator and its tests ran smoothly as well as the pre commit hook, however, the dockerfile and container did not run the smoke test I created.

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
