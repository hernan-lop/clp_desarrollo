from odoo import models, fields, api, exceptions


class Titulacion(models.Model):
    _name = 'titulacion'
    _description = 'Modelo para titulacion'

    _sql_constraints = [
        ('name_uniq', 'unique (name)',
            'Mensaje que muestra en la advertencia')
    ]

    name = fields.Char(string='Nombre', required=True)
    description = fields.Char(string='Descripcion', required=True)
    nombre_cliente = fields.Char(string='Cliente', required=True)
    nombre_escribana = fields.Char(string='Escribana', required=True)
    fecha = fields.Datetime(string='Fecha', required=True)

    # Pruebas de campos relacionnales
    sale_order_id = fields.Many2one(string='Presupuesto de venta', comodel_name='sale.order')
    sale_order_ids = fields.One2many(string='Presupuestos de ventas', comodel_name='sale.order', inverse_name='titulacion_id')
    sale_order_many_ids = fields.Many2many(string='Presupuestos de ventas', comodel_name='sale.order')

    # prueba de campos computados
    fecha_expiration = fields.Date(string='Fecha Expiración')
    days_left = fields.Integer(string='Dias Faltantes', compute='_compute_days_left')

    state = fields.Selection(
        string='Estado',
        selection=[('confirm', 'Confirmado'), ('draft', 'Borrador')],
        default='draft')


    def action_button_confirm(self):
        self.state = 'confirm'

    @api.depends('fecha_expiration')
    def _compute_days_left(self):
        for this in self:
            days_left = False

            if this.fecha_expiration:
                days_left = (this.fecha_expiration - fields.Date.today()).days

            this.days_left = days_left

    @api.onchange('name')
    def _onchange_name(self):
        for this in self:
            # this.description = this.description + ' ' + this.name
            this.description = f'{this.description} {this.name}'


    @api.constrains('fecha_expiration')
    def _constrains_fecha_expiration(self):
        for this in self:
            if this.fecha_expiration <= fields.Date.today():
                raise exceptions.ValidationError('La fecha debe ser siempre mayor a hoy.')










