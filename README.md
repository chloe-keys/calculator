A Python 3 calculator used from the Terminal, built step by step in SCCM4910.
## What it will do
Add, subtract, multiply and divide two numbers; display the result.
## How to run it
From Week 3: python3 calculator.py
Enter the first number, operator (+ - * /), then second number.
The program prints Result: followed by the answer.

## Coursework

The extension I am making to the calculator allows a batch of calculations in a CSV file to be processed at once. 
The batch calculator must continue to process calculations even if a previous calculation contains an error such as invalid operator or division by zero.
I am reusing the python file I used to make the original calculator (calculator.py) and the file used to test it (test_calculator.py).
I am also using the lab supplied continuous integration, deployment and release yml files.

## How to run batch runner
In the terminal use the command "python3 batch_runner.py inputData results.csv", where inputData is replaced by a CSV file containing the desired calculations and results.csv is a csv file where you would like the results to be stored.

## Hook setup

Give git permission to execute the hook by running this command in the terminal: "chmod +x hooks/pre-commit"
Tell git to look inside your hooks folder rather than inside .git/hooks using this command: "git config core.hooksPath hooks"

## Reuse acknowledgements

I am reusing the calcualtor.py, test_calculator.py, ci.yml  and check.sh files created in lab tasks.
The data folder was provided by teachers.

#AI-use declaration

I have not used AI for any coding or writing elements of the project. I have only used AI to explain the brief given to us in clearer wording.