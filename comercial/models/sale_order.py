from odoo import models, fields, api

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    titulacion_id = fields.Many2one(string='Titulo', comodel_name='titulacion')