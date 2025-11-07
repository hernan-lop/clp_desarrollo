# Part of Odoo. See LICENSE file for full copyright and licensing details.
{
    'name': 'Comercial',
    'version': '20251017.1',
    'category': 'Sales/Sales',

    'summary': 'Modulo para extender el modulo de ventas',
    'description': """Modulo para extender el modulo de ventas""",

    'depends': ['sale'],

    'data': [
        # Security
        'security/ir.model.access.csv',

        # Views
        'views/titulacion.xml',

    ],
}
