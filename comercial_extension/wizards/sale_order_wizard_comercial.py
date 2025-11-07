from  odoo import fields, models

SALE_ORDER_STATE = [
    ('draft', "Quotation"),
    ('sent', "Quotation Sent"),
    ('sale', "Sales Order"),
    ('cancel', "Cancelled"),
]

class SaleOrderWizardComercial(models.TransientModel):
    _name = 'sale.order.wizard.comercial'

    state = fields.Selection(selection=SALE_ORDER_STATE, default='draft')
    titulacion_id = fields.Many2one(comodel_name='titulacion')


    def button_action_confirm(self):
        records = self.env['sale.order'].search([('state', '=', self.state)])
        self.titulacion_id.sale_order_many_ids = records

