from fastapi.testclient import TestClient
from main import app
from datetime import datetime, timedelta

client = TestClient(app)

# create user
user = {'name':'Smoke Tester','wake_time':'07:00','sleep_time':'23:00'}
resp = client.post('/users', json=user)
print('POST /users', resp.status_code, resp.json())
user_id = resp.json().get('id')

# create time log
start = datetime.utcnow()
end = start + timedelta(hours=1)
log = {
    'user_id': user_id,
    'activity': 'coding',
    'start_time': start.isoformat(),
    'end_time': end.isoformat()
}
resp = client.post('/log_time', json=log)
print('POST /log_time', resp.status_code, resp.json())

# insights
resp = client.post(f'/insights/{user_id}', json={})
print(f'POST /insights/{user_id}', resp.status_code, resp.json())
