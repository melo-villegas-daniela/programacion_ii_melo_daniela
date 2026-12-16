from odoo import fields, models

class Inmueble(models.Model):
    _name = 'equipo.prestamos.inmueble'
    _description = 'Inmueble disponible para venta o alquiler'

    name = fields.Char(string='Nombre', required=True)
    direccion = fields.Char(string='Dirección', required=True)
    tipo = fields.Selection([
        ('apartamento', 'Apartamento'),
        ('casa', 'Casa'),
        ('local', 'Local comercial'),
        ('oficina', 'Oficina'),
        ('terreno', 'Terreno'),
    ], string='Tipo', required=True)
    estado = fields.Selection([
        ('disponible', 'Disponible'),
        ('reservado', 'Reservado'),
        ('vendido', 'Vendido'),
        ('alquilado', 'Alquilado'),
    ], string='Estado', default='disponible')
    precio = fields.Float(string='Precio ($)', required=True)
    area = fields.Float(string='Área (m²)')
    habitaciones = fields.Integer(string='Habitaciones')
    banos = fields.Integer(string='Baños')

    visita_ids = fields.One2many(
        comodel_name='equipo.prestamos.visita',
        inverse_name='inmueble_id',
        string='Historial de visitas')   