from typing import Annotated
from fastapi import APIRouter,HTTPException
from mysql.connector import Error,IntegrityError,errorcode
from Pydantic import BaseModel,Field,ConfigDict,EmailStr,StringC
from pwdlib import passwordHash #pip install pwdlib
from database import Database
#registration endpoint