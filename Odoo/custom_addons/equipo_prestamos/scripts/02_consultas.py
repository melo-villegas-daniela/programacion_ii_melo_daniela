# 02_consultas.py – 20 actividades con el ORM de Odoo (Shell)

Inmueble = env['equipo.prestamos.inmueble']
Visita = env['equipo.prestamos.visita']

# Actividad 1: crear 5 registros en el primer modelo con create() 
inmuebles = Inmueble.create([
    {'name': 'Casa Av. Simón Bolívar', 'direccion': 'Av. Simón Bolívar 850', 'tipo': 'casa',        'precio': 250000, 'area': 160, 'habitaciones': 3, 'banos': 2},
    {'name': 'Apto. Cl. 45',           'direccion': 'Cl. 45 #20-15',        'tipo': 'apartamento', 'precio': 135000, 'area': 65,  'habitaciones': 2, 'banos': 1},
    {'name': 'Oficina Cra. 9',         'direccion': 'Cra. 9 #12-30',        'tipo': 'oficina',     'precio': 80000,  'area': 90,  'habitaciones': 0, 'banos': 1},
    {'name': 'Local Cl. 10',           'direccion': 'Cl. 10 #5-22',         'tipo': 'local',       'precio': 110000, 'area': 85},
    {'name': 'Terreno Av. del Río',    'direccion': 'Av. del Río Km 3',     'tipo': 'terreno',     'precio': 200000, 'area': 500},
])

# Actividad 2: crear 5+ registros en el segundo modelo con la relacion
visitas = Visita.create([
    {'inmueble_id': inmuebles[0].id, 'nombre_visitante': 'Carlos Méndez', 'fecha': '2025-03-01', 'valoracion': 7.5},
    {'inmueble_id': inmuebles[0].id, 'nombre_visitante': 'Laura Ortiz',   'fecha': '2025-03-03', 'valoracion': 8.0},
    {'inmueble_id': inmuebles[1].id, 'nombre_visitante': 'Ricardo Peña',  'fecha': '2025-03-05', 'valoracion': 6.0},
    {'inmueble_id': inmuebles[1].id, 'nombre_visitante': 'Elena Castro',  'fecha': '2025-03-07', 'valoracion': 9.0},
    {'inmueble_id': inmuebles[2].id, 'nombre_visitante': 'Marco Silva',   'fecha': '2025-03-10', 'valoracion': 5.5},
    {'inmueble_id': inmuebles[3].id, 'nombre_visitante': 'Nadia Rojas',   'fecha': '2025-03-12', 'valoracion': 7.0},
    {'inmueble_id': inmuebles[4].id, 'nombre_visitante': 'Iván Torres',   'fecha': '2025-03-14', 'valoracion': 8.5},
    {'inmueble_id': inmuebles[4].id, 'nombre_visitante': 'Paula Núñez',   'fecha': '2025-03-16', 'valoracion': 6.5},
])

# Actividad 3: consultar todos los inmuebles con search() 
todos = Inmueble.search([])
print(todos)

# Actividad 4: consultar un registro especifico con browse() 
registro = Inmueble.browse(inmuebles[0].id)
print(registro.display_name)

# Actividad 5: consultar con un dominio/condición mediante search()
caros = Inmueble.search([('precio', '>', 130000)])
print(caros)

# Actividad 6: modificar 2+ campos de un registro con write() 
inmuebles[0].write({'direccion': 'Av. Simón Bolívar 900', 'precio': 260000})
env.cr.commit()
print(Inmueble.browse(inmuebles[0].id).direccion, Inmueble.browse(inmuebles[0].id).precio)

# Actividad 7: modificar varios registros que cumplan una condición 
Inmueble.search([('tipo', '=', 'apartamento')]).write({'estado': 'reservado'})
env.cr.commit()
print(Inmueble.search([('tipo', '=', 'apartamento')]).mapped('estado'))

# Actividad 8: eliminar un registro con unlink() (demostrando que existe)
v_eliminar = Visita.browse(visitas[0].id)
print(v_eliminar.exists())
v_eliminar.unlink()
env.cr.commit()

# Actividad 9: visitas que pertenecen a un inmueble específico 
visitas_inmueble = Visita.search([('inmueble_id', '=', inmuebles[0].id)])
print(visitas_inmueble)

#  Actividad 10: acceder desde el inmueble a sus visitas (One2many) 
inmueble_0 = Inmueble.browse(inmuebles[0].id)
print(inmueble_0.visita_ids)

#  Actividad 11: condiciones combinadas con operadores lógicos (&, |, !) 
combo = Visita.search(['&', '|', ('valoracion', '>=', 8.0), ('valoracion', '<', 6.0), ('inmueble_id', 'in', [inmuebles[0].id, inmuebles[1].id])])
print(combo)

#  Actividad 12: ordenar con order y limitar con limit 
top3 = Visita.search([], order='valoracion desc', limit=3)
print(top3)

#  Actividad 13: paginación con limit y offset 
pagina = Visita.search([], order='valoracion asc', limit=3, offset=3)
print(pagina)

#  Actividad 14: consultar usando campos relacionados (datos de la relación) 
for v in Visita.search([]):
    print(v.nombre_visitante, '->', v.inmueble_id.name, v.inmueble_id.precio)

#  Actividad 15: conteo de registros con search_count() 
total = Visita.search_count([])
altas = Visita.search_count([('valoracion', '>=', 8.0)])
print(total)
print(altas)

#  Actividad 16: agrupar por inmueble con _read_group() e id:count 
grupos = Visita._read_group([], groupby=['inmueble_id'], aggregates=['id:count'])
for i, c in grupos:
    print(i.name, c)

#  Actividad 17: sumatoria de un campo numérico (sum) 
suma = Visita._read_group([], aggregates=['valoracion:sum'])[0][0]
print(suma)

#  Actividad 18: promedio de un campo numérico (avg) 
prom = Visita._read_group([], aggregates=['valoracion:avg'])[0][0]
print(prom)

#  Actividad 19: mínimo y máximo (min, max) 
minmax = Visita._read_group([], aggregates=['valoracion:min', 'valoracion:max'])[0]
print(minmax)

#  Actividad 20: combinación de 2 agregaciones + 1 agrupación 
resultado = Visita._read_group([], groupby=['inmueble_id'], aggregates=['valoracion:sum', 'valoracion:avg'])
for i, s, a in resultado:
    print(i.name, s, a)

 
