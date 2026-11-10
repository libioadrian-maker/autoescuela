{
    'name': 'Autoescuela',
    'version': '1.0',
    'category': 'Services',
    'summary': 'Gestión de autoescuelas, profesores, alumnos y exámenes',
    'depends': ['base'],
    'data': [
        'security/ir.model.access.csv',
        'data/autoescuela_sequence.xml',
        'views/autoescuela_menus.xml',
    ],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
