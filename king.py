import os

def clear():
    os.system('cls' if os.name=='nt' else 'clear')

def kembali():
    input("\n👉 Tekan ENTER untuk kembali...")
    clear()
import time, os, sys, subprocess, glob, random, datetime, shutil, select, getpass, json, urllib.parse, urllib.request
try:
    from zoneinfo import ZoneInfo
    WIB = ZoneInfo("Asia/Jakarta")
except:
    WIB = None
GITHUB_USER = "BlackBerryx2"
REPO_NAME = "nanzTools"
BRANCH = "main"
VERSION = "1.4"
def github_url(filename):
    return f"https://raw.githubusercontent.com/{GITHUB_USER}/{REPO_NAME}/{BRANCH}/{filename}"
PASS_FILE = os.path.expanduser("~/.king_pass.json")
DEFAULT_PASS = "kingnanz"
MUSIC_PROC = None
MUSIC_DIRS = ["/sdcard/Music","/sdcard/Download","/sdcard","/storage/emulated/0/Music","/storage/emulated/0/Download",os.path.expanduser("~/storage/shared/Music"),os.path.expanduser("~/Music"),"."]
PUTIH="\033[97m"; RESET="\033[0m"; G="\033[92m"; C="\033[96m"; Y="\033[93m"; R="\033[91m"
try:
    _k=open('tema.txt').read().strip()
except:
    _k='2'
_warna={'1':'\033[91m','2':'\033[92m','3':'\033[95m','4':'\033[94m','5':'\033[93m'}
G=_warna.get(_k, _warna['2'])
LEBAR = 100
GARIS = "-"*LEBAR
GARIS2 = "="*LEBAR
def load_pass():
    if os.path.exists(PASS_FILE):
        try:
            with open(PASS_FILE) as f: return json.load(f)
        except: pass
    return {"utama": DEFAULT_PASS, "temen": {}}
def save_pass(data):
    with open(PASS_FILE, "w") as f: json.dump(data, f)
def jam_wib():
    return datetime.datetime.now(WIB) if WIB else datetime.datetime.now()
def tampil_zona():
    now = jam_wib()
    print(C+GARIS+RESET)
    print(f"{Y} Zona Waktu : {G}WIB - Asia/Jakarta{RESET}")
    print(f"{Y} Tanggal    : {G}{now.strftime('%A, %d-%m-%Y')}{RESET}")
    print(f"{Y} Jam        : {G}{now.strftime('%H:%M:%S')} WIB  [ JAM ] v{VERSION}{RESET}")
    print(C+GARIS+RESET)
BANNER_TXT = r"""
          _____                    _____                    _____                    _____
         /\    \                  /\    \                  /\    \                  /\    \
        /::\____\                /::\    \                /::\____\                /::\    \
       /::::|   |               /::::\    \              /::::|   |                \:::\    \
      /:::::|   |              /::::::\    \            /:::::|   |                 \:::\    \
     /::::::|   |             /:::/\:::\    \          /::::::|   |                  \:::\    \
    /:::/|::|   |            /:::/__\:::\    \        /:::/|::|   |                   \:::\    \
   /:::/ |::|   |           /::::\   \:::\    \      /:::/ |::|   |                    \:::\    \
  /:::/  |::|   | _____    /::::::\   \:::\    \    /:::/  |::|   | _____               \:::\    \
 /:::/   |::|   |/\    \  /:::/\:::\   \:::\    \  /:::/   |::|   |/\    \               \:::\    \
/:: /    |::|   /::\____\/:::/  \:::\   \:::\____\/:: /    |::|   /::\____\_______________\:::\____\
\::/    /|::|  /:::/    /\::/    \:::\  /:::/    /\::/    /|::|  /:::/    /\::::::::::::::::::/    /
 \/____/ |::| /:::/    /  \/____/ \:::\/:::/    /  \/____/ |::| /:::/    /  \::::::::::::::::/____/
         |::|/:::/    /            \::::::/    /           |::|/:::/    /    \:::\~~~~\~~~~~~
         |::::::/    /              \::::/    /            |::::::/    /      \:::\    \
         |:::::/    /               /:::/    /             |:::::/    /        \:::\    \
         |::::/    /               /:::/    /              |::::/    /          \:::\    \
         /:::/    /               /:::/    /               /:::/    /            \:::\    \
        /:::/    /               /:::/    /               /:::/    /              \:::\____\
        \::/    /                \::/    /                \::/    /                \::/    /
         \/____/                  \/____/                  \/____/                  \/____/

--------------------------------- https://nanzztaxosx.vercel.app/ ---------------------------------
"""
def banner_animasi():
    os.system("clear; printf '\\033[3J'")
    lines = BANNER_TXT.split("\n")
    for line in lines:
        for char in line:
            sys.stdout.write(PUTIH + char + RESET); sys.stdout.flush(); time.sleep(0.0015)
        print(); time.sleep(0.03)
def banner_static():
    print(PUTIH + BANNER_TXT + RESET); tampil_zona()
def banner_exit():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    lines = BANNER_TXT.split("\n")
    for line in lines:
        for char in line:
            sys.stdout.write(PUTIH + char + RESET); sys.stdout.flush(); time.sleep(0.0015)
        print(); time.sleep(0.03)
    print(); print(G + GARIS + RESET)
    print(f"{Y}  Selamat Tinggal King Nanz! Sampai Jumpa Lagi...{RESET}")
    print(f"{Y}  Terima Kasih Sudah Mampir King!{RESET}")
    print(G + GARIS + RESET); print()
def cek_login():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    banner_animasi() # banner login jadi animasi ketik
    print(C+GARIS+RESET); print(f"{Y}  LOGIN KING NANZ - Private Tools v{VERSION}{RESET}"); print(C+GARIS+RESET)
    data = load_pass()
    semua_pass = [data["utama"]] + list(data.get("temen", {}).values())
    for i in range(3):
        try: pw = getpass.getpass(f"{Y}Masukkan Password King ({3-i} kesempatan): {RESET}")
        except: pw = input("Masukkan Password King: ")
        if pw in semua_pass:
            print(G+"\nLogin Berhasil! Selamat Datang King Nanz 👑"+RESET); time.sleep(1); return True
        else: print(R+"Password Salah!"+RESET)
    print(R+"\nAkses Ditolak! Bye..."+RESET); time.sleep(1); return False
def menu_update():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== UPDATE OTOMATIS KING NANZ ==="+RESET); print(C+GARIS+RESET)
    print(f"{Y}Versi lu sekarang : {G}v{VERSION}{RESET}")
    print(f"{Y}Cek update dari  : {G}github.com/{GITHUB_USER}/{REPO_NAME}{RESET}")
    print(C+GARIS+RESET)
    print(Y+"Mengecek update... tunggu..."+RESET)
    try:
        with urllib.request.urlopen(github_url("king.py"), timeout=10) as r:
            import re
            _isi = r.read().decode()
            _m = re.search(r'VERSION\s*=\s*["\']([0-9.]+)["\']', _isi)
            versi_baru = _m.group(1) if _m else "?"
        print(f"{Y}Versi terbaru     : {G}v{versi_baru}{RESET}")
        if versi_baru == VERSION:
            print(G+"\nLu udah versi terbaru King! Gak perlu update."+RESET)
            kembali(); return
        print(Y+f"\nAda update baru! {VERSION} -> {versi_baru}"+RESET)
        yakin = input("Update sekarang? (y/n): ")
        if yakin.lower() != "y":
            print(Y+"Update dibatalkan."+RESET); time.sleep(1); return
        print(Y+"\nBackup file lama ke king.py.old ..."+RESET)
        cur = os.path.abspath(__file__)
        shutil.copy(cur, cur + ".old")
        print(Y+"Download king.py baru dari GitHub..."+RESET)
        with urllib.request.urlopen(github_url("king.py"), timeout=30) as r:
            data_baru = r.read()
        with open(cur, "wb") as f:
            f.write(data_baru)
        print(G+f"\nBerhasil update ke v{versi_baru}!"+RESET)
        print(Y+"Tools akan restart otomatis dalam 3 detik..."+RESET)
        time.sleep(3)
        os.execv(sys.executable, [sys.executable, cur])
    except Exception as e:
        print(R+f"\nGagal update! Cek internet / username GitHub lu.\nError: {e}"+RESET)
        kembali()
import requests, urllib.parse, json, os

def load_groq_key():
    try:
        with open("groq_key.txt","r") as f:
            return f.read().strip()
    except:
        return ""

def save_groq_key(k):
    with open("groq_key.txt","w") as f:
        f.write(k.strip())

def tanya_groq(prompt, key):
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    data = {"model": "openai/gpt-oss-20b", "messages": [{"role": "system", "content": "Kamu adalah KING NANZ AI, asisten gaul Indonesia, jawab singkat, lucu, pake bahasa gaul."}, {"role": "user", "content": prompt}]}
    r = requests.post(url, headers=headers, json=data, timeout=30)
    j = r.json()
    return j["choices"][0]["message"]["content"]

def tanya_pollinations(prompt):
    q = urllib.parse.quote(f"Kamu adalah KING NANZ AI, asisten gaul Indonesia, jawab singkat dan lucu. Pertanyaan: {prompt}")
    r = requests.get(f"https://text.pollinations.ai/{q}?model=openai", timeout=60)
    txt = r.text
    # Kalau masih error, kasih tau user, jangan nampilin JSON mentah
    if '"success":false' in txt:
        return "Pollinations lagi sibuk brayh, coba lagi 1 menit lagi / masukin Key Groq pake /key biar lebih stabil!"
    return txt

def menu_king_ai():
    # clear dimatiin biar hasil keliatan
    W = PUTIH
    print(G+"🤖 === KING NANZ AI === 🤖")
    key = load_groq_key()
    if key:
        print(G+f"Mode: GROQ (Pake Key lu) ✅")
    else:
        print(Y+"Mode: POLLINATIONS (Gratis, Tanpa Key) 🆓")
        print(W+"Tip: Ketik /key buat masukin Key Groq biar lebih pinter!")
    print(W+"Ketik /keluar buat balik ke menu\n")

    while True:
        try:
            tanya = input(G+"Lu 👑: "+W)
        except:
            break
        if tanya.lower() in ["/keluar","keluar","exit","0"]:
            break
        if tanya.lower() == "/key":
            k_baru = input(Y+"Masukin Key Groq lu: "+W).strip()
            if k_baru:
                save_groq_key(k_baru)
                print(G+"Key ke-simpen! Mulai sekarang pake Groq ✅\n")
                key = k_baru
            continue
        if not tanya.strip():
            continue
        print(Y+"KING AI 🤖 lagi mikir...", end="\r")
        try:
            if key:
                try:
                    jawab = tanya_groq(tanya, key)
                except:
                    print(R+"Groq error, pindah ke Pollinations...")
                    jawab = tanya_pollinations(tanya)
            else:
                jawab = tanya_pollinations(tanya)
            print(G+f"KING AI 🤖: "+W+jawab+"\n")
        except Exception as e:
            print(R+f"Error: {e} - Coba lagi / cek internet lu\n")
    print(G+"Balik ke menu...")
    time.sleep(0.5)
def menu_ganti_password():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== GANTI PASSWORD / KELOLA AKSES ==="+RESET); print(C+GARIS+RESET)
    print(f"{G}1. Ganti Password Utama (punya lu){RESET}")
    print(f"{G}2. Tambah Password Temen (buat share){RESET}")
    print(f"{G}3. Lihat / Hapus Password Temen{RESET}")
    print(f"{R}0. Kembali{RESET}"); print(C+GARIS+RESET)
    pilih=input("Pilih: "); data = load_pass()
    if pilih=="0": return
    if pilih=="1":
        try: lama = getpass.getpass("Password Lama: ")
        except: lama = input("Password Lama: ")
        if lama != data["utama"]:
            print(R+"Password lama salah!"+RESET); time.sleep(1); return
        try: baru = getpass.getpass("Password Baru: ")
        except: baru = input("Password Baru: ")
        try: baru2 = getpass.getpass("Ulangi Password Baru: ")
        except: baru2 = input("Ulangi Password Baru: ")
        if baru != baru2:
            print(R+"Password baru tidak sama!"+RESET); time.sleep(1); return
        if not baru:
            print(R+"Password tidak boleh kosong!"+RESET); time.sleep(1); return
        data["utama"] = baru; save_pass(data)
        print(G+f"\nBerhasil! Password utama sekarang jadi: {baru}"+RESET)
        kembali()
    elif pilih=="2":
        nama = input("Nama Temen (cth: Budi): ").strip()
        if not nama:
            print(R+"Nama kosong!"+RESET); time.sleep(1); return
        try: pw = getpass.getpass(f"Password buat {nama}: ")
        except: pw = input(f"Password buat {nama}: ")
        if not pw:
            print(R+"Password kosong!"+RESET); time.sleep(1); return
        data.setdefault("temen", {})[nama] = pw; save_pass(data)
        print(G+f"\nBerhasil! {nama} bisa login pake password: {pw}"+RESET)
        kembali()
    elif pilih=="3":
        temen = data.get("temen", {})
        if not temen:
            print(Y+"Belum ada password temen."+RESET); kembali(); return
        print(G+"Daftar Password Temen:"+RESET)
        for i,(nama,pw) in enumerate(temen.items(),1):
            print(f"{Y}{i}. {nama} : {pw}{RESET}")
        print(C+GARIS+RESET)
        hapus = input("Hapus siapa? (ketik nama / Enter untuk batal): ").strip()
        if hapus in temen:
            del temen[hapus]; save_pass(data); print(G+f"{hapus} berhasil dihapus!"+RESET)
        elif hapus: print(R+"Nama tidak ditemukan!"+RESET)
        kembali()
    else: print(R+"Pilihan salah!"+RESET); time.sleep(1)
def menu_share():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== KIRIM TOOLS KE TEMEN VIA WHATSAPP ==="+RESET); print(C+GARIS+RESET)
    print(f"{G}1. Kirim via WhatsApp (Buka WA + Pesan Otomatis){RESET}")
    print(f"{G}2. Buat File Share (king_nanz.zip){RESET}")
    print(f"{G}3. Lihat Pesan Share (Copy Manual){RESET}")
    print(f"{R}0. Kembali{RESET}"); print(C+GARIS+RESET)
    pilih=input("Pilih: ")
    if pilih=="0": return
    data = load_pass()
    temen_str = ""
    if data.get("temen"):
        temen_str = "\nPassword Temen:\n"
        for nama,pw in data["temen"].items():
            temen_str += f"- {nama} : {pw}\n"
    pesan = f"""👑 KING NANZ AI - nanzTools v{VERSION} 👑

Bro, cobain tools Termux gw, GG parah! 🔥

Fitur:
🤖 AI Chat Gratis (Groq, ngebut!)
🧮 Kalkulator, 📷 QR, 🎨 Ganti Tema
🎲 Game, 🕐 Jam LIVE, 🔍 Cek IP, + banyak lagi!
🔄 Auto Update!

Cara Install (2 menit):
1. Install Termux
2. Paste ini di Termux:
git clone https://github.com/{GITHUB_USER}/{REPO_NAME}.git
cd {REPO_NAME}
pip install requests
python king.py

Password: kingnanz

Dibikin sama King Nanz 👑
GitHub: github.com/{GITHUB_USER}/{REPO_NAME}
Kasih ⭐ Star ya brayh!"""
    if pilih=="1":
        nomor = input("Nomor WA Temen (cth 628123456789, tanpa +): ").strip()
        if not nomor:
            print(R+"Nomor kosong!"+RESET); time.sleep(1); return
        nomor = nomor.replace("+","").replace(" ","").replace("-","")
        if nomor.startswith("0"): nomor = "62" + nomor[1:]
        link = "https://wa.me/" + nomor + "?text=" + urllib.parse.quote(pesan)
        print(G+f"\nMembuka WhatsApp ke {nomor}..."+RESET)
        if shutil.which("termux-open-url"):
            os.system(f'termux-open-url "{link}"')
        elif shutil.which("xdg-open"):
            os.system(f'xdg-open "{link}"')
        else:
            print(C+f"\nLink WA nya:\n{link}"+RESET)
        kembali()
    elif pilih=="2":
        print(Y+"Membuat file share..."+RESET)
        src = None
        for p in [os.path.expanduser("~/king.py"), "king.py", "/sdcard/Download/king.py"]:
            if os.path.exists(p): src = p; break
        if not src:
            print(R+"File king.py tidak ketemu!"+RESET); kembali(); return
        outzip = "/sdcard/Download/king_nanz.zip"
        os.makedirs("/sdcard/Download", exist_ok=True)
        import zipfile
        with zipfile.ZipFile(outzip, "w") as z:
            z.write(src, "king.py")
            readme = f"KING NANZ TOOLS v{VERSION}\n\nCara pakai:\n1. Install Termux\n2. pkg install python mpv -y\n3. python king.py\n4. Password: kingnanz\nGitHub: github.com/{GITHUB_USER}/{REPO_NAME}\n"
            z.writestr("CARA_PAKAI.txt", readme)
        print(G+f"\nBerhasil! File ada di:\n{outzip}"+RESET)
        if shutil.which("termux-share"):
            mau = input("Langsung share via termux-share? (y/n): ")
            if mau.lower()=="y":
                os.system(f'termux-share -a send "{outzip}"')
        kembali()
    elif pilih=="3":
        print(C+GARIS+RESET); print(PUTIH+pesan+RESET); print(C+GARIS+RESET)
        print(Y+"Copy pesan di atas, kirim manual ke temen lu!"+RESET)
        kembali()
    else: print(R+"Pilihan salah!"+RESET); time.sleep(1)
def find_mp3():
    files=[]
    for d in MUSIC_DIRS:
        if os.path.isdir(d):
            for root, dirs, filenames in os.walk(d):
                if "Android" in root or ".cache" in root: continue
                if root.count(os.sep) - d.count(os.sep) > 3:
                    dirs[:] = []; continue
                for fn in filenames:
                    if fn.lower().endswith((".mp3",".m4a",".wav",".ogg",".flac")):
                        files.append(os.path.join(root, fn))
                if d in ["/sdcard","/storage/emulated/0"] and root == d:
                    dirs[:] = [x for x in dirs if x in ["Music","Download","DCIM","WhatsApp"]]
    return sorted(list(dict.fromkeys(files)))
def play_file(path):
    global MUSIC_PROC
    if shutil.which("mpv"):
        MUSIC_PROC=subprocess.Popen(["mpv","--no-video","--really-quiet",path],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return True
    elif shutil.which("termux-media-player"):
        subprocess.run(["termux-media-player","play",path]); MUSIC_PROC="termux"; return True
    elif shutil.which("ffplay"):
        MUSIC_PROC=subprocess.Popen(["ffplay","-nodisp","-autoexit","-loglevel","quiet",path],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); return True
    else:
        print(R+"[!] mpv belum ada! Ketik: pkg install mpv -y"+RESET); input("Enter untuk kembali..."); return False
def stop_music():
    global MUSIC_PROC
    if MUSIC_PROC=="termux": subprocess.run(["termux-media-player","stop"])
    elif MUSIC_PROC:
        try: MUSIC_PROC.terminate()
        except: pass
        try: MUSIC_PROC.wait(timeout=1)
        except:
            try: MUSIC_PROC.kill()
            except: pass
    MUSIC_PROC=None
def menu_music():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== MUSIC KING NANZ ==="+RESET); print(Y+"Mencari lagu..."+RESET)
    files=find_mp3()
    if not files:
        print(R+GARIS+RESET); print(R+"Tidak ada musik ditemukan!"+RESET)
        print(PUTIH+"Taruh di /sdcard/Music atau /sdcard/Download"+RESET)
        print(R+GARIS+RESET); kembali(); return
    print(G+f"Ditemukan {len(files)} lagu:\n"+RESET)
    for i,f in enumerate(files,1):
        print(f"{Y}{i}. {PUTIH}{os.path.basename(f)}{RESET}"); print(f"   {C}{f}{RESET}")
    print(C+GARIS+RESET); print(f"{R}0. Kembali{RESET}")
    try: pilih=int(input(f"\n{C}Pilih lagu (nomor): {RESET}"))
    except: return
    if pilih==0: return
    if 1<=pilih<=len(files):
        if MUSIC_PROC: stop_music()
        print(G+f"\nMemutar: {os.path.basename(files[pilih-1])}"+RESET)
        play_file(files[pilih-1]); time.sleep(1.5)
    else: print(R+"Nomor salah!"+RESET); time.sleep(1)
def menu_download():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== DOWNLOAD LAGU / VIDEO KING NANZ ==="+RESET); print(C+GARIS+RESET)
    print(f"{G}1. Download Lagu MP3 (dari YouTube){RESET}")
    print(f"{G}2. Download Video MP4 (dari YouTube){RESET}")
    print(f"{R}0. Kembali{RESET}"); print(C+GARIS+RESET)
    pilih=input("Pilih: ")
    if pilih=="0": return
    if pilih not in ["1","2"]:
        print(R+"Pilihan salah!"+RESET); time.sleep(1); return
    if not shutil.which("yt-dlp"):
        print(Y+"Install yt-dlp dulu..."+RESET); os.system("pkg install python -y && pip install -U yt-dlp")
    url=input("Paste Link YouTube nya: ").strip()
    if not url:
        print(R+"Link kosong!"+RESET); time.sleep(1); return
    outdir="/sdcard/Download/KingNanz"; os.makedirs(outdir, exist_ok=True)
    print(Y+"\nDownloading... tunggu sampe selesai..."+RESET)
    if pilih=="1":
        os.system(f'yt-dlp -x --audio-format mp3 -o "{outdir}/%(title)s.%(ext)s" "{url}"')
        print(G+"\nBerhasil! Lagu kesimpen di Download/KingNanz"+RESET)
    else:
        os.system(f'yt-dlp -f "best[ext=mp4]" -o "{outdir}/%(title)s.%(ext)s" "{url}"')
        print(G+"\nBerhasil! Video kesimpen di Download/KingNanz"+RESET)
    kembali()
def menu_info():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== INFO SYSTEM ==="+RESET); os.system("uname -a; echo ---; df -h | head -n 5"); kembali()
def menu_jam_live():
    try:
        while True:
            os.system("clear; printf '\033[3J'") # clear + hapus history
            print(C+GARIS+RESET)
            print(f"{Y} Zona Waktu : {G}WIB - Asia/Jakarta{RESET}")
            print(f"{Y} Tanggal    : {G}{now.strftime('%A, %d-%m-%Y')}{RESET}")
            print(f"{G} Jam        : {Y}{now.strftime('%H:%M:%S')} WIB{RESET}")
            print(C+GARIS+RESET); print(Y+"Jam berjalan otomatis... Tekan CTRL+C untuk kembali"+RESET); time.sleep(1)
    except KeyboardInterrupt:
        print(G+"\nKembali ke menu..."+RESET); time.sleep(0.5)
def menu_kalkulator():
    while True:
        os.system("clear; printf '\033[3J'") # clear + hapus history
        print(C+"=== KALKULATOR KING NANZ ==="+RESET); print(C+GARIS+RESET)
        print(f"{G}1. Penjumlahan (+)  2. Pengurangan (-){RESET}")
        print(f"{G}3. Perkalian (x)    4. Pembagian (/) {RESET}")
        print(f"{G}5. Sisa Bagi (%)    6. Pangkat (^){RESET}")
        print(f"{G}7. Hitung Bebas{RESET}")
        print(f"{R}0. Kembali{RESET}"); print(C+GARIS+RESET)
        pilih=input("Pilih operasi (0-7): ")
        if pilih=="0": break
        if pilih not in ["1","2","3","4","5","6","7"]:
            print(R+"Pilihan salah!"+RESET); time.sleep(1); continue
        try:
            if pilih=="7":
                exp=input("Masukkan hitungan bebas: ").replace("x","*").replace("^","**")
                hasil=eval(exp); print(G+f"\nHasil: {exp} = {hasil}"+RESET)
            else:
                a=float(input("Angka pertama : ")); b=float(input("Angka kedua   : "))
                if pilih=="1": print(G+f"\nHasil: {a} + {b} = {a+b}"+RESET)
                elif pilih=="2": print(G+f"\nHasil: {a} - {b} = {a-b}"+RESET)
                elif pilih=="3": print(G+f"\nHasil: {a} x {b} = {a*b}"+RESET)
                elif pilih=="4":
                    if b==0: print(R+"\nTidak bisa dibagi 0 King!"+RESET)
                    else: print(G+f"\nHasil: {a} / {b} = {a/b}"+RESET)
                elif pilih=="5": print(G+f"\nHasil: {a} % {b} = {a%b}"+RESET)
                elif pilih=="6": print(G+f"\nHasil: {a} ^ {b} = {a**b}"+RESET)
        except Exception as e: print(R+f"\nAngka salah! ({e})"+RESET)
        print(C+GARIS+RESET); lagi=input("Hitung lagi? (y/n): ")
        if lagi.lower()!="y": break
def menu_game():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    print(C+"=== TEBAK ANGKA 1-10 ==="+RESET); angka=random.randint(1,10)
    for i in range(3):
        try: t=int(input(f"Tebakan {i+1}/3: "))
        except: continue
        if t==angka: print(G+"BENAR! King Nanz GG!"+RESET); break
        elif t<angka: print(Y+"Terlalu kecil!"+RESET)
        else: print(Y+"Terlalu besar!"+RESET)
    else: print(R+f"Gagal! Jawabannya {angka}"+RESET)
    kembali()
def menu_quotes():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    q=["Jangan menyerah, King Nanz masih berjuang.","Sukses itu dari konsistensi, bukan sekali jadi.","Gagal itu biasa, yang penting bangkit lagi.","Fokus satu tujuan sampai selesai.","Hari ini capek, besok bangga."]
    print(C+"=== QUOTES KING NANZ ==="+RESET); print(G+random.choice(q)+RESET); kembali()
def pilih_tema():
    global G
    # clear dimatiin
    print('=== PILIH TEMA KING ===')
    print('1. Merah Darah')
    print('2. Hijau Hacker')
    print('3. Ungu King')
    print('4. Biru Es')
    print('5. Kuning Emas')
    print('0. Kembali')
    pil=input('Pilih (0-5): ').strip()
    if pil in ['1','2','3','4','5']:
        open('tema.txt','w').write(pil)
        G={'1':'\033[91m','2':'\033[92m','3':'\033[95m','4':'\033[94m','5':'\033[93m'}.get(pil, G)
        print('Tema ke-'+pil+' aktif! Buka lagi biar warna berubah.')
    input('Enter buat lanjut...')

def pilih_tema():
    global G
    # clear dimatiin
    print('=== PILIH TEMA KING ===')
    print('1. Merah Darah')
    print('2. Hijau Hacker')
    print('3. Ungu King')
    print('4. Biru Es')
    print('5. Kuning Emas')
    print('0. Kembali')
    pil=input('Pilih (0-5): ').strip()
    if pil in ['1','2','3','4','5']:
        open('tema.txt','w').write(pil)
        G={'1':'\033[91m','2':'\033[92m','3':'\033[95m','4':'\033[94m','5':'\033[93m'}.get(pil, G)
        print('Tema ke-'+pil+' aktif! Buka lagi biar warna berubah.')
    input('Enter buat lanjut...')

def baca_arp():
    hasil = []
    try:
        with open('/proc/net/arp') as f:
            rows = f.read().splitlines()[1:]
        for b in rows:
            parts = b.split()
            if len(parts) >= 4 and parts[3] != '00:00:00:00:00:00':
                hasil.append((parts[0], parts[3]))
    except Exception as e:
        pass
    return hasil

def menu_scan_wifi():
    import socket, subprocess, time, os, sys, select, termios, tty
    from concurrent.futures import ThreadPoolExecutor
    os.system("clear; printf '\\033[3J'")
    print(C + GARIS + RESET)
    print(f"{G} SCANNER WIFI REAL-TIME KING NANZ {RESET}")
    print(f"{Y} Pencet [x] + ENTER buat keluar kapan aja!{RESET}")
    print(f"{Y} Atau CTRL+C juga bisa{RESET}")
    print(C + GARIS + RESET)
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip_lu = s.getsockname()[0]
        s.close()
    except:
        ip_lu = '127.0.0.1'
    base = '.'.join(ip_lu.split('.')[:3]) + '.'
    udah = {}
    # Bikin keyboard jadi non-blocking biar bisa cek tombol x tiap detik
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    try:
        tty.setcbreak(fd)
        def cek_tombol_x():
            r, _, _ = select.select([sys.stdin], [], [], 0)
            if r:
                ch = sys.stdin.read(1)
                if ch.lower() == 'x':
                    return True
            return False
        def cek_ip(ip):
            for port in (80, 443, 445):
                try:
                    ss = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    ss.settimeout(0.2)
                    ss.connect((ip, port))
                    ss.close()
                    return True
                except:
                    pass
            return False
        print(f"IP lu: {ip_lu} | Scan cepet dimulai...")
        time.sleep(1)
        while True:
            # Cek x sebelum scan
            if cek_tombol_x():
                print('Keluar...')
                break
            os.system("clear; printf '\\033[3J'")
            print(f"{G} SCANNER WIFI LIVE - {jam_wib().strftime('%H:%M:%S')} WIB{RESET}")
            print(f"IP lu: {ip_lu} | Total: {len(udah)} | Pencet [x] buat keluar!")
            print(C + GARIS + RESET)
            print('IP              MAC               VENDOR          MASUK JAM')
            print(C + GARIS + RESET)
            # Scan cepet pake 50 thread sekaligus
            ips = [base + str(i) for i in range(1, 255)]
            with ThreadPoolExecutor(max_workers=50) as ex:
                list(ex.map(cek_ip, ips))
            # Baca ARP habis scan
            for ip_dev, mac in baca_arp():
                if ip_dev not in udah:
                    vendor = cek_vendor(mac)
                    udah[ip_dev] = (mac, vendor, jam_wib().strftime('%H:%M:%S'))
                    print(chr(7))
            for ip_dev, (mac, vendor, jam_masuk) in sorted(udah.items()):
                if ip_dev == ip_lu:
                    label = 'HP LU'
                elif ip_dev == base + '1':
                    label = 'ROUTER'
                else:
                    label = 'DEVICE'
                print(f"{label} {ip_dev:<15} {mac:<17} {vendor:<20} {jam_masuk}")
            print(C + GARIS + RESET)
            print('Pencet [x] buat keluar! Scan lagi 3 detik...')
            for _ in range(30):
                if cek_tombol_x():
                    print('Keluar...')
                    termios.tcsetattr(fd, termios.TCSADRAIN, old)
                    return
                time.sleep(0.1)
    except KeyboardInterrupt:
        print('Balik ke menu...')
    finally:
        try:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        except:
            pass
        time.sleep(0.5)
        return

def menu_ping_game():
    import socket, time, os, sys, select, termios, tty
    os.system("clear; printf '\\033[3J'")
    print(C + GARIS + RESET)
    print(f"{G} PING GAME REAL-TIME KING NANZ {RESET}")
    print(f"{Y} Pencet [x] buat keluar kapan aja!{RESET}")
    print(C + GARIS + RESET)
    servers = [
        ('MLBB SEA', 'sg1.mobile.legends.com', 80),
        ('Free Fire', 'sg.ff.garena.com', 80),
        ('PUBG', 'pubgmobile.com', 80),
        ('Google', 'google.com', 80),
        ('TikTok', 'tiktok.com', 80),
    ]
    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)
    history = []
    try:
        tty.setcbreak(fd)
        def cek_x():
            r, _, _ = select.select([sys.stdin], [], [], 0)
            if r:
                ch = sys.stdin.read(1)
                if ch.lower() == 'x':
                    return True
            return False
        def tes_satu(host, port):
            try:
                ip = socket.gethostbyname(host)
            except:
                ip = host
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.settimeout(1.0)
                mulai = time.time()
                s.connect((ip, port))
                ms = int((time.time() - mulai) * 1000)
                s.close()
                return ms
            except:
                return 9999
        while True:
            if cek_x():
                print('Keluar...')
                break
            os.system("clear; printf '\\033[3J'")
            print(f"{G} PING GAME LIVE - {jam_wib().strftime('%H:%M:%S')} WIB | Pencet [x] buat keluar{RESET}")
            print(C + GARIS + RESET)
            print('GAME            PING      BAR                    STATUS')
            print(C + GARIS + RESET)
            total = []
            for nama, host, port in servers:
                ms = tes_satu(host, port)
                if ms < 9000:
                    total.append(ms)
                    if ms < 50:
                        warna, status, bar = G, 'SUPER', '#' * (ms // 5)
                    elif ms < 100:
                        warna, status, bar = Y, 'KENCENG', '#' * (ms // 5)
                    elif ms < 200:
                        warna, status, bar = Y, 'MAYAN KENCENG', '#' * (ms // 5)
                    else:
                        warna, status, bar = R, 'SIPUT', '#' * 20
                    print(f"{warna}{nama:<15} {ms:>4}ms   {bar:<20} {status}{RESET}")
                else:
                    print(f"{R}{nama:<15} TIMEOUT  -------------------- GAK NYAMBUNG{RESET}")
            print(C + GARIS + RESET)
            if total:
                rata = sum(total) // len(total)
                history.append(rata)
                if len(history) > 20:
                    history.pop(0)
                print(f"Rata-rata sekarang: {rata}ms | Terendah: {min(history)}ms | Tertinggi: {max(history)}ms")
                if rata < 50:
                    print(f"{G}KESIMPULAN: SUPER!{RESET}")
                elif rata < 100:
                    print(f"{Y}KESIMPULAN: KENCENG!{RESET}")
                else:
                    print(f"{R}KESIMPULAN: SIPUT, JANGAN RANK DULU, SIPUT{RESET}")
            print(C + GARIS + RESET)
            print('Update lagi 2 detik... Pencet [x] buat keluar!')
            for _ in range(20):
                if cek_x():
                    termios.tcsetattr(fd, termios.TCSADRAIN, old)
                    print('Keluar...')
                    return
                time.sleep(0.1)
    except KeyboardInterrupt:
        print('Balik ke menu...')
    finally:
        try:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)
        except:
            pass
        time.sleep(0.5)
        return

def menu_cek_link():
    import os, re
    from urllib.parse import urlparse
    os.system("clear; printf '\\033[3J'")
    print(C + GARIS + RESET)
    print(f"{G} CEK LINK PHISHING - KING NANZ {RESET}")
    print(f"{Y} Buat ngecek link tipu-tipu sebelum lu klik!{RESET}")
    print(C + GARIS + RESET)
    print(f"{Y}Contoh link tipu: faceb00k-login.xyz, bit.ly/dapet-uang-gratis{RESET}")
    print("")
    link = input(f"{G}Paste linknya disini: {RESET}").strip()
    if not link:
        print(f"{R}Link kosong bolo!{RESET}")
        kembali()
        return
    if not link.startswith('http'):
        link = 'http://' + link
    print("")
    print(f"{Y}Ngecek {link}...{RESET}")
    print(C + GARIS + RESET)
    skor = 0
    alasan = []
    try:
        parsed = urlparse(link)
        domain = parsed.netloc.lower()
        full = link.lower()
        # 1. HTTP bukan HTTPS
        if parsed.scheme == 'http':
            skor += 20
            alasan.append('Pake HTTP, bukan HTTPS (gak aman)')
        else:
            alasan.append('Pake HTTPS (bagus)')
        # 2. Pake IP bukan domain
        if re.match(r'^[0-9.]+$', domain.split(':')[0]):
            skor += 30
            alasan.append('Domainnya IP angka doang, mencurigakan!')
        # 3. Banyak subdomain
        if domain.count('.') > 3:
            skor += 15
            alasan.append(f'Kebanyakan titik ({domain.count(chr(46))}x), biasanya link palsu')
        # 4. Kata-kata tipu
        kata_tipu = ['gratis', 'hadiah', 'menang', 'giveaway', 'login', 'verify', 'bonus', 'uang', 'klaim', 'free', 'winner', 'dapatkan', 'voucher']
        ketemu = [k for k in kata_tipu if k in full]
        if ketemu:
            skor += 20
            alasan.append(f'Ada kata pancingan: {chr(44).join(ketemu)}')
        # 5. Domain mirip brand besar (typosquatting)
        brand = {'facebook': ['faceb00k', 'facebok', 'fb-', 'facebook-'], 'instagram': ['instagran', 'insta-', 'ig-'], 'google': ['goggle', 'go0gle', 'google-'], 'whatsapp': ['whatsap', 'wa-'], 'tiktok': ['tikt0k', 'tiktok-'], 'bank': ['bank-', 'bri-', 'bca-'], 'shopee': ['shopee-', 'shope-'], 'dana': ['dana-', 'danaa']}
        for asli, palsu_list in brand.items():
            for palsu in palsu_list:
                if palsu in domain and asli not in domain:
                    skor += 40
                    alasan.append(f'Mirip {asli} tapi palsu! ({domain})')
                    break
        # 6. Domain aneh / TLD murah
        tld_bahaya = ['.xyz', '.top', '.tk', '.ml', '.ga', '.cf', '.buzz', '.click', '.link', '.online']
        for tld in tld_bahaya:
            if domain.endswith(tld):
                skor += 15
                alasan.append(f'Domain {tld} sering dipake buat nipu')
                break
        # 7. Link pendek
        if any(x in domain for x in ['bit.ly', 'tinyurl', 'short', 's.id', 'cutt.ly']):
            skor += 15
            alasan.append('Link pendek, aslinya disembunyiin!')
        # 8. Ada @ di link
        if '@' in link:
            skor += 25
            alasan.append('Ada @ di link, teknik nyembunyiin domain asli!')
        # 9. Panjang banget
        if len(link) > 100:
            skor += 10
            alasan.append('Linknya panjang banget, mencurigakan')
    except Exception as e:
        skor += 20
        alasan.append(f'Gagal baca link: {e}')
    print(f"Domain: {domain}")
    print(f"Skor Bahaya: {skor}/100")
    print(C + GARIS + RESET)
    for a in alasan:
        print(f"- {a}")
    print(C + GARIS + RESET)
    if skor >= 50:
        print(f"{R}HASIL: BAHAYA! JANGAN DIKLIK!{RESET}")
        print(f"{R}Ini 99% link phishing / tipu-tipu!{RESET}")
        print(f"{Y}Jangan masukin password / OTP apapun disitu!{RESET}")
    elif skor >= 25:
        print(f"{Y}HASIL: MENCURIGAKAN! HATI-HATI!{RESET}")
        print(f"{Y}Jangan login / isi data penting dulu, cek lagi ke temen lu{RESET}")
    else:
        print(f"{G}HASIL: AMAN!{RESET}")
        print(f"{G}Link ini keliatannya aman, tapi tetep hati-hati ya{RESET}")
    print(C + GARIS + RESET)
    print(f"{Y}Tips: Kalau ada yang kirim link hadiah / login, tanya dulu yang ngirim, jangan langsung klik!{RESET}")
    kembali()


def tampil_menu_utama():
    os.system("clear; printf '\033[3J'") # clear + hapus history
    _now = jam_wib()
    print(PUTIH + BANNER_TXT + RESET)
    print(PUTIH+"   KING NANZ - MENU UTAMA | "+_now.strftime("%H:%M:%S WIB | %d-%m-%Y")+RESET)
    print(C+GARIS2+RESET); print(G+"Menu :"+RESET)
    if MUSIC_PROC: print(f"{R}1. STOP MUSIC - Matikan Musik{RESET}")
    else: print(f"{G}1. Music{RESET}")
    print(f"{G}2. Info System{RESET}")
    print(f"{G}3. Jam & Tanggal{RESET}")
    print(f"{G}4. Kalkulator{RESET}")
    print(f"{G}5. Tebak Angka{RESET}")
    print(f"{G}6. Quotes King Nanz{RESET}")
    print(f"{G}7. Download Lagu / Video{RESET}")
    print(f"{G}8. Ganti Password / Kelola Akses{RESET}")
    print(f"{G}9. Kirim Tools ke Temen via WA{RESET}")
    print(f"{G}10. Update Otomatis (GitHub){RESET}")
    print(f"{G}11. Ganti Tema Warna{RESET}")
    print(f"{G}12. KING NANZ AI 🤖{RESET}")
    print(f"{G}13. 🔍 Cek IP")
    print(f"{G}14. 📷 QR Generator")
    print(f"{G}15. 📷 OSINT")
    print(f"{G}16. Scanner WiFi - Siapa Numpang WiFi?{RESET}")
    print(f"{G}17. Ping Game + Speed WiFi{RESET}")
    print(f"{G}18. Cek Link Phishing{RESET}")
    print(f"{R}0. Exit{RESET}"); print(C+GARIS+RESET)
    sys.stdout.write("silahkan pilih king nanz : "); sys.stdout.flush()
if not cek_login(): sys.exit()
os.system("clear; printf '\033[3J'") # clear + hapus history
while True:
    tampil_menu_utama(); pilih = None
    while True:
        r, _, _ = select.select([sys.stdin], [], [], 60.0)
        if r: pilih = sys.stdin.readline().strip(); break
        else: tampil_menu_utama()
    if pilih=="1":
        if MUSIC_PROC: stop_music(); print(G+"Music dimatikan!"+RESET); time.sleep(1)
        else: menu_music()
    elif pilih=="2": menu_info()
    elif pilih=="3": menu_jam_live()
    elif pilih=="4": menu_kalkulator()
    elif pilih=="5": menu_game()
    elif pilih=="6": menu_quotes()
    elif pilih=="7": menu_download()
    elif pilih=="8": menu_ganti_password()
    elif pilih=="9": menu_share()
    elif pilih=="10": menu_update()
    elif pilih=="11": pilih_tema()
    elif pilih=="13":
        import requests
        print("\n🔍 CEK IP LU...")
        try:
            r = requests.get("http://ip-api.com/json/", timeout=10).json()
            print(f"IP: {r.get('query')}")
            print(f"Lokasi: {r.get('city')}, {r.get('regionName')}, {r.get('country')}")
            print(f"ISP: {r.get('isp')}")
            print(f"Timezone: {r.get('timezone')}")
            kembali()
        except:
            print("Gagal brayh, cek internet lu!")
            kembali()
    elif pilih=="14":
        print("\n📷 QR GENERATOR")
        teks = input("Masukin teks / link buat QR: ")
        try:
            import qrcode
            img = qrcode.make(teks)
            img.save("/storage/emulated/0/SAVE BY NANZ//storage/emulated/0/SAVE BY NANZ/qr_nanz.png")
            print("✅ Beres! Kesimpen jadi /storage/emulated/0/SAVE BY NANZ/qr_nanz.png!")
            print("File nya di: " + "/storage/emulated/0/SAVE BY NANZ/qr_nanz.png")
            print("Buka di Galeri / File Manager lu ya!")
            kembali()
        except:
            print("QR Code belum ke-install, lagi auto install dulu ya... tunggu bentar...")
        import subprocess, sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "qrcode", "pillow", "-q"])
        print("✅ Berhasil ke-install! Coba lagi ya, pencet 14 lagi!")
        import qrcode
        img = qrcode.make(teks)
        img.save("/storage/emulated/0/SAVE BY NANZ/qr_nanz.png")
        print("✅ Beres! Kesimpen di /storage/emulated/0/SAVE BY NANZ/qr_nanz.png!")
        kembali()
    elif pilih=="16":
        menu_scan_wifi()
    elif pilih=="17":
        menu_ping_game()
    elif pilih=="18":
        menu_cek_link()
    elif pilih=="12": menu_king_ai()
    
    elif pilih=="15":
        def parse_emv(s):
            i=0; out={}
            while i < len(s)-4:
                try:
                    tag=s[i:i+2]; ln=int(s[i+2:i+4]); val=s[i+4:i+4+ln]
                    out[tag]=val; i+=4+ln
                except: break
            return out
        while True:
            clear()
            print("\n🕵️ MENU OSINT LENGKAP - KING NANZ")
            print("1. OSINT QRIS - Cek QRIS Asli/Palsu")
            print("2. OSINT Domain - Cek Website / WHOIS")
            print("3. OSINT IP - Cek Lokasi IP")
            print("4. OSINT Username - Cek Username di Sosmed")
            print("5. OSINT URL - Cek Link Phising / Penipu")
            print("6. OSINT Email - Cek Email Valid / Palsu")
            print("7. OSINT Foto - Cek EXIF / Lokasi Foto")
            print("0. Kembali")
            o = input("Pilih OSINT: ").strip()
            if o=="0":
                break
            elif o=="1":
                print("\n--- OSINT QRIS ---")
                data = input("Paste isi QRIS (000201...): ").strip()
                if not data.startswith("0002"):
                    print("Bukan QRIS! Harus diawali 000201"); kembali(); continue
                try:
                    d = parse_emv(data)
                    print(f"Merchant Name : {d.get('59','-')}")
                    print(f"Kota          : {d.get('60','-')}")
                    print(f"Negara        : {d.get('58','-')}")
                    sub26 = parse_emv(d.get('26','')) if '26' in d else {}
                    sub51 = parse_emv(d.get('51','')) if '51' in d else {}
                    print(f"NMID          : {sub26.get('01', sub51.get('02','-'))}")
                    print(f"Nama QRIS     : {sub26.get('02', sub51.get('03','-'))}")
                    print("TIPS: Kalau nama beda sama nama toko, JANGAN TRANSFER!")
                except Exception as e: print(f"Gagal: {e}")
                kembali()
            elif o=="2":
                dom = input("Domain (ex: google.com): ").strip().replace("https://","").replace("http://","").split("/")[0]
                try:
                    import socket, requests
                    ip = socket.gethostbyname(dom)
                    print(f"\nDomain: {dom} | IP: {ip}")
                    print(f"WHOIS: https://who.is/whois/{dom}")
                    print(f"DNS: https://dnschecker.org/#A/{dom}")
                    print(f"SSL: https://www.ssllabs.com/ssltest/analyze.html?d={dom}")
                    r = requests.get(f"http://ip-api.com/json/{ip}", timeout=10).json()
                    print(f"Lokasi Server: {r.get('country')} - {r.get('city')} | ISP: {r.get('isp')}")
                except Exception as e: print(f"Gagal: {e}")
                kembali()
            elif o=="3":
                ip = input("IP (kosongin = IP lu): ").strip()
                try:
                    import requests
                    url = f"http://ip-api.com/json/{ip}" if ip else "http://ip-api.com/json/"
                    r = requests.get(url, timeout=10).json()
                    print(f"\nIP: {r.get('query')} | Negara: {r.get('country')} - {r.get('city')}")
                    print(f"ISP: {r.get('isp')} | Org: {r.get('org')} | Timezone: {r.get('timezone')}")
                    print(f"Proxy/VPN: {r.get('proxy')} | Maps: https://www.google.com/maps?q={r.get('lat')},{r.get('lon')}")
                except: print("Gagal!")
                kembali()
            elif o=="4":
                user = input("Username: ").strip()
                if not user: continue
                print(f"\nCek username: {user}")
                links = [f"https://github.com/{user}", f"https://instagram.com/{user}", f"https://x.com/{user}", f"https://tiktok.com/@{user}", f"https://www.youtube.com/@{user}", f"https://www.facebook.com/{user}", f"https://www.linkedin.com/in/{user}", f"https://t.me/{user}", f"https://steamcommunity.com/id/{user}", f"https://www.twitch.tv/{user}"]
                try:
                    import requests
                    for u in links:
                        try:
                            c = requests.get(u, timeout=5, headers={"User-Agent":"Mozilla/5.0"}).status_code
                            print(f"[{'ADA' if c==200 else 'GAK ADA / '+str(c)}] {u}")
                        except: print(f"[?] {u}")
                except: 
                    for u in links: print(u)
                kembali()
            elif o=="5":
                url = input("Paste link yg dicurigai: ").strip()
                print(f"\nLink: {url}")
                print(f"Cek VirusTotal: https://www.virustotal.com/gui/search/{url}")
                print(f"Cek Google Safe: https://transparencyreport.google.com/safe-browsing/search?url={url}")
                print(f"Cek URLScan: https://urlscan.io/search/#page.url%3A%22{url}%22")
                print("TIPS: Kalau domain mirip tapi beda 1 huruf (ex: bca-bank.com) = PHISING!")
                kembali()
            elif o=="6":
                email = input("Email: ").strip()
                import re, socket
                if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                    print("Format email SALAH!"); kembali(); continue
                dom = email.split("@")[1]
                print(f"Email: {email} | Domain: {dom}")
                try:
                    mx = socket.getaddrinfo(dom, None)
                    print("MX / Domain: AKTIF (domain ada)")
                except: print("Domain GAK AKTIF / palsu!")
                if dom in ["tempmail.com","10minutemail.com","guerrillamail.com","mailinator.com","yopmail.com"]:
                    print("WARNING: Email sekali pakai / disposable!")
                else: print("Bukan email disposable umum")
                print(f"Cek domain: https://who.is/whois/{dom}")
                kembali()
            elif o=="7":
                try:
                    from PIL import Image
                    from PIL.ExifTags import TAGS
                except ImportError:
                    print("Pillow belum ada, lagi auto install...")
                    import os
                    os.system("pip install Pillow -q")
                    from PIL import Image
                    from PIL.ExifTags import TAGS
                    print("Pillow berhasil di-install!")
                import os, glob
                nama = input("Nama foto (ex: 91772_9.jpg): ").strip()
                if not nama:
                    print("Nama kosong!"); kembali(); continue
                # Cari di DCIM aja, gak usah list semua
                folders = ["/sdcard/DCIM/Camera", "/sdcard/DCIM", "/sdcard/Pictures"]
                path = ""
                for f in folders:
                    if os.path.exists(f):
                        hasil = glob.glob(os.path.join(f, "**", nama), recursive=True)
                        if hasil:
                            path = hasil[0]; break
                if not path and os.path.exists(nama):
                    path = nama
                if not path:
                    print(f"Gak ketemu {nama} di DCIM! Cek namanya bener gak.")
                    print("Coba cek: ls /sdcard/DCIM/Camera/ | grep 91772")
                    kembali(); continue
                print(f"Ketemu: {path}")
                try:
                    img = Image.open(path)
                    print(f"Ukuran: {img.size} | Format: {img.format}")
                    exif = img._getexif()
                    if not exif:
                        print("Gak ada EXIF (foto dari WA/IG / udah diedit)")
                    else:
                        for tag_id, val in exif.items():
                            tag = TAGS.get(tag_id, tag_id)
                            if tag in ["DateTime","Make","Model","GPSInfo","Software","DateTimeOriginal"]:
                                print(f"{tag}: {val}")
                except Exception as e:
                    print(f"Gagal buka foto: {e}")
                kembali(); continue
                print(f"Ketemu {len(all_foto)} foto terbaru:")
                for i, fp in enumerate(all_foto, 1):
                    nama = os.path.basename(fp)
                    print(f"{i}. {nama} - {fp}")
                print("0. Ketik path manual")
                pilih_foto = input("\nPilih nomor foto (1-20) / 0 manual: ").strip()
                if pilih_foto == "0":
                    path = input("Path foto manual: ").strip()
                else:
                    try:
                        path = all_foto[int(pilih_foto)-1]
                    except:
                        print("Nomor salah!"); kembali(); continue
                print(f"\nLu pilih: {path}")
                try:
                    img = Image.open(path)
                    print(f"Ukuran: {img.size} | Format: {img.format}")
                    exif = img._getexif()
                    if not exif:
                        print("Gak ada EXIF (foto dari WA/IG / udah diedit)")
                    else:
                        for tag_id, val in exif.items():
                            tag = TAGS.get(tag_id, tag_id)
                            if tag in ["DateTime","Make","Model","GPSInfo","Software","DateTimeOriginal"]:
                                print(f"{tag}: {val}")
                        print("TIPS: Kalau ada GPS, foto itu nyimpen lokasi motretnya!")
                except Exception as e:
                    print(f"Gagal buka foto: {e}")
                kembali()
            else: print("Pilihan salah!")

    elif pilih=="0":
        if MUSIC_PROC: stop_music()
        banner_exit(); break
    else: print(R+"Pilihan salah!"+RESET); time.sleep(1)

# === TAMBAHAN KING NANZ: QR + CEK IP ===
def cek_ip():
    import requests
    print("\n🔍 CEK IP LU...")
    try:
        r = requests.get("http://ip-api.com/json/", timeout=10).json()
        print(f"IP: {r.get('query')}")
        print(f"Lokasi: {r.get('city')}, {r.get('regionName')}, {r.get('country')}")
        print(f"ISP: {r.get('isp')}")
        print(f"Timezone: {r.get('timezone')}")
        kembali()
    except:
        print("Gagal brayh, cek internet lu!")
        kembali()

def qr_generator():
    print("\n📷 QR GENERATOR")
    teks = input("Masukin teks / link buat QR: ")
    if not teks.strip():
        print("Kosong brayh!")
        return
    try:
        import qrcode
        img = qrcode.make(teks)
        img.save("/storage/emulated/0/SAVE BY NANZ//storage/emulated/0/SAVE BY NANZ/qr_nanz.png")
        print("✅ Beres! Kesimpen jadi /storage/emulated/0/SAVE BY NANZ/qr_nanz.png, cek di galeri / file manager!")
        print("File nya di: " + "/storage/emulated/0/SAVE BY NANZ/qr_nanz.png")
        print("Buka di Galeri / File Manager lu ya!")
        kembali()
    except:
        print("QR Code belum ke-install, lagi auto install dulu ya... tunggu bentar...")
        import subprocess, sys
        subprocess.check_call([sys.executable, "-m", "pip", "install", "qrcode", "pillow", "-q"])
        print("✅ Berhasil ke-install! Coba lagi ya, pencet 14 lagi!")
        import qrcode
        img = qrcode.make(teks)
        img.save("/storage/emulated/0/SAVE BY NANZ/qr_nanz.png")
        print("✅ Beres! Kesimpen di /storage/emulated/0/SAVE BY NANZ/qr_nanz.png!")
        kembali()
        print(f"Link QR online: https://api.qrserver.com/v1/create-qr-code/?data={teks}")
