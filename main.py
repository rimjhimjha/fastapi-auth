from fastapi import FastAPI,Depends,HTTPException
from fastapi.security import HTTPBasic,HTTPBasicCredentials
from typing import Annotated
import bcrypt


app = FastAPI()

security = HTTPBasic()


#credentials

username = "Rimjhim"
pwd = "Mafia"
hash= bcrypt.hashpw(pwd.encode('utf-8'), bcrypt.gensalt())
print(hash)

@app.get("/")
def secret_response(credential: Annotated[HTTPBasicCredentials,Depends(security)]):
    password_match = bcrypt.checkpw(
        credential.password.encode('utf-8'),hash
    )
    if  password_match:
        return {'secret':'abc'}
    raise HTTPException(status_code= 401, headers={"WWW-Authenticate": "Basic"})