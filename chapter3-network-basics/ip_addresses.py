# IP addresses can be represented in dotted decimal notation (e.g., 192.168.1.100) or hexadecimal notation. 
# Python's ipaddress module provides tools for working with IP addresses.

import ipaddress

ip = ipaddress.ip_address('192.168.1.100')
print(ip.is_private) # True