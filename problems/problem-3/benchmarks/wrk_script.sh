#!/bin/bash
wrk -t4 -c100 -d30s http://localhost:8000/items
