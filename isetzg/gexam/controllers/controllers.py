# -*- coding: utf-8 -*-
# from odoo import http


# class Gexam(http.Controller):
#     @http.route('/gexam/gexam', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/gexam/gexam/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('gexam.listing', {
#             'root': '/gexam/gexam',
#             'objects': http.request.env['gexam.gexam'].search([]),
#         })

#     @http.route('/gexam/gexam/objects/<model("gexam.gexam"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('gexam.object', {
#             'object': obj
#         })

from odoo import http
from odoo.http import request

from odoo import http
from odoo.http import request

class GexamController(http.Controller):
    @http.route('/mon_calendrier', auth='user', type='json')
    def get_student_exam_domain(self):
        user_id = request.env.user.id
        # Récupérer les groupes d'examen de l'étudiant
        groupes = request.env['gexam.groupe_exam'].search([('student_ids.user_id', '=', user_id)])
        groupes_ids = groupes.ids
        return {
            'domain': [('user_id', '=', user_id), ('groupe_exam', 'in', groupes_ids)]
        }
