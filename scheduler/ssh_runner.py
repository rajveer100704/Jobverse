import subprocess

def ssh_execute(host, command, username=None, password=None, key_file=None):
    # For simplicity, execute locally; replace with SSH in production
    result = subprocess.run(command, shell=True, check=True, capture_output=True)
    return result.stdout.decode()
