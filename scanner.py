import os
import subprocess
import requests
import json
import time

# Konfigurasi dari Environment Variables
DISCORD_WEBHOOK_URL = os.getenv("DISCORD_WEBHOOK_URL")
SCAN_DIRECTORY = os.getenv("SCAN_DIRECTORY", "/plugins")
SCAN_INTERVAL = int(os.getenv("SCAN_INTERVAL", "3600")) # Dalam detik (default 1 jam)

def send_discord_notification(message):
    if not DISCORD_WEBHOOK_URL:
        print("Discord Webhook URL tidak dikonfigurasi.")
        return

    payload = {
        "content": "🚨 **Antivirus Alert!**",
        "embeds": [
            {
                "title": "Hasil Pemindaian Virus",
                "description": message,
                "color": 15158332 # Merah
            }
        ]
    }

    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=payload)
        response.raise_for_status()
        print("Notifikasi berhasil dikirim ke Discord.")
    except Exception as e:
        print(f"Gagal mengirim notifikasi ke Discord: {e}")

def run_scan():
    print(f"Memulai pemindaian di: {SCAN_DIRECTORY}")
    
    # Menjalankan clamscan
    # -r: recursive
    # -i: hanya tampilkan file yang terinfeksi
    try:
        result = subprocess.run(
            ["clamscan", "-r", "-i", SCAN_DIRECTORY],
            capture_output=True,
            text=True
        )
        
        output = result.stdout.strip()
        
        if output:
            print("Virus terdeteksi!")
            send_discord_notification(f"Ditemukan ancaman di direktori `{SCAN_DIRECTORY}`:\n```\n{output}\n```")
        else:
            print("Tidak ada virus yang terdeteksi.")
            
    except Exception as e:
        print(f"Terjadi kesalahan saat pemindaian: {e}")

if __name__ == "__main__":
    print("Layanan Antivirus dimulai...")
    # Pastikan database ClamAV diperbarui saat startup
    print("Memperbarui database virus...")
    subprocess.run(["freshclam"])
    
    while True:
        run_scan()
        print(f"Menunggu {SCAN_INTERVAL} detik untuk pemindaian berikutnya...")
        time.sleep(SCAN_INTERVAL)
