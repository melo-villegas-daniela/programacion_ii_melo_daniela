from odoo import fields, models


class Caracteristica(models.Model):
    _name = 'equipo.prestamos.caracteristica'
    _description = 'Características de propiedades'

    name = fields.Char(
        string='Nombre',
        required=True,
    )
    codigo = fields.Char(
        string='Código de característica',
    )
    descripcion = fields.Text(
        string='Descripción',
    )

    propiedad_ids = fields.Many2many(
        comodel_name='equipo.prestamos.propiedad',
        relation='equipo_prestamos_propiedad_caracteristica_rel',
        column1='caracteristica_id',
        column2='propiedad_id',
        string='Propiedades',
    )