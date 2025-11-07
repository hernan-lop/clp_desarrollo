{
    'name': 'Comercial Extension',
    'version': '20251024.1',
    'category': 'Sales/Sales',

    'summary': 'Modulo para extender el modulo de ventas',
    'description': """Modulo para extender el modulo de ventas""",

    'depends': ['comercial'],

    'data': [
        # security
        'security/ir.model.access.csv',

        # data
        'data/data.xml',

        # views
        'views/titulacion.xml',

        # wizard
        'wizards/sale_order_wizard_comercial.xml',

        # reports
        'reports/report_titulacion.xml',
    ],
}
