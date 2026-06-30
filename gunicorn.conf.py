# gunicorn.conf.py

bind = "0.0.0.0:8000"

workers = 4

worker_class = "sync"

timeout = 30

keepalive = 5

loglevel = "debug"

accesslog = "-"
errorlog = "-"

capture_output = True
enable_stdio_inheritance = True