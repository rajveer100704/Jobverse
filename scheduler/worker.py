from scheduler.ssh_runner import ssh_execute

class JobFailedException(Exception):
    pass

def run_job(host, command):
    try:
        output = ssh_execute(host, command)
        print(f"[{host}] Output: {output.strip()}")
    except Exception as e:
        raise JobFailedException(e)
