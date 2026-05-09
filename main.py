#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import time
from datetime import datetime

# --- COLOR SETUP ---
R = '\033[91m'  # Merah
G = '\033[92m'  # Hijau
Y = '\033[93m'  # Kuning
C = '\033[96m'  # Cyan
W = '\033[0m'   # Putih/Reset

# --- DATABASE KOD NEGERI & NEGARA (EXPANDED) ---
state_codes = {
    # Semenanjung & Borneo Basic
    '01': 'Johor', '02': 'Kedah', '03': 'Kelantan', '04': 'Melaka',
    '05': 'Negeri Sembilan', '06': 'Pahang', '07': 'Penang', '08': 'Perak',
    '09': 'Perlis', '10': 'Selangor', '11': 'Terengganu', '12': 'Sabah',
    '13': 'Sarawak', '14': 'Kuala Lumpur', '15': 'Labuan', '16': 'Putrajaya',
    
    # Semenanjung & Borneo Extended
    '21': 'Johor', '22': 'Johor', '23': 'Johor', '24': 'Johor',
    '25': 'Kedah', '26': 'Kedah', '27': 'Kedah',
    '28': 'Kelantan', '29': 'Kelantan',
    '30': 'Melaka', '31': 'Negeri Sembilan',
    '32': 'Pahang', '33': 'Pahang',
    '34': 'Penang', '35': 'Penang',
    '36': 'Perak', '37': 'Perak', '38': 'Perak', '39': 'Perak',
    '40': 'Perlis', '41': 'Selangor', '42': 'Selangor', '43': 'Selangor', '44': 'Selangor',
    '45': 'Terengganu', '46': 'Terengganu',
    '47': 'Sabah', '48': 'Sabah', '49': 'Sabah',
    '50': 'Sarawak', '51': 'Sarawak', '52': 'Sarawak', '53': 'Sarawak',
    '54': 'Kuala Lumpur', '55': 'Kuala Lumpur', '56': 'Kuala Lumpur', '57': 'Kuala Lumpur',
    '58': 'Labuan', '59': 'Putrajaya',

    # Luar Negara (Foreigners / Naturalized)
    '60': 'Brunei', '61': 'Indonesia', '62': 'Kemboja / Vietnam / Myanmar', 
    '63': 'Laos / Thailand', '66': 'Singapura', '68': 'Filipina',
    '71': 'Luar Negara (Umum)', '72': 'Luar Negara (Umum)', 
    '74': 'China', '75': 'India', '76': 'Pakistan', 
    '77': 'Arab Saudi', '78': 'Sri Lanka', '79': 'Bangladesh'
}

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print(f"{R}")
    print(" ▄▄▄██▀▀▀ ██▓ ███▄ ▄███▓ ▄▄▄       ███▄    █ ")
    print("   ▒██    ▓██▒▓██▒▀█▀ ██▒▒████▄     ██ ▀█   █ ")
    print("   ░██    ▒██▒▓██    ▓██░▒██  ▀█▄  ▓██  ▀█ ██▒")
    print("▓██▄██▓   ░██░▒██    ▒██ ░██▄▄▄▄██ ▓██▒  ▐▌██▒")
    print(" ▓███▒    ░██░▒██▒   ░██▒ ▓█   ▓██▒▒██░   ▓██░")
    print(" ▒▓▒▒░    ░▓  ░ ▒░   ░  ░ ▒▒   ▓▒█░░ ▒░   ▒ ▒ ")
    print(f" {C}        ☠️  MANN FORCE IC-TRACKER V2 ☠️{W}")
    print(f" {Y}     MADE IN GUA MUSANG | BY: CYBER FORCE X{W}")
    print(f"{R}================================================={W}")

def check_ic():
    print(f"\n{C}[?] Taip 'exit' kalau nak tubik.{W}")
    ic = input(f"{Y}[+] Masukkan Nombor IC (12 digit): {W}").strip().replace("-", "").replace(" ", "")

    if ic.lower() == 'exit':
        return False

    if len(ic) != 12 or not ic.isdigit():
        print(f"\n{R}[!] ERROR: Format salah boh! Nombor IC mesti 12 digit angka sahaja!{W}")
        time.sleep(1.5)
        return True

    print(f"\n{C}[*] Sedang dekod algoritma JPN... sabar jap...{W}")
    time.sleep(1.2) # Fake loading efek hacker

    # Pecahkan data dari IC
    yy = ic[0:2]
    mm = ic[2:4]
    dd = ic[4:6]
    st = ic[6:8]
    gen = int(ic[11])

    # Validasi Bulan dan Hari logik basic
    if int(mm) < 1 or int(mm) > 12:
        print(f"\n{R}[!] ERROR: Kod bulan ({mm}) tak wujud dalam kalendar boh. IC Fake ni!{W}")
        time.sleep(2)
        return True
    if int(dd) < 1 or int(dd) > 31:
        print(f"\n{R}[!] ERROR: Kod hari ({dd}) tak logik. IC Fake ni!{W}")
        time.sleep(2)
        return True

    # Logik Tahun & Umur Auto (Dynamic calculation)
    current_year = datetime.now().year
    current_year_last2 = int(str(current_year)[2:])
    
    # Jika YY lebih besar dari 2 digit tahun semasa, maknanya dia lahir 1900-an
    if int(yy) > current_year_last2:
        birth_year = int(f"19{yy}")
    else:
        birth_year = int(f"20{yy}")
        
    age = current_year - birth_year

    # Jantina
    gender = f"{G}Lelaki{W}" if gen % 2 != 0 else f"{C}Perempuan{W}"
    
    # Negeri / Negara Asal
    state = state_codes.get(st, f"{R}Kod Tidak Diketahui / Unregistered{W}")

    clear_screen()
    banner()
    
    print(f"\n{G}[✓] SUCCESS! Data Berjaya Didekod:{W}")
    print(f"{C}" + "═"*45 + f"{W}")
    print(f"{R}            ♦ HASIL SEMAKAN MAUT ♦        {W}")
    print(f"{C}" + "═"*45 + f"{W}")
    print(f"{Y}📌 Nombor IC    : {W}{ic[:6]}-{ic[6:8]}-{ic[8:]}")
    print(f"{Y}📌 Tarikh Lahir : {W}{dd}/{mm}/{birth_year}")
    print(f"{Y}📌 Umur Semasa  : {W}{age} Tahun")
    print(f"{Y}📌 Jantina      : {W}{gender}")
    print(f"{Y}📌 Tempat Lahir : {W}{state}")
    print(f"{Y}📌 Kod Kawasan  : {W}{st}")
    print(f"{C}" + "═"*45 + f"{W}")

    return True

def main():
    clear_screen()
    banner()
    while True:
        if not check_ic():
            print(f"\n{G}[!] Bereh bos, sistem JPN ditutup. Ciao!{W}")
            break

if __name__ == "__main__":
    main()
