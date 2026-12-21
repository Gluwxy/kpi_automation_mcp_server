from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash

password_hash = PasswordHash.recommended()


oauth2 = OAuth2PasswordBearer(tokenUrl="api/users/token")
