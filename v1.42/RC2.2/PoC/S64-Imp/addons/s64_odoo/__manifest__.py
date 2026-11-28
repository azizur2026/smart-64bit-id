{
    'name': 'SMART 64Bit ID Integration',
    'version': '19.0.1.1.0',
    'summary': 'SMART 64Bit ID integration proof of concept',
    'description': """
SMART 64Bit ID (S64) integration for Odoo 19.
Proof of concept for person identity allocation, validation, persistence,
and retrieval through the shared S64 Controller.
""",
    'category': 'Technical',
    'author': 'SAMARA',
    'license': 'LGPL-3',
    'depends': ['base'],
    'data': ['views/s64_partner_views.xml'],
    'installable': True,
    'application': False,
}
