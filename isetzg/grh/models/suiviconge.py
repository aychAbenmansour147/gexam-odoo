# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import timedelta     # importer la bibliothèque datetime
from datetime import datetime
from odoo import http          # pour utiliser le model rapport ** imprimer **
from odoo.http import request  # pour utiliser le model rapport ** imprimer **



class GrhSuiviConge(models.Model):
    _name = 'grh.suiviconge'

    cause = fields.Text(string='Cause')
    remarque = fields.Selection([
                                   ('ok', 'Avec approbation'),
                                   ('non', 'Reffusée'),
                                   ('pas', 'Pas encore')], default='pas')

    compensateur = fields.Many2one(comodel_name='grh.agent')
    dated = fields.Date('Date début', date_format='%d/%m/%y', required=True)
    periode = fields.Float('Duré', required=True, default='0.0')
    datef = fields.Date(compute='_compute_datef', string='Date Fin', date_format='%d/%m/%y')
    year_university = fields.Char(string="Année", default=lambda self: str(datetime.now().year))

    agent_id = fields.Many2one(comodel_name='grh.agent')
    conge_id = fields.Many2one(comodel_name='grh.conge')

    ################    fonction pour calculer la Somme des periodes congés    #################

    @property
    def duree(self):
        return (self.datef - self.dated).days

##################    fonction pour calculer date de début plus periode     ################

    @api.depends('dated', 'periode')
    def _compute_datef(self):
        for record in self:
            if record.dated and record.periode:
                new_date = record.dated + timedelta(days=record.periode)
                record.datef = new_date
            else:
                record.datef = False

############################################################################################

    agent_id = fields.Many2one(comodel_name='grh.agent')

    conge_id = fields.Many2one(comodel_name='grh.conge')

####################### pour utiliser le model rapport **IMPRIMER**  ##############################

    @http.route('/grh.suiviconge/imprimer_rapport', type='http', auth='user', methods=['GET'])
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
