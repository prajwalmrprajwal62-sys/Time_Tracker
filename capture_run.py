import subprocess, sys, time, urllib.request, os

PY = sys.executable
server_log_path = 'server.log'
smoke_out_path = 'smoke_out.log'
smoke_err_path = 'smoke_err.log'

with open(server_log_path, 'wb') as server_log:
    proc = subprocess.Popen([PY, '-m', 'uvicorn', 'main:app', '--host', '127.0.0.1', '--port', '8000'], stdout=server_log, stderr=subprocess.STDOUT)
    try:
        # wait for server to become available
        up = False
        for i in range(20):
            try:
                r = urllib.request.urlopen('http://127.0.0.1:8000/docs', timeout=1)
                up = True
                break
            except Exception:
                time.sleep(0.5)
        if not up:
            print('Server did not start within timeout; see server.log')
        # run smoke_test.py
        with open(smoke_out_path, 'w', encoding='utf-8') as out, open(smoke_err_path, 'w', encoding='utf-8') as err:
            r = subprocess.run([PY, 'smoke_test.py'], stdout=out, stderr=err, timeout=30)
    except Exception as e:
        print('Error during test run:', e)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except Exception:
            proc.kill()

# Print collected outputs
print('\n=== smoke_out.log ===')
if os.path.exists(smoke_out_path):
    print(open(smoke_out_path, 'r', encoding='utf-8').read())
else:
    print('(no smoke_out.log)')

print('\n=== smoke_err.log ===')
if os.path.exists(smoke_err_path):
    print(open(smoke_err_path, 'r', encoding='utf-8').read())
else:
    print('(no smoke_err.log)')

print('\n=== server.log (tail 200 lines) ===')
if os.path.exists(server_log_path):
    lines = open(server_log_path, 'r', encoding='utf-8', errors='ignore').read().splitlines()
    for l in lines[-200:]:
        print(l)
else:
    print('(no server.log)')
