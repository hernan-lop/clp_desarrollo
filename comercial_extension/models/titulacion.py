from odoo import api, fields, models, exceptions


class Titulacion(models.Model):
    _inherit = 'titulacion'

    costo = fields.Monetary(string='Costo', required=True)
    currency_id = fields.Many2one(string='Moneda', comodel_name='res.currency', default=lambda self: self.env.user.company_id.currency_id.id)

    def action_button_confirm(self):
        res = super(Titulacion, self).action_button_confirm()  # llama al padre

        for this in self:
            if this.costo <= 0:
                raise exceptions.ValidationError('El valor del costo debe ser mayor a 0')
            if not this.sale_order_id:
                raise exceptions.ValidationError('El presupuesto de venta debe tener un valor definido')

        return res

    def action_call_wizard(self):
        self.ensure_one()
        return {
            'name': "Wizard para filtar presupuestos",
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order.wizard.comercial',
            'view_mode': 'form',
            'target': 'new',
            'context': {'default_titulacion_id': self.id},
        }