#!/bin/bash
locust -f benchmarks/locustfile.py --host=http://localhost:8000
