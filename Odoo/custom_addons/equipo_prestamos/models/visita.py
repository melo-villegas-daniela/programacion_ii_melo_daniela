from odoo import fields, models

class Visita(models.Model):
    _name = 'equipo.prestamos.visita'
    _description = 'Visita a un inmueble'

    inmueble_id = fields.Many2one(
        comodel_name='equipo.prestamos.inmueble',
        string='Inmueble',
        required=True,
        ondelete='cascade',
        index=True)
    nombre_visitante = fields.Char(string='Visitante', required=True)
    telefono = fields.Char(string='Teléfono')
    fecha = fields.Date(string='Fecha', default=fields.Date.context_today)
    valoracion = fields.Float(string='Valoración (1-10)', default=5.0)
    observaciones = fields.Text(string='Observaciones')   