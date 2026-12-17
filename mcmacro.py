
import win32api
import win32con
import tkinter as tk
import threading
import time


def char_to_vk(key: str | int):
    key = str(key).upper()

    special_keys = {
        'SHIFT': win32con.VK_SHIFT,
        'CTRL': win32con.VK_CONTROL,
        'ALT': win32con.VK_MENU,
        'TAB': win32con.VK_TAB,
    }

    if len(key) == 1:
        return ord(key)

    return special_keys.get(key)


window = tk.Tk()
StopThread = False

# Listener state
ListenerEnabled = threading.Event()
# CONFIG
# Keybind variables
Item1 = char_to_vk('4') # dmg
Item2 = char_to_vk('3') # enchants/dura (spear)
startHitKey = char_to_vk('6')
#startHitKey = 0x01  # Left click
# startHitKey = 0x02  # Right click

# Delay sliders
DelaySetter = tk.Scale(window, from_=30, to=200, orient=tk.HORIZONTAL)
DelaySetterMouse = tk.Scale(window, from_=50, to=200, orient=tk.HORIZONTAL)
DelaySetterPresses = tk.Scale(window, from_=75, to=200, orient=tk.HORIZONTAL)


# Toggle listener
def ToggleListener():
    if ListenerEnabled.is_set():
        ListenerEnabled.clear()
        EnableButton.config(text="Enable Listener")
    else:
        ListenerEnabled.set()
        EnableButton.config(text="Disable Listener")


# Main script
def script():
    global Item1, Item2, StopThread

    DelaySetter.set(100)
    DelaySetterMouse.set(100)
    DelaySetterPresses.set(100)

    while not StopThread:

        # Wait until listener is enabled
        if not ListenerEnabled.is_set():
            time.sleep(0.01)
            continue

        # Detect start key
        if win32api.GetAsyncKeyState(startHitKey) & 0x8000:

            # Prevent repeated triggers while key is held
            while win32api.GetAsyncKeyState(startHitKey) & 0x8000:
                if StopThread or not ListenerEnabled.is_set():
                    break
                time.sleep(0.001)

            if StopThread or not ListenerEnabled.is_set():
                continue

            vk2 = Item2
            vk1 = Item1

            #if startHitKey != 0x01:
            win32api.mouse_event(
                win32con.MOUSEEVENTF_LEFTDOWN, 0, 0
            )

            if vk2:
                win32api.keybd_event(vk2, 0, 0, 0)

                time.sleep(DelaySetterMouse.get() / 1000)

                win32api.mouse_event(
                    win32con.MOUSEEVENTF_LEFTUP, 0, 0
                )

                time.sleep(DelaySetterPresses.get() / 1000)

                win32api.keybd_event(
                    vk2, 0, win32con.KEYEVENTF_KEYUP, 0
                )

            time.sleep(DelaySetter.get() / 1000)

            if vk1:
                win32api.keybd_event(vk1, 0, 0, 0)

                time.sleep(DelaySetterMouse.get() / 1000)

                win32api.keybd_event(
                    vk1, 0, win32con.KEYEVENTF_KEYUP, 0
                )

        time.sleep(0.001)


# Start key binding
def CreateBindListener():
    global startHitKey

    bindButtonHit.config(text="Listening...")

    def listen():
        global startHitKey

        while not StopThread:
            for VKcode in range(1, 256):
                if win32api.GetAsyncKeyState(VKcode) & 0x8000:
                    startHitKey = VKcode

                    text = chr(VKcode) if 48 <= VKcode <= 90 else hex(VKcode)

                    window.after(0, lambda t=text: showHitBind.config(text=t))
                    window.after(0, lambda: bindButtonHit.config(text="Bind StartKey"))
                    return

            time.sleep(0.001)

    threading.Thread(target=listen, daemon=True).start()


# First item selection
def FirstItemSelection():
    global Item1

    def listen():
        global Item1
        while not StopThread:
            for VKcode in range(3, 166):
                if win32api.GetAsyncKeyState(VKcode) & 0x8000:
                    Item1 = VKcode

                    text = chr(VKcode) if 48 <= VKcode <= 90 else hex(VKcode)
                    window.after(0, lambda t=text: ShowSelection1.config(text=t))
                    return

            time.sleep(0.001)

    threading.Thread(target=listen, daemon=True).start()


# Second item selection
def SecondItemSelection():
    global Item2

    def listen():
        global Item2
        while not StopThread:
            for VKcode in range(3, 166):
                if win32api.GetAsyncKeyState(VKcode) & 0x8000:
                    Item2 = VKcode

                    text = chr(VKcode) if 48 <= VKcode <= 90 else hex(VKcode)
                    window.after(0, lambda t=text: ShowSelection2.config(text=t))
                    return

            time.sleep(0.001)

    threading.Thread(target=listen, daemon=True).start()


def onExit():
    global StopThread

    StopThread = True
    ListenerEnabled.clear()
    window.destroy()


# Window configuration
window.geometry("700x700")
window.title("TickHitter")
window.config(background="#73600b")


# Title
MainTitle = tk.Label(
    window,
    text="manuroger112's auto Tick Hitter/Attribute Swapper",
    font=('Comic Sans', 20, 'bold'),
    bd=10
)
MainTitle.place(x=350, y=50, anchor=tk.CENTER)


# First item selection
Selection1 = tk.Label(
    window,
    text="Item providing damage and cooldown",
    font=('Arial', 15, 'bold'),
    bd=10
)
Selection1.place(x=350, y=200, anchor=tk.CENTER)

Description1 = tk.Label(
    window,
    text="Hold your item before starting usage (it's better)",
    font=('Arial', 8, 'bold'),
    bg="#73600b"
)
Description1.place(x=350, y=170, anchor=tk.CENTER)

buttonS1 = tk.Button(
    window,
    text="Hotbar Number:",
    command=FirstItemSelection,
    font=('Arial', 9, 'bold')
)
buttonS1.place(x=350, y=270, anchor=tk.CENTER, width=100, height=50)

ShowSelection1 = tk.Label(
    window,
    text=chr(Item1),
    font=('Arial', 20, 'bold')
)
ShowSelection1.place(x=430, y=270, anchor=tk.CENTER)


# Second item selection
Selection2 = tk.Label(
    window,
    text="Item providing enchants/Durability deflector (spear)",
    font=('Arial', 15, 'bold'),
    bd=10
)
Selection2.place(x=350, y=350, anchor=tk.CENTER)

Description2 = tk.Label(
    window,
    text="(Second item can be set to a hotbar with nothing in it)",
    font=('Arial', 8, 'bold'),
    bg="#73600b"
)
Description2.place(x=350, y=670, anchor=tk.CENTER)

buttonS2 = tk.Button(
    window,
    text="Hotbar Number:",
    command=SecondItemSelection,
    font=('Arial', 9, 'bold')
)
buttonS2.place(x=350, y=420, anchor=tk.CENTER, width=100, height=50)

ShowSelection2 = tk.Label(
    window,
    text=chr(Item2),
    font=('Arial', 20, 'bold')
)
ShowSelection2.place(x=430, y=420, anchor=tk.CENTER)


# Exit button
buttonExit = tk.Button(
    window,
    text="EXIT",
    command=onExit,
    font=('Arial', 13, 'bold')
)
buttonExit.place(x=30, y=125, width=100, height=50)


# Bind start button
bindButtonHit = tk.Button(
    window,
    text="Bind StartKey",
    command=CreateBindListener,
    font=('Arial', 13, 'bold')
)
bindButtonHit.place(x=550, y=100, width=150, height=50)
text = chr(startHitKey) if 48 <= startHitKey <= 90 else hex(startHitKey)
showHitBind = tk.Label(
    window,
    text=text,
    font=('Arial', 15, 'bold')
)
showHitBind.place(x=630, y=165, anchor=tk.CENTER)


# Enable/Disable listener button
EnableButton = tk.Button(
    window,
    text="Enable Listener",
    command=ToggleListener,
    font=('Arial', 13, 'bold')
)
EnableButton.place(x=275, y=125, width=200, height=50)


# Delay sliders
DelaySetter.place(x=500, y=550, width=175)

DelaySetterTitle = tk.Label(
    window,
    text="Return To First Item Delay (ms)",
    font=('Arial', 11, 'bold'),
    bg="#73600b"
)
DelaySetterTitle.place(x=590, y=520, anchor=tk.CENTER)

DelaySetterMouse.place(x=280, y=550, width=175)

DelaySetterMouseTitle = tk.Label(
    window,
    text="Key&Click Down/Up Delay (ms)",
    font=('Arial', 11, 'bold'),
    bg="#73600b"
)
DelaySetterMouseTitle.place(x=360, y=520, anchor=tk.CENTER)

DelaySetterPresses.place(x=50, y=550, width=175)

DelaySetterPressesTitle = tk.Label(
    window,
    text="Delays Between Presses (ms)",
    font=('Arial', 11, 'bold'),
    bg="#73600b"
)
DelaySetterPressesTitle.place(x=130, y=520, anchor=tk.CENTER)


# Start main script thread
thread = threading.Thread(target=script, daemon=True)
thread.start()

window.protocol("WM_DELETE_WINDOW", onExit)
window.mainloop()
