
from odoo import fields, models


class Propiedad(models.Model):
    _name = 'equipo.prestamos.propiedad'
    _description = 'Propiedades disponibles'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de propiedad')
    categoria = fields.Selection([
        ('edificio', 'Edificio'),
        ('casa', 'Casa'),
        ('departamento', 'Departamento'),
        ('otro', 'Otro'),
    ], string='Categoría')
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('arrendado', 'Arrendado'),
        ('mantenimiento', 'En mantenimiento'),
    ], string='Estado', default='disponible')