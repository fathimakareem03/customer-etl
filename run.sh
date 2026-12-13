#!/bin/bash
# Runs the whole ETL pipeline
set -e

echo "Starting ETL..."
py etl.py
echo "ETL finished."