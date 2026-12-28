# site-monitor

A small Python script that checks whether websites are available. It reads URLs from a file, prints the response code and time for each one, and appends every check to a CSV file.

**Stack:** Python 3, requests, Docker, GitHub Actions.

## Usage

1. Put one URL per line in `urls.txt`.
2. Install dependencies and run:

```
python -m pip install -r requirements.txt
python monitor.py
```

Example output:

```
URL                                            Code  Time, ms
-------------------------------------------------------------
https://www.python.org                          200       137
https://nonexistent.invalid                     ERR         -  Unreachable : no connection
```

Timeouts and connection errors do not stop the script: the URL is marked as unreachable and the check continues. Every result is appended to `results.csv` (date, url, status, time in ms).

## Scheduled runs

A GitHub Actions workflow (`.github/workflows/monitor.yml`) runs the check every hour and can also be started manually from the Actions tab. The `results.csv` of each run is saved as the `results-csv` artifact of that run.

## Docker

```
docker build -t site-monitor .
docker run --rm site-monitor
```

The CSV file is written inside the container and is removed together with it.