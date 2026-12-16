# -*- coding: utf-8 -*-
# Registros para la tabla inmueble
Inmueble = env['equipo.prestamos.inmueble']

INMUEBLES = [
    {'name': 'Apto. Av. Libertador', 'direccion': 'Av. Libertador 1200', 'tipo': 'apartamento', 'estado': 'disponible', 'precio': 150000, 'area': 75,  'habitaciones': 2, 'banos': 1},
    {'name': 'Casa Calle 5',         'direccion': 'Calle 5 #10-30',     'tipo': 'casa',        'estado': 'disponible', 'precio': 280000, 'area': 180, 'habitaciones': 4, 'banos': 3},
    {'name': 'Apto. Cra. 15',        'direccion': 'Cra. 15 #8-45',     'tipo': 'apartamento', 'estado': 'reservado',  'precio': 120000, 'area': 60,  'habitaciones': 1, 'banos': 1},
    {'name': 'Local Av. Caracas',    'direccion': 'Av. Caracas 450',   'tipo': 'local',       'estado': 'disponible', 'precio': 95000,  'area': 120},
    {'name': 'Casa Cl. 70',          'direccion': 'Cl. 70 #52-18',     'tipo': 'casa',        'estado': 'vendido',    'precio': 310000, 'area': 220, 'habitaciones': 5, 'banos': 4},
]

inmuebles = []  # ← lista para guardar los IDs
creados_i = 0

for inmueble in INMUEBLES:
    if Inmueble.search_count([('name', '=', inmueble['name'])]) > 0:
        print(f'{inmueble["name"]} ya existe, se omite')
        # Si ya existe, busca su ID para poder usarlo en las visitas
        existente = Inmueble.search([('name', '=', inmueble['name'])])
        inmuebles.append(existente.id)
        continue

    record = Inmueble.create(inmueble)
    inmuebles.append(record.id)
    creados_i += 1
    print(f'{inmueble["name"]} creado')

env.cr.commit()
total = Inmueble.search_count([])
print(f'\n{creados_i} inmuebles nuevos, total de inmuebles: {total}')


# Registros para la tabla visita
Visita = env['equipo.prestamos.visita']

VISITAS = [
    {'inmueble_id': inmuebles[0], 'nombre_visitante': 'Ana Torres',  'telefono': '310-111-1001', 'fecha': '2025-01-10', 'valoracion': 8.5, 'observaciones': 'Muy interesado'},
    {'inmueble_id': inmuebles[0], 'nombre_visitante': 'Luis Pérez',  'telefono': '310-111-1002', 'fecha': '2025-01-12', 'valoracion': 7.0},
    {'inmueble_id': inmuebles[1], 'nombre_visitante': 'Marta Gil',   'telefono': '311-222-2001', 'fecha': '2025-01-15', 'valoracion': 9.0, 'observaciones': 'Quiere comprar'},
    {'inmueble_id': inmuebles[1], 'nombre_visitante': 'Pedro López', 'telefono': '311-222-2002', 'fecha': '2025-01-18', 'valoracion': 6.5},
    {'inmueble_id': inmuebles[2], 'nombre_visitante': 'Sofía Ruiz',  'telefono': '312-333-3001', 'fecha': '2025-02-01', 'valoracion': 8.0},
    {'inmueble_id': inmuebles[3], 'nombre_visitante': 'Diego Mora',  'telefono': '312-333-3002', 'fecha': '2025-02-05', 'valoracion': 5.5},
    {'inmueble_id': inmuebles[4], 'nombre_visitante': 'Carla Vega',  'telefono': '313-444-4001', 'fecha': '2025-02-10', 'valoracion': 9.5, 'observaciones': 'Excelente propiedad'},
    {'inmueble_id': inmuebles[4], 'nombre_visitante': 'Jorge Díaz',  'telefono': '313-444-4002', 'fecha': '2025-02-12', 'valoracion': 7.5},
]

creados_v = 0

for visita in VISITAS:
    if Visita.search_count([('nombre_visitante', '=', visita['nombre_visitante'])]) > 0:
        print(f'{visita["nombre_visitante"]} ya existe, se omite')
        continue

    Visita.create(visita)
    creados_v += 1
    print(f'{visita["nombre_visitante"]} creado')

env.cr.commit()
total = Visita.search_count([])
print(f'\n{creados_v} visitas nuevas, total de visitas: {total}')   

#exec(open('/home/dany/Documents/programacion_ii_melo_daniela/Odoo/custom_addons/equipo_prestamos/scripts/01_datos_demo.py').read())
