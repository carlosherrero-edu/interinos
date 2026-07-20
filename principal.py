# -*- coding: utf-8 -*-
import sys
from constantes import constantes,salidas
from metodosAdjudicacion import *
import cargarDatosPrueba
import tratarFicherosLog
import generarResultadosCsv
from escribirBD import insertarEjecucion



# elementos de los que se necesita una visión global
#inicialización y apertura de la base de datos MariaDB/MySQL
conexion=conectar()
#inicialización y apertura del fichero de log
fichLog=tratarFicherosLog.abrirFicheroLog()
#inicialización y apertura del fichero de errores
fichErr=tratarFicherosLog.abrirFicheroErrores()
#variable para controlar posibles errores de ejecución
huboErrores= False


"""
Método para la carga de los datos de inicio en la base de datos

"""
def cargarDatosInicio(conexion,fichLog, fichErr):
    #ejecutamos el método para vaciar las tablaw
    cargarDatosPrueba.vaciarTablas(conexion,fichLog, fichErr)

    #a continuación ejecutamos los métodos para ir poblando cada tabla con los datos de prueba
    cargarDatosPrueba.cargarPeticiones(conexion,fichLog, fichErr)
    cargarDatosPrueba.cargarVacantes(conexion,fichLog, fichErr)


"""
Método principal de la aplicación
"""
def main():
    #recogemos el parámetro con el que se ha llamado al script
    #valores posibles: 0 :  No se conservan las tablas - 1 . se conservan con sus valores anteriores
    conservarTablas=int(sys.argv[1])
    if (conservarTablas!=0 and conservarTablas!=1):
        #la aplicación no debe iniciarse si se ha pasado un parámetro no válido
        print('\n\n'+"ERROR: Debe pasar como parámetro 1 para conservar las tablas anteriores, o 0 para volver a cargarlas" )
        return salidas['LLAMADA_KO']
    
    #en otro caso, ejecutamos el procedimiento de adjudicación
    tratarFicherosLog.escribirLogInicioEjecucion (fichLog, fichErr)
    #carga de las tablas con los datos de los ficheros, sólo si se ha pedido esta opción
    if (conservarTablas==0):
        cargarDatosInicio(conexion,fichLog, fichErr)

    #inicialización de variables para la primera iteración
    numIteraciones=0
    vacantesIniciales=vacantesLibres=contarVacantesLibres(conexion)
    vacantesAsignadas=0
    hayMejoras=True
    listaEspecialidades=leerListaEspecialidades(conexion)  

    while(vacantesLibres>0 and hayMejoras):
        numIteraciones+=1
        tratarFicherosLog.escribirInicioIteracion(fichLog,numIteraciones,vacantesLibres)

        #primero cambiamos la variable hayMejoras
        hayMejoras=False
        #procedimiento de recorrido por especialidades para adjudicar vacantes
        adjudicacionesIteracion, numMejoras= recorrerEspecialidades(conexion,fichLog,fichErr,listaEspecialidades)
        vacantesAsignadas+=(adjudicacionesIteracion-numMejoras)
        #hay que verificar si siguen quedando vacantes libres
        vacantesLibres=contarVacantesLibres(conexion)
        tratarFicherosLog.escribirFinIteracion(fichLog,numIteraciones,adjudicacionesIteracion, numMejoras,vacantesLibres)

        if numMejoras>0:
            hayMejoras=True  #lo que obliga a una repetición del bucle
    #fin del bucle while principal

    #escribir los ficheros de vacantes asignadas y vacantes desiertas
    generarResultadosCsv.escribirPuestosAsignados(conexion)
    generarResultadosCsv.escribirPuestosDesiertos(conexion)

    tratarFicherosLog.escribirLogFinEjecucion(fichLog, fichErr, numIteraciones,vacantesAsignadas, vacantesIniciales-vacantesAsignadas)
    
    #escribir los resultados en consola si no ha habido errores
    print('\n'+"*"*80)

    if (not huboErrores):
        print("\n\t\t *Vacantes iniciales :  {0:d}".format(vacantesIniciales))
        print("\n\t\t *Vacantes adjudicadas :  {0:d}".format(vacantesAsignadas))
        print("\n\t\t *Número de iteraciones :  {0:d}".format(numIteraciones))
    else:
        print("\nNo se han adjudicado vacantes por haberse producido errores de ejecución.")
    
    tecla=input("\n\t\t * Pulse cualquier tecla para finalizar ___")
    print("***Finalización del programa. Compruebe los ficheros de salida y de errores***")

    #retorno del programa
    return salidas['KO'] if huboErrores else salidas['OK']
#fin del método main
    


    
if __name__=="__main__":
    resultado=main()
    #creamos el registro de ejecución en base de datos

    insertarEjecucion(conexion, resultado)

    #cerramos la conexión y el fichero de log y de errores
    fichLog.close()
    fichErr.close()
    desconectar(conexion)
    sys.exit(resultado)
#fin de la función









#


      
