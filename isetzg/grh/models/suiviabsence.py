# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import timedelta     # importer la bibliothèque datetime
from datetime import datetime
from odoo import http          # pour utiliser le model rapport ** imprimer **
from odoo.http import request  # pour utiliser le model rapport ** imprimer **



class GrhSuiviAbsence(models.Model):
    _name = 'grh.suiviabsence'

    cause = fields.Text(string='Cause')
    remarque = fields.Selection([
                                    ('oui', 'justifié'),
                                    ('non', 'Non justifié')], default='non')

    date= fields.Date('Date', required=True)
    year_university = fields.Char(string="Année", default=lambda self: str(datetime.now().year))

    agent_id = fields.Many2one(comodel_name='grh.agent')
    seance_id = fields.Many2one(comodel_name='grh.seance')
############  fonction pour choisir un champ jour qui correspond à la date choisie ##########
    day = fields.Char(string="Jour", compute='_compute_day')

    @api.depends('date')
    def _compute_day(self):
        for record in self:
            if record.date:
                date_str = fields.Date.to_string(record.date)
                record.day = datetime.strptime(date_str, '%Y-%m-%d').strftime('%A')
            else:
                record.day = False

####################### pour utiliser le model rapport **IMPRIMER**  ##############################

    @http.route('/grh.suiviabsence/imprimer_rapport', type='http', auth='user', methods=['GET'])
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

