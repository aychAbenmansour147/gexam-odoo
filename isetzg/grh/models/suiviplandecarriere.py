# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo import http          # pour utiliser le model rapport ** imprimer **
from odoo.http import request  # pour utiliser le model rapport ** imprimer **


class GrhSuiviPlanDeCarriere(models.Model):
    _name = 'grh.suiviplandecarriere'

    Dated = fields.Date(string='Date début', required=True)
    Datef = fields.Date(string='Date fin')


    agent_id = fields.Many2one(comodel_name='grh.agent')

    plancarriere_id = fields.Many2one(comodel_name='grh.plandecarriere')

####################### pour utiliser le model rapport **IMPRIMER**  ##############################

    @http.route('/grh.suiviplandecarriere/imprimer_rapport', type='http', auth='user', methods=['GET'])
    def imprimer_rapport(self, **kw):
        # Obtenir les données nécessaires pour le rapport
        # Par exemple, vous pouvez obtenir les données de la base de données ou des paramètres de requête

        # Générer le rapport
        # Exemple: Obtenir le rapport en utilisant le service 'ir.actions.report'
        report_service = request.env['ir.actions.report']
        report_name = 'nom_du_rapport'  # Remplacez 'nom_du_rapport' par le nom de votre rapport
        report = report_service._get_report_from_name(report_name)
        report_data = {}  # Données supplémentaires à passer au rapport, si nécessaire
        pdf, _ = report.render_qweb_pdf([], report_data)

        # Retourner le rapport PDF
        response = http.send_file(pdf, filename='rapport.pdf', as_attachment=True)
        return response

###################################################################################################
