from passlib.context import CryptContext 
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto") 
def hash_password(password: str):
    return pwd.hash(password)