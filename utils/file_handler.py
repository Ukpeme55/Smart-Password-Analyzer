import gzip

def load_password_set():
    password_set = {}

    with gzip.open("commonly_used_passwords.txt.gz", "rt") as f:
        for line in f:
            password_set.add(line.strip().lower())

    return password_set
load_password_set()
