import hashlib

blockchain_db = {}

def generate_hash(filepath):
    with open(filepath, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def store_hash(hash_value):
    blockchain_db[hash_value] = True
    return hash_value

def verify_hash(filepath):
    file_hash = generate_hash(filepath)
    return blockchain_db.get(file_hash, False)