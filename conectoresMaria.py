# -*- coding: utf-8 -*-
import mariadb
from constantes import maria_config

"""
    Clase con los métodos de apertura y cierre de conexiones y manejadores de recursos de base de datos
"""


def conectar():
    """
        Método que establece una conexión con una base de datos SQLite
        Entradas:
        --------
            datos_conn : diccionario con todos los parámetros para establecer conexión con MariaDB
        Salidas:
        -------
            conn : Object
                Objeto manejador de la conexión a la base de datos
        Excepciones:
        ------------
            Si se produce cualquer excepción, devuelve None
    """
    try:
        
        conn = mariadb.connect(**maria_config)
        return conn
    except Exception:
       
        return None
#fin de la función de conexión


def desconectar(conn):
    """
        Método que libera la conexión con una base de datos SQLite
        Entradas:
        --------
            conn : Object
                Objeto manejador de la conexión a la base de datos
        Salidas:
        -------
            None
        Excepciones:
        ------------
            Si se produce cualquer excepción, imprime en consola un  aviso
    """
    try:
        conn.close()
    except:
        print('No se pudo cerrar la conexión')
# fin de la función de desconexión


def abreCursor(conn):
    """
        Método que establece y abre un cursor para manipular una base de datos SQLite
        Entradas:
        --------
            conn : Object
                Objeto manejador de la conexión a la base de datos
        Salidas:
        -------
            cursor : Object
                Objeto cursor para poder lanzar consultas a la base de datos
        Excepciones:
        ------------
            Si se produce cualquer excepción, devuelve None
    """

    try:
        cursor=conn.cursor()
        return cursor
    except:
       
        return None
#fin de la función de apertura de cursor


def cierraCursor(cursor):
    """
        Método que libera y cierra un cursor previamente abierto en  una base de datos SQLite
        Entradas:
        --------
            cursor : Object
                Objeto cursor para poder lanzar consultas a la base de datos
        Salidas:
        -------
            None
        Excepciones:
        ------------
            Si se produce cualquer excepción, imprime en consola un  aviso
    """
    
    

    try:
        cursor.close()
    except:
        print('No se pudo cerrar el cursor')
#fin de la función de cierre del cursor