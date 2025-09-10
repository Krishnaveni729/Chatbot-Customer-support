# Quick integration test script. Run while uvicorn app is running.
import httpx
BASE = "http://127.0.0.1:8000"

def run():
    c = httpx.Client(timeout=10)
    # Create ticket
    r = c.post(f"{BASE}/tickets/", json={"customer_name":"Alice","subject":"Can't login","description":"I get an error when logging in"})
    print('create', r.status_code, r.json())
    ticket = r.json()
    tid = ticket['id']

    # Chat (ask about password reset)
    r = c.post(f"{BASE}/chat/", json={"message":"How do I reset my password?","ticket_id": tid})
    print('chat', r.status_code, r.json())

    # Update ticket (agent response)
    r = c.put(f"{BASE}/tickets/{tid}", json={"agent_response":"Asked customer to try password reset link.", "status":"pending"})
    print('update', r.status_code, r.json())

    # List tickets
    r = c.get(f"{BASE}/tickets/")
    print('list', r.status_code, r.json())

    # Delete
    r = c.delete(f"{BASE}/tickets/{tid}")
    print('delete', r.status_code)

if __name__ == '__main__':
    run()
