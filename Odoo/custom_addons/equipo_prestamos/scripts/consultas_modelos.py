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

#Relaciones conjuntos
a = Equipo.browse([1,2,3])
>>> b = Equipo.browse([2,3,4])
>>> a|b
equipo.prestamos.equipo(1, 2, 3, 4)
>>> a&b
equipo.prestamos.equipo(2, 3)
>>> a-b
equipo.prestamos.equipo(1,)
