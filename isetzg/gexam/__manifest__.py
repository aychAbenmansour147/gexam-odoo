# -*- coding: utf-8 -*-
{
    'name': "gexam",

    'summary': "Module gexam pour ISETZG",

    'description': """
     Module pour la création et la gestion des examens pour ISETZG
    """,

    'author': "AHMED Kamel",
    'website': "https://www.kamel.ahmed@zaghouan.r-iset.tn",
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
        # 'security/ir.model.access.csv',
        'views/views_departement.xml',
        'views/views_specialite.xml',
        'views/views_groupe.xml',
        'views/views_student.xml',
        'views/views_grade.xml',
        'views/views_enseignant.xml',
        'views/views_matiere.xml',
        'views/views_salle.xml',
        'views/views_seance.xml',
        'views/groupe_exam.xml',
        'views/calendrier_salle.xml',
        'views/responsable_pedagogique.xml',

         'views/suivi_etu.xml',
        'views/calendrier_surv.xml',
        'report/calendrier_sp.xml',
        'report/calendrier_salle.xml',
        'report/suivi_etu.xml',
        'report/calendrier_surv.xml',
        'security/gexam_security.xml',
        'security/ir.model.access.csv',

    ],
    # only loaded in demonstration mode
    'demo': [
        'demo/demo.xml',
    ],

}

