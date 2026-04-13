# -*- coding: utf-8 -*-
{
    'name': "grh",

    'summary': "module rh isetzg",

    'description': """
     Module pour la gestion de rssource humaine pour ISETZG
    """,

    'author': "AHMED Kamel",
    'website': "https://www.isetzg.rnu.tn",
    'application': True,
    'installable': True,

    # Categories can be used to filter modules in modules listing
    # Check https://github.com/odoo/odoo/blob/15.0/odoo/addons/base/data/ir_module_category_data.xml
    # for the full list
    'category': 'Project Management',
    'version': '0.1',

    # any module necessary for this one to work correctly
    'depends': ['base'],

    # always loaded
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/grade_views.xml',
        'views/agent_views.xml',
        'views/suiviplandecarriere_views.xml',
        'views/conge_views.xml',
        'views/seance_views.xml',
        'views/plandecarriere_views.xml',
        'views/departement_views.xml',
        'views/suividepartement_views.xml',
        'views/suivigrade_views.xml',
        'views/suiviconge_views.xml',
        'views/suiviabsence_views.xml',
        'report/agent_report.xml',
        'report/suiviabsence_report.xml',
        'report/suiviconge_report.xml',
        'report/suivigrade_report.xml',
        'report/suividepartement_report.xml',
        'report/suiviplandecarriere_report.xml',
        'report/AttestationTravail_report.xml',
        ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],
}

