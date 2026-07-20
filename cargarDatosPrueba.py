# -*- coding: utf-8 -*-
from accesoDatos import *
from conectoresMaria import *
from constantes import constantes
from tratarCsv import *
#carga de datos de prueba

"""
"""
def vaciarTablas(conexion,fichLog, fichErr):
   
    try:
        cursor=abreCursor(conexion)
        cursor.execute("delete from Peticion")
        cursor.execute("delete from Vacante")
        conexion.commit()
        fichLog.write('\nSe han vaciado correctamente las tablas para peticiones de la base de datos')
        
   
    except Exception as error:
        fichErr.write('Se produjo el siguiente error al vaciar las tablas: '+str(error))
        conexion.rollback()
        huboErrores=True
    finally:
        cierraCursor(cursor)

#fin del método





"""
"""
def cargarVacantes(conexion,fichLog, fichErr):
    #método para cargar las vacantes de prueba
    try:
        listaVacantes=leerDatosInicio(constantes['ruta_ficheros']+'/'+constantes['ficheros_inicio'][1])
        #hacemos un slicing para omitir el primer elemento de la lista, que contiene el nombre de los campos
        listaVacantes.pop(0)
        cursor=abreCursor(conexion)
        contador=0
        for registro in listaVacantes:
            consulta= '''insert into Vacante (codCentro,codEspecialidad,orden)
                        values (?,?,?)'''
            
            cursor.execute(consulta,registro)
            
            contador+=1
        #fin del recorrido
        fichLog.write('\nSe insertaron {0:d} vacantes en la tabla Vacante \n'.format(contador))
        
        conexion.commit()
        
    except Exception as error:
        fichErr.write('Se produjo el siguiente error al insertar en Vacante: '+str(error))
        huboErrores=True
        conexion.rollback()
    finally:
        cierraCursor(cursor)
    #fin del método



"""
"""
def cargarPeticiones(conexion,fichLog, fichErr):
    #método para cargar las peticiones de plazas que realiza cada candidato
    try:
        listaPeticiones=leerDatosInicio(constantes['ruta_ficheros']+'/'+constantes['ficheros_inicio'][0])
        #hacemos un slicing para omitir el primer elemento de la lista, que contiene el nombre de los campos
        listaPeticiones.pop(0)
        
        cursor=abreCursor(conexion)
        contador=0
        for registro in listaPeticiones:
            consulta= '''insert into Peticion (documento,ordenPeticion,codCentro,codEspecialidad,estado)
                        values (?,?,?,?,?)'''
            cursor.execute(consulta,registro)
            
            contador+=1
        #fin del recorrido
        fichLog.write('\nSe insertaron {0:d} peticiones de vacantes en la tabla Peticion \n'.format(contador))
        
        conexion.commit()
        
    except Exception as error:
        fichErr.write('Se produjo el siguiente error al insertar en Peticion: '+str(error))
        conexion.rollback()
        huboErrores=True
    finally:
        cierraCursor(cursor)

#fin del método




