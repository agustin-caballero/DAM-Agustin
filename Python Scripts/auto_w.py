import ctypes
import time
from ctypes import wintypes

HOLD_SECONDS = 0.020
GAP_SECONDS = 0.020
VK_W = 0x57
VK_F8 = 0x77
KEYEVENTF_SCANCODE = 0x0008
KEYEVENTF_KEYUP = 0x0002


class KeyboardInput(ctypes.Structure):
    _fields_ = [
        ("virtual_key", wintypes.WORD),
        ("scan_code", wintypes.WORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("extra_info", ctypes.c_size_t),
    ]


class MouseInput(ctypes.Structure):
    _fields_ = [
        ("x", wintypes.LONG),
        ("y", wintypes.LONG),
        ("mouse_data", wintypes.DWORD),
        ("flags", wintypes.DWORD),
        ("time", wintypes.DWORD),
        ("extra_info", ctypes.c_size_t),
    ]


class InputData(ctypes.Union):
    _fields_ = [("keyboard", KeyboardInput), ("mouse", MouseInput)]


class Input(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD), ("data", InputData)]


user32 = ctypes.WinDLL("user32", use_last_error=True)
user32.SendInput.argtypes = (wintypes.UINT, ctypes.POINTER(Input), ctypes.c_int)
user32.SendInput.restype = wintypes.UINT
user32.MapVirtualKeyW.argtypes = (wintypes.UINT, wintypes.UINT)
user32.MapVirtualKeyW.restype = wintypes.UINT
user32.GetAsyncKeyState.argtypes = (ctypes.c_int,)
user32.GetAsyncKeyState.restype = ctypes.c_short


def send_key(event):
    ctypes.set_last_error(0)
    if user32.SendInput(1, ctypes.byref(event), ctypes.sizeof(event)) != 1:
        error = ctypes.get_last_error()
        raise SystemExit(f"Windows did not accept the keystroke (error code {error}).")


def main():
    scan_code = user32.MapVirtualKeyW(VK_W, 0)
    if not scan_code:
        raise SystemExit("Windows could not map the W key to a scan code.")

    down = Input(1, InputData(keyboard=KeyboardInput(0, scan_code, KEYEVENTF_SCANCODE)))
    up = Input(1, InputData(keyboard=KeyboardInput(
        0, scan_code, KEYEVENTF_SCANCODE | KEYEVENTF_KEYUP
    )))

    print("Click the target window. Starting in 3 seconds. Press F8 to stop.", flush=True)
    time.sleep(3)
    while not (user32.GetAsyncKeyState(VK_F8) & 0x8000):
        try:
            send_key(down)
            time.sleep(HOLD_SECONDS)
        finally:
            send_key(up)
        time.sleep(GAP_SECONDS)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
