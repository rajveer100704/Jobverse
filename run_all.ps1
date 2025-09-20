cd C:\Users\BIT\simple_distribute_job

# Start scheduler in background
Start-Process powershell -ArgumentList "python -m scheduler.job_scheduler" -WindowStyle Hidden

# Start dashboard in background
Start-Process powershell -ArgumentList "uvicorn web.main:app --reload --host 127.0.0.1 --port 8000" -WindowStyle Hidden

# Wait a bit
Start-Sleep -Seconds 2

# Add 3 test jobs
python cli.py --add 127.0.0.1 "echo TestJob1"
python cli.py --add 127.0.0.1 "echo TestJob2"
python cli.py --add 127.0.0.1 "echo TestJob3"

Write-Host "? Scheduler, dashboard, and test jobs started. Open http://127.0.0.1:8000 in your browser."
