from odoo import fields, models


class Propiedad(models.Model):
    _name = 'equipo.prestamos.propiedad'
    _description = 'Propiedades inmobiliarias'
    _order = 'name asc'

    name = fields.Char(
        string='Nombre',
        required=True,
    )
    codigo = fields.Char(
        string='Código de propiedad',
    )
    categoria = fields.Selection(
        [
            ('edificio', 'Edificio'),
            ('casa', 'Casa'),
            ('departamento', 'Departamento'),
            ('terreno', 'Terreno'),
            ('local', 'Local comercial'),
            ('otro', 'Otro'),
        ],
        string='Categoría',
        required=True,
    )
    estado = fields.Selection(
        [
            ('disponible', 'Disponible'),
            ('arrendado', 'Arrendado'),
            ('mantenimiento', 'En mantenimiento'),
        ],
        string='Estado',
        default='disponible',
        required=True,
    )

    direccion = fields.Char(string='Dirección')
    superficie = fields.Float(string='Superficie (m²)')
    precio_alquiler = fields.Float(string='Precio de alquiler')
    numero_habitaciones = fields.Integer(string='Habitaciones')
    numero_banos = fields.Integer(string='Baños')

    caracteristica_ids = fields.Many2many(
        comodel_name='equipo.prestamos.caracteristica',
        relation='equipo_prestamos_propiedad_caracteristica_rel',
        column1='propiedad_id',
        column2='caracteristica_id',
        string='Características',
    )

    contrato_ids = fields.One2many(
        comodel_name='equipo.prestamos.contrato',
        inverse_name='propiedad_id',
        string='Historial de contratos',
    )