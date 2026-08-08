import time
import requests
from playwright.sync_api import sync_playwright

PROXY_REBOOT_URL = "https://proxy-seller.com/modem/reboot/13180c98-1db9-469b-80b1-caff67114fe2"
TARGET_URL = "https://games9955.blogspot.com/"
PROXY_SERVER = "socks5://habibgamin99:tTq47jC6Wd@79.127.160.49:55005"

def change_ip():
    print("[*] Changing IP via Proxy-Seller reboot link...")
    try:
        response = requests.get(PROXY_REBOOT_URL, timeout=30)
        if response.status_code == 200:
            print("[+] IP changed successfully!")
        else:
            print("[-] IP change status code:", response.status_code)
    except Exception as e:
        print("[-] Notice: IP reboot request timed out, proceeding...")
    print("[*] Waiting 30 seconds for IP to stabilize...")
    time.sleep(30)

def run_automation():
    print("[*] Launching browser session with SOCKS5 Proxy...")
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(proxy={"server": PROXY_SERVER})
        pages = [context.new_page() for _ in range(4)]
        
        for i, page in enumerate(pages):
            print(f"[-] Opening target URL in tab {i+1}...")
            try:
                page.goto(TARGET_URL, timeout=60000)
            except Exception as e:
                print(f"[-] Error loading page in tab {i+1}: {e}")

        print("[*] Performing slow scrolling and clicks across tabs for 1 minute...")
        start_time = time.time()
        
        while time.time() - start_time < 60:
            for page in pages:
                try:
                    page.evaluate("window.scrollBy({top: 250, behavior: 'smooth'});")
                    page.mouse.click(300, 300)
                    time.sleep(1)
                    page.mouse.click(400, 400)
                except:
                    pass
            time.sleep(5)

        print("[*] Session duration completed. Closing browser session...")
        browser.close()

def main():
    print("\n" + "="*50)
    print("[*] Starting automated cycle on GitHub Actions...")
    print("="*50)
    
    change_ip()
    run_automation()
    print("[*] Cycle finished successfully!")

if __name__ == "__main__":
    main()
