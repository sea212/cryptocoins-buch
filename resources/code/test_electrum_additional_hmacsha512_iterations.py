# -*- coding: utf-8 -*-
#!/usr/bin/env python3

#from binascii import hexlify
from random import randint
import hashlib
import hmac

#def bh2u(x):
#    return hexlify(x).decode('ascii')

def is_new_seed(x, prefix="01"):
    s = hmac.new(b"Seed version", x.encode('utf8'), hashlib.sha512).hexdigest()

    return s.startswith(prefix)

def get_mean_count(string="Teststring", iterations=(1<<8), prefix="01"):
    total = 0

    for i in range(0, iterations):
        counter = 1

        while True:
            if is_new_seed(string+str(randint(0,(1<<143))), prefix): break
            counter += 1

        total += counter

    return int(total/iterations)

if __name__ == "__main__":
    print("Mean (additional hmac-sha512) iteration count for standard version number: %d" % get_mean_count())
    print("Mean (additional hmac-sha512) iteration count for Segwit/2FA version number: %d" % get_mean_count(prefix="101"))

    

