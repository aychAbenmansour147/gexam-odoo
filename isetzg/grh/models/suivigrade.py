# -*- coding: utf-8 -*-

from odoo import models, fields, api
import logging
from odoo import http          # pour utiliser le model rapport ** imprimer **
from odoo.http import request  # pour utiliser le model rapport ** imprimer **

_logger = logging.getLogger(__name__)



class GrhSuiviGrade(models.Model):
    _name = 'grh.suivigrade'

    Datepassage = fields.Date(string='Date', required=False)
    Remarque = fields.Text('Remarque')
    agent_id = fields.Many2one(comodel_name='grh.agent')
    grade_id = fields.Many2one(comodel_name='grh.grade')

    name = fields.Char(string='Description', compute='_compute_name', store=True)
###################### Foction pour selectionner la dernière grade ##################################

    @api.depends('Datepassage', 'grade_id')
    def _compute_name(self):
        for record in self:
            date = record.Datepassage.strftime('%d/%m/%Y') if record.Datepassage else 'Pas de date'
            grade = record.grade_id.name if record.grade_id else 'Pas de grade'
            record.name = f"{grade} ( passé le {date} )"

####################### pour utiliser le model rapport **IMPRIMER**  ##############################

    @http.route('/grh.suivigrade/imprimer_rapport', type='http', auth='user', methods=['GET'])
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
