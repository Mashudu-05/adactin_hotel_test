# Adactin Hotel Test Automation

This project is a Behavior-Driven Development (BDD) test automation suite for the Adactin Hotel application.

It uses:

- Python
- Behave
- Selenium WebDriver
- Allure Report

## Project Structure

```text
adactin_hote_test/
|-- behave.ini
|-- requirements.txt
|-- features/
|   |-- environment.py
|   |-- login.feature
|   |-- search.feature
|   \-- steps/
|       |-- login_steps.py
|       \-- search_steps.py
|-- pages/
|   |-- base_page.py
|   |-- login_page.py
|   \-- search_page.py
|-- reports/
|   |-- allure-results/
|   \-- allure-report/
\-- utils/
    |-- config.py
    |-- driver_factory.py
    \-- logger.py
```

## Prerequisites

Before running the project, make sure the following are installed:

- Python 3.10 or later
- Google Chrome
- Java Runtime Environment (required by the Allure command line tool)
- Allure CLI

## Install Dependencies

Open a terminal in the project folder:

```powershell
cd c:\adactin_hotel\adactin_hote_test
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install Python packages:

```powershell
pip install -r requirements.txt
```

## Configure Test Data

Update the application URL and credentials in [utils/config.py](utils/config.py):

```python
BASE_URL = "http://adactinhotelapp.com/"
USERNAME = "your_username"
PASSWORD = "your_password"
BROWSER = "chrome"
```

## Run the Test Suite

Run all features:

```powershell
python -m behave -f pretty
```

Run only the login feature:

```powershell
python -m behave features/login.feature -f pretty
```

Run only the search feature:

```powershell
python -m behave features/search.feature -f pretty
```

Because [behave.ini](behave.ini) is already configured with the Allure formatter, every Behave run writes result files into [reports/allure-results](reports/allure-results).

## Generate the Allure Report

After executing the tests, generate the HTML report with:

```powershell
allure generate reports/allure-results --clean -o reports/allure-report
```

The generated report will be available in [reports/allure-report](reports/allure-report).

## Open the Allure Report

To open the report in a local browser:

```powershell
allure open reports/allure-report --port 5252
```

Then open:

```text
http://127.0.0.1:5252
```

## Recommended Full Workflow

Use these commands in order:

```powershell
cd c:\adactin_hotel\adactin_hote_test
.\.venv\Scripts\Activate.ps1
python -m behave -f pretty
allure generate reports/allure-results --clean -o reports/allure-report
allure open reports/allure-report --port 5252
```

## Troubleshooting

### Chrome does not launch

- Make sure Google Chrome is installed.
- Make sure your Selenium and Chrome versions are compatible.
- If driver startup fails, update Chrome and rerun the tests.

### Allure command is not recognized

Install Allure CLI and verify it is on your system `PATH`.

Examples for Windows package managers:

```powershell
choco install allure
```

or:

```powershell
scoop install allure
```

### Allure report opens but shows old data

Regenerate the report with the `--clean` flag:

```powershell
allure generate reports/allure-results --clean -o reports/allure-report
```

### Tests fail at login

- Check the credentials in [utils/config.py](utils/config.py).
- Confirm the Adactin site is available.
- Rerun the login feature alone to isolate the issue.

## Current Features Covered

- Valid login
- Hotel search by location