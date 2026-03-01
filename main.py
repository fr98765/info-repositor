import requests
import socket
import os

def banner():
       print("""
       
###################################################
     #     MY CUSTOM OSINT TOOL
#   
     #
     
###################################################
  """)

def check_username(username):
    print(f"\n[*] Searching for Username:
    {username}")
    platforms = {
            "instagram": f"https://www.instagram.com/{username}",
            "Github": f"https://github.com/{username}",
            "Twitter": f"https://twitter.com/{username}"
    }
    for name, url in plateforms.items():
        try:
            r = requests.get(url,timeout=5)
            if r .status_code ==200:
                print(f"[+] found on{name}: {url}")
                         else:
                            print(f"[-] Not found on{name}")
                        except:
                            print(f"[!] Error checking{name}")
    def get_ip_info(domain):
        print(f"\n[*] Getting ip for domain: {domain}")
        try:
            ip= socket.gethostbyname(domain)
            print(f"[+] IP Address: {ip}")
        except:
            print("[!] could not resolve domain.")
        def main():
            banner()
            print("1. username search")
            print("2. domain to IP")
            print("3. Exit")

        choice = input("\nchoose an option:")
        if choice == '1':
            user = input("Enter Username: ")
            check_username(user)
            elif choice == '2':
                dom = input("instagram.com: ")
                get_ip_info(dom)
                else:
                    exit()
        
        if __name__== "__main__":
            main()