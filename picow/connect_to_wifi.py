import os
import network

ssid = os.getenv("SSID", "TEST")
password = os.getenv("PASS", "TEST")


def do_connect():
    wlan = network.WLAN(network.STA_IF)
    wlan.active(True)
    if not wlan.isconnected():
        print("connecting to network...")
        wlan.connect(ssid, password)
        while not wlan.isconnected():
            pass
    print("network config:", wlan.ifconfig())


do_connect()
