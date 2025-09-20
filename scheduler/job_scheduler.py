import os, json, itertools, logging
from scheduler.worker import run_job, JobFailedException
from scheduler.db import JobDB

MAX_WORKERS = int(os.getenv('MAX_WORKERS', 3))
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
logging.basicConfig(filename='scheduler.log', level=getattr(logging, LOG_LEVEL), format='%(asctime)s - %(levelname)s - %(message)s')

with open('config/scheduler_config.json') as f:
    config = json.load(f)

db = JobDB()
MAX_RETRIES = 3
workers_cycle = itertools.cycle(range(MAX_WORKERS))

# Add jobs from config if not already
for job in config.get('job_list', []):
    db.add_job(job['host'], job['command'])

jobs = db.fetch_pending()
for job_id, host, command, status, retries in jobs:
    worker_id = next(workers_cycle)
    success = False
    for attempt in range(retries, MAX_RETRIES):
        logging.info(f'Worker {worker_id} starting job {job_id} on {host}, attempt {attempt+1}')
        try:
            run_job(host, command)
            logging.info(f'Job {job_id} completed successfully')
            db.update_job(job_id, status='COMPLETED', retries=attempt+1)
            success = True
            break
        except JobFailedException as e:
            logging.error(f'Job {job_id} failed on attempt {attempt+1}: {e}')
            db.update_job(job_id, retries=attempt+1)
    if not success:
        logging.error(f'Job {job_id} failed permanently after {MAX_RETRIES} attempts')
