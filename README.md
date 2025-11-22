# A simple MicroPython repo mostly for me to use with connecting the Raspberry Pi Pico (1 and 2) W

This is almost entirely for me but I guess it contains some useful MicroPython code for use with the Pico's so if it helps anyone else? Fuck it, go ahead.

> It might be helpful to install [rshell](https://github.com/dhylands/rshell) to interact with the Pico to copy files over to it. There's also a great VS Code (or VS Codium) extension called [MicroPico](https://github.com/paulober/MicroPico) which does the connection and adds a ton of helper stuff. It's great.

## How to use
A tiny bit convoluted because I wanted a "proper" project structure but doing so on a Pico is dumb, so:

1. Copy the following files to the _root_ of the Pico
    1. `ble/ble_advertising.py`
    2. `ble/ble_simple_peripheral.py`
2. Copy the appropriate `main.py` file (either in picow or pico2w) to the pico root
3. Restart the pico (unplug and re-plug back in)
4. Profit???

### Helpers
There are a few connection helpers dotted throughout the repo for bluetooth and wifi connectivity. These were mostly just for me testing but they do work.
So if you need them for a starter or to bootstrap stuff? Go right ahead.