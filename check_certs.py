import ssl
import socket
import datetime
import re

# Config file with list of site
CONFIG_FILE = "sites.txt"

# create an ssl socket instance and retrieve the certificate
def get_cert_expiry(domain, port=443):
    try:
        context = ssl.create_default_context()
        with socket.create_connection((domain, port)) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                expiry_str = cert.get('notAfter')
                if expiry_str:
                    expiry = datetime.datetime.strptime(expiry_str, '%b %d %H:%M:%S %Y %Z')
                    return expiry
    except Exception as e:
        print(f"Error checking {domain}: {e}")
    return None

# Reading the list of sites 
try:
    with open(CONFIG_FILE, 'r') as f:
        domains = [line.strip() for line in f if line.strip()]
except FileNotFoundError:
    print(f"Config file {CONFIG_FILE} not found!")
    exit(1)

# Peforming the certificate check on each domain
for domain in domains:
    print(f"Checking the {domain}...")
    expiry = get_cert_expiry(domain)
    if expiry:
        print(f"Expiry date for {domain}: {expiry}")
        days_left = (expiry - datetime.datetime.now()).days
        print(f"Days until expiry: {days_left}")
    else:
        print(f"Failed to retrieve expiry for {domain}")
    print("****************")
