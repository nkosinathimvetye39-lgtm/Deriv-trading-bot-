
import json
import websocket
import time

APP_ID = "YOUR_APP_ID"

def connect_to_deriv():
    url = f"wss://ws.derivws.com/websockets/v3?app_id={APP_ID}"

    ws = websocket.create_connection(url)

    print("Connected to Deriv successfully!")

    ws.close()

if __name__ == "__main__":
    connect_to_deriv()
