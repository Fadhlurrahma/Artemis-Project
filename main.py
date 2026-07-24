from config import folder
from config import apps
from tools.open_web import website
from tools.open_folder import open_folder

def process_command(command):
    
    if "cukup" in command or "exit" in command:
        print ("sampai jumpa lagi")
        return False
    elif "buka" in command:
        for nama_web in website:
            if nama_web in command:
                url = website[nama_web]
                if "chrome" in command:
                    apps["chrome"](url)
                elif "brave" in command:
                    apps["brave"](url)
                else :
                    apps["chrome"](url)
                return True
        if "folder" in command:
            for nama_folder in folder:
                if nama_folder in command:
                    open_folder(folder[nama_folder])
                    return True
        ditemukan = False #kalo ga false nanti user nginput "buka" doang program berhasil dijalankan dan minta inputan baru
        for nama_app in apps:
            if nama_app in command:
                apps[nama_app]()
                ditemukan = True
                break
        if not ditemukan:
            print("aku belum bisa mengakses aplikasi itu")
    else :
        print ("aku tidak mengerti")
    return True 

while True:
    
    command =input("> ").lower()
    
    if not process_command(command):#if not digunakan untuk membalikkan nilai false baris7 menjadi true agar program berhenti
        break