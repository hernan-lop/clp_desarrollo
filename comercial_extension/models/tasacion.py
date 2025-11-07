from odoo import fields, models


class Tasacion(models.AbstractModel):
    _name = 'tasacion'


    name = fields.Char(string='Nombre')
    date = fields.Date(string='Fecha')
    partner_id = fields.Many2one('res.partner', string='Partido')


class TasacionVehiculo(models.Model):
    _name = 'tasacion.vehiculo'
    _inherit = 'tasacion'

    km = fields.Float(string='KM')
    model = fields.Char(string='Modelo')


class TasacionInmueble(models.Model):
    _name = 'tasacion.inmueble'
    _inherit = 'tasacion'

    mts2 = fields.Float(string='MTS2')
    fecha_construccion = fields.Date(string='Fecha Construccion')


class TasacionWizard(models.TransientModel):
    _name = 'tasacion.wizard'
    _inherit = 'tasacion'



