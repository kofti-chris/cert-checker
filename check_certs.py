import ssl
import socket
import datetime
import re

# Config file with list of site
CONFIG_FILE = "sites.txt"

# Implement Treshold Warning
TRESHOLD_DAYS = 70

# create an ssl socket instance and retrieve the certificate
def get_cert_expiry(domain, port=443):
    try:
        context = ssl.create_default_context()
        with socket.create_connection((domain, port)) as sock:
            with context.wrap_socket(sock, server_hostname=domain) as ssock:
                cert = ssock.getpeercert()
                expiry_str = cert.get('notAfter')
                if expiry_str:
                    # this is to handle the single digit nums by using regular expression
                    expiry_str = re.sub(r'([A-Za-z]{3})\s+(\d{1})\s', r'\1  \2 ', expiry_str)
                    # setting asn.1 format for the expiry date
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

        # implementation of the threshold
        if days_left < TRESHOLD_DAYS:
            print(f"WARNING: The certificate for {domain} expires in less than {TRESHOLD_DAYS} days!")
    else:
        print(f"Failed to retrieve expiry for {domain}")
    print("****************")


