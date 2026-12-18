When creating the test-batch-calculator file, I intially tested that it returned an error since process_calculation hadn't even been implemented yet.
To do this, I asserted that a simple addition calculation gave the correct answer, and made sure NotImplementedError was returned since the calculation shouldn't have been able to be performed.
To fix this error, I implemented the process_calculation function.

To test process-calculation was correct I included several tests in test-batch-calculator.
First, I passed in data that only contained one error per calculation. One for each of the required error codes, for example 'power' as an invalid operator, 'a' as an invalid number and '0' as an invalid divisor.
I also passed in data that had no errors, but had decimals and negatives, to ensure the calculator could handle them.
Finally I passed in data with multiple types of error per calculation to ensure the priority order was followed and the error code of the highest priority was returned only.

To test that my pre-commit worked, I purposefully broke my calculator script by changing the addition function to subtract.
I then tried to commit this broken script, and I received a message stating pre-commit checks had failed. This proved pre-commit was a success.
I fixed the script and tried to commit again. This time I received a message stating pre-commit checks had passed. The commit was a success. Therefore pre-commit is functioning.

After and during each of the steps of this porject, I pushed to my feature branch on github. I then made a pull request to main, and if the ci.yml showed no errors then I merged. This ensured consistency between local and CI.
