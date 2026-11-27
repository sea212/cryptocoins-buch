# -*- coding: utf-8 -*-
#!/usr/bin/env python3

import math
import ecdsa

def make_seed(seed_type='standard', num_bits=132, custom_entropy=1):
    prefix = "101"
    # increase num_bits in order to obtain a uniform distibution for the last word
    bpw = math.log(2048, 2)
    num_bits = int(math.ceil(num_bits/bpw) * bpw)
    # handle custom entropy; make sure we add at least 16 bits
    n_custom = int(math.ceil(math.log(custom_entropy, 2)))
    n = max(16, num_bits - n_custom)
    #print_error("make_seed", prefix, "adding %d bits"%n)
    my_entropy = 1
    print("minimum entropy (bits): %d" % (n-bpw))
    print("maximum entropy (bits): %d" % n)
    while my_entropy < pow(2, n - bpw):
        # try again if seed would not contain enough words
        my_entropy = ecdsa.util.randrange(pow(2, n))
    print("Current entropy (bits): %f" % math.log(my_entropy, 2))
    print("Entropy after adding custom entropy (bits): %f" % math.log(custom_entropy * my_entropy, 2))
    '''while True:
        nonce += 1
        i = custom_entropy * (my_entropy + nonce)
        seed = self.mnemonic_encode(i)
        assert i == self.mnemonic_decode(seed)
        if is_old_seed(seed):
        continue
        if is_new_seed(seed, prefix):
        break
    print_error('%d words'%len(seed.split()))
    return seed'''

if __name__ == "__main__":
    make_seed()
    make_seed(custom_entropy=(1<<256))
