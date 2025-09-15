import pyautogui
import pyperclip
import time

# Allow time to open WhatsApp Web window
print("Open WhatsApp Web and place the mouse correctly. Starting in 5 seconds...")
time.sleep(5)

# Step 1: Click on WhatsApp Web icon (adjust if needed)
pyautogui.click(x=150, y=250)  # Likely location of a chat in left sidebar
time.sleep(1)

# Step 2: Select chat text via drag
pyautogui.moveTo(400, 300)     # Start of chat message
pyautogui.mouseDown()
pyautogui.moveTo(900, 700, duration=1.5)  # End of selection
pyautogui.mouseUp()
time.sleep(0.5)

# Step 3: Copy to clipboard
pyautogui.hotkey('ctrl', 'c')
time.sleep(0.5)

# Step 4: Read clipboard
copied_text = pyperclip.paste()

# Step 5: Output result
print("Copied text:")
print(copied_text)
