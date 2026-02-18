import urllib.request, json
from datetime import datetime, timedelta

base = 'http://127.0.0.1:8000'

def post(path, obj):
    data = json.dumps(obj).encode()
    req = urllib.request.Request(base + path, data=data, headers={'Content-Type':'application/json'})
    with urllib.request.urlopen(req, timeout=5) as r:
        return r.getcode(), json.loads(r.read().decode())

if __name__ == '__main__':
    # create user
    user = {'name':'Smoke Tester','wake_time':'07:00','sleep_time':'23:00'}
    code, body = post('/users', user)
    print('POST /users', code, body)
    user_id = body.get('id') if isinstance(body, dict) else None

    # create time log
    start = datetime.utcnow()
    end = start + timedelta(hours=1)
    log = {
        'user_id': user_id,
        'activity': 'coding',
        'start_time': start.isoformat(),
        'end_time': end.isoformat()
    }
    code, body = post('/log_time', log)
    print('POST /log_time', code, body)

    # get insights
    code, body = post(f'/insights/{user_id}', {})
    print(f'POST /insights/{user_id}', code, body)
