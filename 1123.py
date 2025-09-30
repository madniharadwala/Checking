import requests

def slot_msg(table_message):
    # Webhook URL
    webhook_url = 'https://chat.googleapis.com/v1/spaces/AAQAnQ50AqI/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=Oyq3tT415Q9d--0P9P40vAtv5tByCo-1LGtgLNnHc7g'

    # Google Chat Message
    message = {"text": table_message}

    # Send Message to Google Chat
    response = requests.post(webhook_url, json=message)

    if response.status_code == 200:
        print("Message sent successfully!")
    else:
        print(f"Failed to send message. Status code: {response.status_code}, Response: {response.text}")

slot_msg('Hello')