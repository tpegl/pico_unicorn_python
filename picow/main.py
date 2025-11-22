import re
import sys
import time

# Import necessary modules
import bluetooth
from picographics import DISPLAY_UNICORN_PACK, PicoGraphics
from picounicorn import PicoUnicorn

from ble_simple_peripheral import BLESimplePeripheral

picounicorn = PicoUnicorn()
graphics = PicoGraphics(display=DISPLAY_UNICORN_PACK)

w = picounicorn.get_width()
h = picounicorn.get_height()

# Neon pink: #FA2FBD
# Neon teal: #00CAB1


def hex_to_rgb(colour: str):
    return tuple(int(colour[i : i + 2], 16) for i in (0, 2, 4))


def colour_to_rgb(colour: str):
    if colour == "red":
        return 255, 0, 0
    elif colour == "green":
        return 0, 255, 0
    elif colour == "blue":
        return 0, 0, 255
    else:
        return 255, 255, 255


def check_if_hex(colour: str):
    try:
        regex = re.compile(r"^[0-9a-fA-F]+$")
        match = re.search(regex, colour)

        if match:
            return True, colour
        return False, None
    except Exception as e:
        sys.print_exception(e)
        return False, None


def check_if_multiple(colour: str):
    if "-" in colour:
        return True, colour.split("-")
    return False, [colour]


def light_it_up(colour: str, is_hex: bool):
    for x in range(w):
        for y in range(h):
            # PicoGraphics allows us to set HSV pens directly
            if is_hex:
                r, g, b = hex_to_rgb(colour)
            else:
                r, g, b = colour_to_rgb(colour)

            picounicorn.set_pixel(x, y, r, g, b)


def repeat_light_it_up(colours: list[tuple[bool, str | None]]):
    i = 0
    j = 0
    while True:
        if j == 10:
            break
        if i >= len(colours):
            i = 0
        colour = colours[i][1] or "FF0000"
        light_it_up(colour, colours[i][0])
        time.sleep(1)
        i += 1
        j += 1


def print_to_screen(text: str):
    # Need to make a quick function for printing debug text to the screen
    # ------------------------------------------
    # It'll need to handle an overflow or perhaps I just use the smallest possible
    # text and cut it off?
    pass


def ble_connect():
    # Create a Bluetooth Low Energy (BLE) object
    ble = bluetooth.BLE()

    # Create an instance of the BLESimplePeripheral class with the BLE object
    sp = BLESimplePeripheral(ble, "Unicorn")

    # Define a callback function to handle received data
    def on_rx(data: bytes):
        print("=" * 30)
        print("Data received: ", data)  # Print the received data
        global led_state  # Access the global variable led_state
        data_str = data.decode().replace("\\r\\n", "").strip()
        print("data_str is", data_str)
        is_multiple, colours = check_if_multiple(data_str)

        if is_multiple:
            print("Successfully parsed multiple colours!", colours)

        colours_and_is_hex: list[tuple[bool, str | None]] = []

        for colour in colours:
            colours_and_is_hex.append(check_if_hex(colour))

        print(colours_and_is_hex)

        repeat_light_it_up(colours_and_is_hex)

    # Start an infinite loop
    while True:
        if sp.is_connected():  # Check if a BLE connection is established
            sp.on_write(on_rx)  # Set the callback function for data reception


if __name__ == "__main__":
    light_it_up("FE019A", True)
    ble_connect()
