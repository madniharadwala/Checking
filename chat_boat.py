import pymongo
from prettytable import PrettyTable
import requests
import json

# 🔑 Google Chat webhook
WEBHOOK_URL = "https://chat.googleapis.com/v1/spaces/AAQAnQ50AqI/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=Oyq3tT415Q9d--0P9P40vAtv5tByCo-1LGtgLNnHc7g"

# 🔑 MongoDB connections → each server has fixed Table_Name
MONGO_CONFIG = {
    "Forsyth": {
        "uri": "mongodb://192.168.1.39:27017",
        "databases": ["Virec_North_Carolina_Forsyth_Business"],
        "Developer": "Drashti",
        "Table_Name": "input_Client_table"
    },
    "Denver": {
        "uri": "mongodb://192.168.1.241:27017",
        "databases": ["VIREC_Scrapping"],
        "Developer": "Madni",
        "Table_Name": "Denver_Input"
    },
    "Colorado_Adams": {
        "uri": "mongodb://192.168.2.188:27017",
        "databases": ["XB-3215_virec"],
        "Developer": "Khushbu Darji",
        "Table_Name": "Colorado_Adams_Trx_log_input"
    },
    "Pinellas": {
        "uri": "mongodb://192.168.1.32:27017",
        "databases": ["Pinellas_county"],
        "Developer": "Rajiv",
        "Table_Name": "unique_ip_3421_pinellas_transaction_log_2025_08_01"
    },
    "Delware": {
        "uri": "mongodb://admin:tP_kc8mn@192.168.1.193:27017/?authSource=admin",
        "databases": ["Virec"],
        "Developer": "Sahil",
        "Table_Name": "input_unique"
    },
    "New Hanover": {
        "uri": "mongodb://admin:tP_kc8mn@192.168.2.224:27017/?authSource=admin",
        "databases": ["north_carolina_new_hanover_etax_nhcgov"],
        "Developer": "Imran",
        "Table_Name": "new_hanover_inputs"
    },
    "Arizona": {
        "uri": "mongodb://192.168.2.87:27017/",
        "databases": ["Arizona_pima"],
        "Developer": "Riya Shah",
        "Table_Name": "Arizona_Sales_Input"
    },
    "Chantam": {
        "uri": "mongodb://admin:tP_kc8mn@192.168.1.113:27017/?authSource=admin",
        "databases": ["3215_virec"],
        "Developer": "Hinali Gotrejiya",
        "Table_Name": "input_Client_table"
    },
    "cuyahogacounty": {
        "uri": "mongodb://dhruv.maniya:14L4pdta@192.168.0.50:27017/?authSource=admin",
        "databases": ["xdel__ll_l_us_2845_1"],
        "Developer": "Dhruv M",
        "Table_Name": "input"
    },
    "Arizona_maricopa": {
        "uri": "mongodb://xb-2724:SZ3bw7P@192.168.0.233:27017,192.168.0.234:27017,192.168.0.235:27017/?replicaSet=rs0&authSource=admin",
        "databases": ["Amazon_2724"],
        "Developer": "Rajendra",
        "Table_Name": "input_2_maricopa"
    },
    "guliford": {
        "uri": "mongodb://192.168.1.125:27017",
        "databases": ["virec_guliford"],
        "Developer": "Vali",
        "Table_Name": "input"
    }
}


def get_delivery_status():
    table = PrettyTable()
    table.field_names = ["Feed", "Developer", "Pending Count"]

    for feed_name, cfg in MONGO_CONFIG.items():
        try:
            client = pymongo.MongoClient(cfg["uri"])
            for db_name in cfg["databases"]:
                db = client[db_name]
                main_collection = cfg["Table_Name"]

                total_pending = 0
                if main_collection in db.list_collection_names():
                    collection = db[main_collection]
                    # total_pending = collection.count_documents({"Status": "Pending"})
                    field_names = ["status", "Status", "STATUS", "PROPERTY_DATA_General_Information_page"]
                    query = {"$or": [{f: {"$regex": "^pending$", "$options": "i"}} for f in field_names]}
                    total_pending = collection.count_documents(query)

                table.add_row([feed_name, cfg["Developer"], total_pending])

        except Exception as e:
            # table.add_row([feed_name, cfg["Developer"], f"Error: {str(e)}"])
            table.add_row([feed_name, cfg["Developer"], "Error in DB connection"])

    return table


def send_to_chat(message_text):
    payload = {"text": f"```\n{message_text}\n```"}
    headers = {"Content-Type": "application/json"}
    response = requests.post(WEBHOOK_URL, headers=headers, data=json.dumps(payload))
    if response.status_code == 200:
        print("✅ Sent successfully to Google Chat")
    else:
        print("❌ Failed:", response.text)


if __name__ == "__main__":
    table = get_delivery_status()
    print(table)
    send_to_chat(table)
