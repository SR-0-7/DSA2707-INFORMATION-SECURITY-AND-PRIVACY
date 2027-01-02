# Experiment 44: Simulate IoT Secure Telemetry with HMAC

import hmac, hashlib, json

KEYS = {"DEV-1001": b"k1-device-secret"}
last_counter = {}

def device_send(dev, counter, reading, key):
    body = json.dumps({"dev": dev, "ctr": counter, "temp": reading}, sort_keys=True)
    tag = hmac.new(key, body.encode(), hashlib.sha256).hexdigest()
    return body, tag

def server_receive(body, tag):
    msg = json.loads(body)
    key = KEYS.get(msg["dev"])
    if key is None:
        return "REJECT: unknown device"
    expected = hmac.new(key, body.encode(), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(expected, tag):
        return "REJECT: bad authentication tag (forged or tampered)"
    if msg["ctr"] <= last_counter.get(msg["dev"], 0):
        return "REJECT: replayed message (old counter)"
    last_counter[msg["dev"]] = msg["ctr"]
    return f"ACCEPT: temperature {msg['temp']} C"

b1, t1 = device_send("DEV-1001", 1, 27.5, KEYS["DEV-1001"])
b2, t2 = device_send("DEV-1001", 2, 28.1, KEYS["DEV-1001"])
print("1. genuine #1     :", server_receive(b1, t1))
print("2. genuine #2     :", server_receive(b2, t2))
print("3. replay of #2   :", server_receive(b2, t2))
print("4. tampered value :", server_receive(b2.replace("28.1", "99.9"), t2))
print("5. unknown device :", server_receive(*device_send("DEV-9999", 1, 20.0, b"guess")))