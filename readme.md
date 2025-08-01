# Locust Load Testing
This project uses [Locust](https://locust.io/) for load testing REST APIs.

# Installation
pip install locust

# Task Weighting
Use @task(n) decorator in your locustfile.py to control frequency:
@task(5)  # Runs 5x more often
@task(1)  # Runs less frequently

# Basic Run Command
locust -f locustfile.py --users 100 --spawn-rate 10 --run-time 5m 
    * users: Total virtual users to simulate
    * spawn-rate: Users added per second
    * run-time: Duration of test (e.g., 5m = 5 minutes)

