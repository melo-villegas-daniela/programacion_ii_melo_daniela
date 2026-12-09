#Instancias de modelo+

Etiqueta=env['equipo.prestamos.etiqueta']

#Recuperar datos de la base de datos
etiquetas=Etiqueta.search([])

#imprimir ids
etiquetas.ids

#Ver lista de un campo especifico
etiquetas.mapped('name')

#Tamaño de un arreglo
len(etiquetas)

#Filtrar datos de la base de datos
equipos.filtered(lambda e: e.estado == 'disponible')

#ordenar datos de la base de datos
equipos.sorted('name', reverse=True)
equipos.sorted(key=lambda e:(e.categoria, e.name))

#limpiar lo que se trabajo
env.cr.rollback()

#Borrar cache
env.invalidate_all() #luego volver a montar los modelos y consultar en base de datos

#Recorrer un redordset
for equipo in equipos:
...     print("Nombre del equipo: "+equipo.name)
...     if(equipo.marca_id):
...             print("marca: "+equipo.marca_id.name)

for prestamo in env['equipo.prestamos.prestamo'].browse(self.ids):
    print('prestamo equipo' + prestamo.equipo_id.name)

#Nombre de usuario
env.user.name

#Teoria de conjuntos
a = Equipo.browse([1,2,3])
>>> a|b #union
>>> a&b # interseccion
>>> a-b #diferencia

#Consulta de grupos de usuarios
env.ref('base.group_user')

#contexto
env.context

#sudo privilegios elevados
env['equipo.prestamos.prestamo'].sudo().search_count([])

#consultas
Equipo.search([('estado','=','disponible')]) 
Equipo.search([('estado','=','disponible'),('name', '=','nueva laptop')])
Equipo.search([], order='name desc', limit=4, offset=2)

>>> equipos=Equipo.search([], order='name desc', limit=4, offset=0)
>>> equipos.mapped('name')
['Silla Ejecutiva', 'NUEVA LAPTOP', 'MONITOR 24', 'MONITOR']
>>> for equipo in equipos:
...     print(" Equipo nombre", equipo.name)
...     print("Equipo codigo", equipo.codigo)
... 
	Equipo nombre Silla Ejecutiva
Equipo codigo Sill4
	Equipo nombre NUEVA LAPTOP
Equipo codigo abcd
	Equipo nombre MONITOR 24
Equipo codigo MON24
	Equipo nombre MONITOR
Equipo codigo MON1T0

>>> for equipo in Equipo.search([], order='name desc', limit=4, offset=0):
...     print("nombre equipo :", equipo.name) 
... 
nombre equipo : Silla Ejecutiva
nombre equipo : NUEVA LAPTOP
nombre equipo : MONITOR 24
nombre equipo : MONITOR

contar_equipos = Equipo.search_count([])
print("cantidad equipos", contar_equipos)

 Equipo.search_count([('estado','=','mantenimiento')]) 
 print ("cantidad de equipos mantenimiento:", cantidad_equipos_mantenimiento)

#Dominios de rango
Equipo.search([('estado','!=','disponible')])
Equipo.search([('estado','=','disponible')])
Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])])

>>> Equipo.search([('estado', 'in', ['disponible', 'mantenimiento'])]) 
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)
>>> equipos=Equipo.search_count([('estado', 'in', ['disponible', 'mantenimiento'])])
>>> equipos
7
>>> equipos=Equipo.search_count([('name', 'like', 'MONI')])
>>> equipos
2
>>> equipos=Equipo.search_count([('name', 'ilike', 'moni')])
>>> equipos
2
>>> equipos=Equipo.search_count([('name', 'not like', 'MONI')])
>>> equipos
5
>>> equipos=Equipo.search_count([('name', 'not ilike', 'moni')])
>>> equipos
5

equipos=Equipo.search_count([('id', '>', 3)])
equipos=Equipo.search_count([('id', '>=', 3)])
equipos=Equipo.search_count([('id', '<', 3)])
equipos=Equipo.search_count([('id', '<=', 3)])
equipos=Equipo.search_count(['|',('id', '<', 3)])

Equipo.search(['|',('estado', '=', 'disponible'),('categoria', '=', 'proyector')])
Equipo.search(['|',('estado', '=', 'disponible'),('categoria', '=', 'proyector')])
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)
>>> equipos=Equipo.search(['|',('estado', '=', 'disponible'),('categoria', '=', 'proyector')])
>>> equipos
equipo.prestamos.equipo(1, 2, 3, 4, 5, 6, 7)

equipos=Equipo.search([('estado', '=', 'disponible'),'|',('estado', '=','disponible'),('categoria', '=', 'proyector')])


def dominio_equipos(categoria=None, solo_disponibles=False):
	    filtro = []
        if categoria:
            filtro.append(('categoria', '=', categoria))
	    if solo_disponibles:
            filtro.append(('estado', '=', 'disponible'))
	    return env['equipo.prestamos.equipo'].search(filtro)



