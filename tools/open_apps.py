import os

def open_chrome(url=None):
    if url:
        os.system(f'start chrome "{url}"')
    else:
        os.system("start chrome ")
def open_brave(url=None):
    if url:
        os.system(f'start brave "{url}"')
    else:
        os.system("start brave")
def open_notepad():
    os.system("start notepad")