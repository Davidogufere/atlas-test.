"""Read walking routes from a CSV file."""

import csv

def routes(stream):
    return list(csv.DictReader(stream))
