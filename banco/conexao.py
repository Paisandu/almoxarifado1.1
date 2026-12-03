import mysql.connector
from banco.config import CONFIG

def conectar():
    return mysql.connector.connect(**CONFIG)