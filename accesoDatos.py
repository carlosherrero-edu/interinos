# -*- coding: utf-8 -*-
#from conectoresBD import *
from conectoresMaria import *
from constantes import estados
"""
    Clase que contiene todos los métodos de consulta SQL en modo lectura a la base de datos
"""

def contarVacantesLibres(conexion):

    """
        Método que cuenta el número de vacantes en la tabla Vacante que no tienen asignado un adjudicatario
        Entradas:
        --------
            conexion : Cadena de conexión a la base de datos
        Salidas:
        -------
            vacantes : int
                Número de vacantes sin adjudicatario
        Excepciones:
        ------------
            Si se produce cualquer excepción, devuelve None
    """
    
    try:
        
        cursor=abreCursor(conexion)
        consulta= '''select count(*) from Vacante where adjudicatario is null'''
        cursor.execute(consulta)
        vacantes=cursor.fetchone()[0]
        cierraCursor(cursor)
        return vacantes
        
    except:
        return None
    #fin del método

def contarVacantesEspecialidad(conexion,especialidad):

    """
        Método que cuenta el número de vacantes no asignadas en una especialidad
            Entradas:
            --------
                conexion : Cadena de conexión a la base de datos
                especialidad: string
                    código de la especialidad a buscar
            Salidas:
            -------
                vacantes : int
                    Número de vacantes sin adjudicatario de la especialidad indicada
            Excepciones:
            ------------
                Si se produce cualquer excepción, devuelve None
    """

    try:
        
        cursor=abreCursor(conexion)
        consulta= '''select count(*) from Vacante 
                        where codEspecialidad=? and adjudicatario is null'''
        cursor.execute(consulta,(especialidad,))
        vacantes=cursor.fetchone()[0]           #sólo nos interesa el primer registro
        cierraCursor(cursor)
        return vacantes
        
    except:
        return None
    #fin del método


def leerListaEspecialidades(conexion):
    """
    Método que obtiene una lista ordenada de códigos de especialidad
    Entradas:
    --------
        conexion : Cadena de conexión a la base de datos
    Salidas:
    -------
        especialidades : list
            Lista con los códigos de especialidades ordenadas ascendentemente
    Excepciones:
    ------------
        Si se produce cualquer excepción, devuelve None
    """
    
    try:
        cursor=abreCursor(conexion)
        consulta= '''select codEspecialidad from V_Especialidad order by 1'''
        cursor.execute(consulta)
        especialidades=cursor.fetchall()
        cierraCursor(cursor)
        return especialidades
    except:
        return None
    #fin del método

def leerListaCandidatos(conexion,especialidad):

    """
        Método que lee la lista de candidatos de una especialidad, por orden de prioridad
        Entradas:
        --------
            conexion : Cadena de conexión a la base de datos
            especialidad: string
                Código de la especialidad que nos interesa
        Salidas:
        -------
            listaCandidatos : list
                Lista ordenada de candidatos de la especialidad pedida. 
                Cada elemento de la lista es una tupla con dos elementos: (número de orden en la especialidad , DNI)
        Excepciones:
        ------------
            Si se produce cualquer excepción, devuelve None
    """
    
    try:
        cursor=abreCursor(conexion)
        consulta= '''select orden,documento from Lista
                        where codEspecialidad=?
                        order by 1'''
        cursor.execute(consulta,(especialidad,))
        listaCandidatos=cursor.fetchall()
        cierraCursor(cursor)
        return listaCandidatos
    except:
        return None
    #fin del método


def buscarVacanteLibre(conexion,centro,especialidad):
    """
    Método para recuperar la posición de la primera vacante libre en un centro y especialidad dados
    Entradas:
    --------
        conexion : Cadena de conexión a la base de datos
        centro: string
            Código del centro
        especialidad: string
            Código de la especialidad
    Salidas:
    -------
        posicion : int
            Posición o número de orden de la primera vacante libre
    Excepciones:
    ------------
        Si se produce cualquer excepción, devuelve None
    """
    
    try:
        cursor=abreCursor(conexion)
        consulta= '''select orden
                        from Vacante
                        where codCentro=? and codEspecialidad=? and adjudicatario is null
                        order by orden'''
        cursor.execute(consulta,(centro,especialidad,))
        #si la hay, sólo nos interesa recuperar la primera vacante libre
        posicion=cursor.fetchone()[0]
        cierraCursor(cursor)
        return posicion
    except:
        return None
    #fin del método


def buscarPeticionesCandidato(conexion,candidato, especialidad):
    """
    Método que recupera las peticiones que un candidato  ha efectuado en una especialidad, por orden de petición
    Entradas:
    --------
        conexion : Cadena de conexión a la base de datos
        candidato : string
            Documento identificativo del candidato
        especialidad : string
            código de la especialidad
    Salidas:
    -------
        peticiones : list
            Lista con todas las peticiones que un candidato realizó en una especialidad
            Cada elemento de la lista es una tupla con un registro de Peticion
    Excepciones:
    ------------
        Si se produce cualquer excepción, devuelve None
    """
    
    try:
        cursor=abreCursor(conexion)
        consulta= '''select *
                        from Peticion
                        where documento=? and codEspecialidad=? 
                        order by ordenPeticion'''
        cursor.execute(consulta,(candidato,especialidad,))
        peticiones=cursor.fetchall()
        cierraCursor(cursor)
        return peticiones
    except:
        return None
    #fin del método

def buscarPLazaAdjudicada(conexion,candidato):

    """
    Método que para recuperar la posible petición que se ha adjudicado a un candidato
        Entradas:
        --------
            conexion : Cadena de conexión a la base de datos
            candidato : string
                Documento identificativo del candidato
        
        Salidas:
        -------
            adjudicada : tuple
                Tupla  con la petición que ha sido adjudicada a ese candidato, si es el caso
        Excepciones:
        ------------
            Si se produce cualquer excepción, devuelve None
    """
     
    try:
        cursor=abreCursor(conexion)
        consulta= '''select *
                        from Peticion
                        where documento=? and estado=?'''
        cursor.execute(consulta,(candidato,estados['ADJUDICADA'],))
        #si la hay, será una sola plaza
        adjudicada=cursor.fetchone()
        cierraCursor(cursor)
        return adjudicada
    except:
        return None
    #fin del método


def consultarPuestosAdjudicados(conexion):
    """
    Método que recupera la lista de puestos adjudicados
    Entradas:
    --------
        conexion : Cadena de conexión a la base de datos
            Salidas:
    -------
        puestos : list
            Lista con todos los puestos que han sido adjudicados, ordenada por especialidad y centro
            Cada elemento de la lista es una tupla con la siguiente estructura:
                *código de especialidad
                *nombre de la especialidad
                *código del Centro
                *nombre del Centro
                *documento identificativo del adjudicatario
                *nombre y apellidos del adjudicatario
                *número de orden que el adjudicatario ocupa en la lista de la especialidad
                *número de preferencia de las peticiones que solicitó ese candidato
    Excepciones:
    ------------
        Si se produce cualquer excepción, devuelve None
    """
    
    consulta='''
                SELECT e.codEspecialidad, e.nombreEspecialidad, t.codCentro, t.nombreCentro, c.documento as "Adjudicatario", 
            c.nombreApellidos, l.orden as "Posición", p.ordenPeticion as Preferencia
            from vacante v inner join candidato c on v.adjudicatario=c.documento
            inner join V_Centro t on v.codCentro=t.codCentro
            inner join V_Especialidad e on v.codEspecialidad=e.codEspecialidad
            inner join Lista l on v.codEspecialidad=l.codEspecialidad and v.adjudicatario=l.documento
            inner join Peticion p on v.adjudicatario=p.documento and v.codEspecialidad=p.codEspecialidad and v.codCentro=p.codCentro
            where v.adjudicatario is not null
            order by 1,3
            '''
    try:
        cursor=abreCursor(conexion)
     
        cursor.execute(consulta)
        #recuperamos la lista de todos los puestos adjudicados
        puestos=cursor.fetchall()
        cierraCursor(cursor)
        return puestos
    except:
        return None
    #fin del método


def consultarPuestosDesiertos(conexion):
    """
    Método que recupera la lista de puestos que han quedado desiertos - sin adjudicar
    Entradas:
    --------
        conexion : Cadena de conexión a la base de datos
            Salidas:
    -------
        puestos : list
            Lista con todos los puestos que han quedado desiertos, ordenada por especialidad y centro
            Cada elemento de la lista es una tupla con la siguiente estructura:
                *código de especialidad
                *nombre de la especialidad
                *código del Centro
                *nombre del Centro
    Excepciones:
    ------------
        Si se produce cualquer excepción, devuelve None
    """
    
    consulta='''
             SELECT v.codEspecialidad, e.nombreEspecialidad, v.codCentro, t.nombreCentro
                from vacante v inner join V_Centro t on v.codCentro=t.codCentro
                inner join V_Especialidad e on v.codEspecialidad=e.codEspecialidad
                where v.adjudicatario is null
            order by 1,3
            '''
    try:
        cursor=abreCursor(conexion)
     
        cursor.execute(consulta)
        #recuperamos la lista de todos los puestos adjudicados
        puestosDesiertos=cursor.fetchall()
        cierraCursor(cursor)
        return puestosDesiertos
    except:
        return None
    #fin del método
    








