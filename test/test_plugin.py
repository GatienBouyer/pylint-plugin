from pathlib import Path
from pylint.testutils import FunctionalTestFile, LintModuleTest

# https://pylint.readthedocs.io/en/stable/development_guide/contributor_guide/tests/writing_test.html#writing-config-functional-tests

def test():
    for test_file in Path(__file__).parent.glob("data/*.py"):
        lint_test = LintModuleTest(FunctionalTestFile(test_file.parent, test_file.name))
        lint_test.setUp()
        lint_test.runTest()

