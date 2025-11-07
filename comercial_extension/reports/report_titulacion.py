from odoo import fields, models, api


class ReporteTitulacion(models.AbstractModel):
    _name = 'report.comercial_extension.reporte_titulacion'
    _description = 'Muestra un reporte titulacion'

    @api.model
    def _get_report_values(self, docids, data=None):
        titulacion_ids = self.env['titulacion'].browse(docids)
        return {'docs': titulacion_ids}