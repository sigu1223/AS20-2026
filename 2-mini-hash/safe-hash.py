#!/usr/bin/env python3
import hashlib
import secrets

PWD_LGT = 10
NO_PASS = 10

for _ in range(NO_PASS):
    password = "".join(secrets.choice("0123456789") for _ in range(PWD_LGT))
    print(hashlib.md5(password.encode()).hexdigest())
