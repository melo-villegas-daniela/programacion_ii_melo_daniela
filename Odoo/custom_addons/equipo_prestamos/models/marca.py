
from odoo import fields, models


class EquipoMarca(models.Model):
    _name = 'equipo.marca'
    _description = 'Marca del equipo'

    name = fields.Char(string='Nombre', required=True)
    codigo = fields.Char(string='Código de marca')
    descripcion = fields.Char(string='Descripción')