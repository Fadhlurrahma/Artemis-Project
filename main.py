from config import apps
from tools.open_web import website

def process_command(command):
    
    if "cukup" in command or "exit" in command:
        print ("sampai jumpa lagi")
        return False
    elif "buka" in command:
        browser = None
        if"chrome" in command:
            browser = "chrome"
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