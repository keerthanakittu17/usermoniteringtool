from pynput import keyboard
from datetime import datetime

log_file = "activity_log.txt"

print("========================================")
print("      USER ACTIVITY MONITORING TOOL     ")
print("========================================")
print("Program Started...")
print("Press ESC to stop monitoring\n")

def write_to_file(text):
    with open(log_file, "a") as file:
        file.write(text + "\n")

def on_press(key):
    time_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        # For standard characters (a, b, c, 1, 2, 3)
        output = f"[{time_str}] Key Pressed : {key.char}"
    except AttributeError:
        # For special keys (Space, Enter, Shift)
        output = f"[{time_str}] Special Key : {key}"
    
    print(output)
    write_to_file(output)

def on_release(key):
    if key == keyboard.Key.esc:
        stop_msg = f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Monitoring Stopped."
        print("\n" + stop_msg)
        write_to_file(stop_msg)
        return False  # Stops the listener

# Start the listener
with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()