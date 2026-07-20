# -*- coding: utf-8 -*-
from constantes import constantes
from datetime import datetime
import accesoDatos
import tratarCsv



def escribirPuestosAsignados(conexion):
    puestosAdjudicados=accesoDatos.consultarPuestosAdjudicados(conexion)
    if puestosAdjudicados is not None:
        cabecera=['Código','Especialidad','Código','Centro','Documento','Adjudicatario', 'Orden Lista','Preferencia']
        tratarCsv.escribirEnCsv(constantes['ruta_resultados']+'/'+constantes['fic_asignadas'],
                                cabecera,puestosAdjudicados)
    #en caso contrario, no escribimos nada
    else:
        pass

#fin del método

def escribirPuestosDesiertos(conexion):
    puestosDesiertos=accesoDatos.consultarPuestosDesiertos(conexion)
    if puestosDesiertos is not None:
        cabecera=['Código','Especialidad','Código','Centro']
        tratarCsv.escribirEnCsv(constantes['ruta_resultados']+'/'+constantes['fic_desiertas'],
                                cabecera,puestosDesiertos)
    #en caso contrario, no escribimos nada
    else:
        pass
#fin del método