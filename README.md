Calculator

This calculator will be able collect inputs from users and perform the given arithmetic equation to be able to output a correct answer.

This calculator must be able to process basic addition, subtraction, multiplication and division calculations and return an answer error status and error code if an error has arisen.

Run: ./run.sh
Run: ./run, entering 6 * 7 should give back 42.0, use ctrl + c to exit.

To test run ./check.sh, this should return 6 passed tests and echo $? should give an exit status 0

The newly added process calculation function will receive an inputted calculation and return the result or an error code with an error description.

To activate the environment that contains pytest, run source /opt/python-venv/sccm-4910/bin/activate

Software requirements:
Python version = 3.12.3
Docker environment = 4.9.3
A github account
Access to pytest or the SCCM environment
Access to a linnux terminal

To prepare the project, you must first enter the calculator repository using cd ~/h-drive/calculator and open the sccm environment as stated above.

The pre commit hook should be included in the .github/hooks/ folder and run automatically when a commit is made.

To build the docker image enter, docker build -t calculator:cw-version
To run the docker container enter, docker run -rm calculator:cw-version

To run the smoke test, enter python3 smoke_test.py

Between the original lab calculator, I have added a batch calculator with a process_calculation function which can process 2 inputs and an operation.
I have also added a test for it which is included in the check.sh program.
A pre commit hook has been added which will run any time a commit is made and block any commits which do not pass the tests.
I have added a smoke test which is used to test the new function against a set of calculations which test every part of process_calculation.
This has been packaged in a docker container and released on GitHub.
Reused files from the lab work include, calculator.py, check.sh, Dockerfile, exam.py, exam.uraz, importlib, math, math_exam.py, re, REQUIREMENTS.md, requirements-dev.txt, run.sh, test_calculator.py, .gitignore, .Rhistory, the data folder, the __pycache__ folder, the .git folder, the .pytest_cache folder

No generative AI was used to create any of my code added in the lab work or coursework.