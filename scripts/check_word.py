import win32com.client

word = None

try:
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    print(word.Version)
finally:
    if word is not None:
        word.Quit()