# Python-Calculator-Test

Berkay's standalone integer calculator exercises external repository repair
with FailLens AI. The subtract function in calculator.py deliberately adds
its arguments. For 9 minus 4 it returns 13, while the correct result is 5.
Leave this defect in place for the Auto-Fix trial.

## Run locally

Use Python 3.11 or newer in a virtual environment from the project root.

```sh
python -m pip install -r requirements.txt
python -m pytest -v --junitxml=pytest.xml
```

Expect one subtraction failure and two passing tests for addition and
multiplication. On each push, GitHub Actions runs the suite and attempts
to upload pytest.xml as the pytest-report artifact even when pytest fails.
