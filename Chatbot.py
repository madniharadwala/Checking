import requests
import json
from pymongo import MongoClient

WEBHOOK_URL = "https://chat.googleapis.com/v1/spaces/AAAA.../messages?key=...&token=..."

MONGO_CONNECTIONS = {
    "Feed1": "mongodb://user:pass@host1:27017/db1",
    "Feed2": "mongodb://user:pass@host2:27017/db2",
    "Feed3": "mongodb://user:pass@host3:27017/db3",
}


def get_pending_status():
    results = []
    for feed_name, conn_str in MONGO_CONNECTIONS.items():
        try:
            client = MongoClient(conn_str)
            db = client.get_default_database()

            pending_count = db.orders.count_documents({"status": "Pending"})

            results.append(f"{feed_name}: {pending_count} pending")
            client.close()
        except Exception as e:
            results.append(f"{feed_name}: Error ({str(e)})")
    return results


def send_to_chat(message):
    payload = {"text": message}
    response = requests.post(WEBHOOK_URL, data=json.dumps(payload))
    if response.status_code != 200:
        print("Failed:", response.text)


if __name__ == "__main__":
    statuses = get_pending_status()
    message = "📊 *Pending Status Report*\n" + "\n".join(statuses)
    send_to_chat(message)
