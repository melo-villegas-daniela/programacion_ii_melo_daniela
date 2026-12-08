from odoo import fields, models


class Contrato(models.Model):
    _name = 'equipo.prestamos.contrato'
    _description = 'Contrato de arrendamiento'
    _order = 'fecha_inicio desc, id desc'

    propiedad_id = fields.Many2one(
        comodel_name='equipo.prestamos.propiedad',
        string='Propiedad',
        required=True,
        ondelete='restrict',
        index=True,
    )

    arrendatario_id = fields.Many2one(
        comodel_name='res.partner',
        string='Arrendatario',
        required=True,
        ondelete='restrict',
        index=True,
    )

    fecha_inicio = fields.Date(
        string='Fecha de inicio',
        required=True,
        default=fields.Date.context_today,
    )

    fecha_fin = fields.Date(
        string='Fecha de finalización',
    )

    precio_mensual = fields.Float(
        string='Precio mensual',
        required=True,
    )

    estado = fields.Selection(
        [
            ('activo', 'Activo'),
            ('finalizado', 'Finalizado'),
            ('cancelado', 'Cancelado'),
        ],
        string='Estado',
        default='activo',
        required=True,
    )

    observaciones = fields.Text(
        string='Observaciones',
    )