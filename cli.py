import argparse
from scheduler.db import JobDB

db = JobDB()
parser = argparse.ArgumentParser(description='Distributed Job Scheduler CLI')
parser.add_argument('--add', nargs=2, metavar=('HOST','COMMAND'), help='Add a new job')
parser.add_argument('--list', action='store_true', help='List all jobs')
args = parser.parse_args()

if args.add:
    host, command = args.add
    db.add_job(host, command)
    print(f'Added job: {host} -> {command}')

if args.list:
    jobs = db.fetch_pending()
    for job in jobs:
        print(job)
