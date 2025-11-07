from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    observaciones = fields.Char(string='Observaciones')