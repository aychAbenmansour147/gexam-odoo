# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo import http          # pour utiliser le model rapport ** imprimer **
from odoo.http import request  # pour utiliser le model rapport ** imprimer **
from odoo.exceptions import ValidationError

class GrhAgent(models.Model):
    _name = 'grh.agent'
    _description = 'Task'

    matricule = fields.Char('Matricule *', required=True, widget='Char-right', size=10)
    ncin = fields.Char('N°CIN *', unique=True, required=True, size=8)
    name = fields.Char(string='Nom et Prénom *', required=True, widget='Char-right')
    date_cin = fields.Date('Date_CIN')
    lieu_cin = fields.Char('Lieu_CIN')
    sexe = fields.Selection([('male', 'Male'), ('femelle', 'Femelle')])
    date_naissance = fields.Date('D_naissance', date_format='%d/%m/%y')
    l_naissance = fields.Char('L Naissance')
    nationalite = fields.Selection([('tunisien', 'Tunisien(ne)'),
                                    ('autre', 'Autre')],
                                      default='tunisien')
    codeniveauetude = fields.Char('Niveau d Etude')
    codesociete = fields.Char('Code Sociétée')
    statut = fields.Char('Statut administratif')
    specialite = fields.Char('Spécialité')
    grade = fields.Char('Grade')
    postactuel = fields.Char('Poste Actuelle')
    start_date = fields.Date('Date recrutement')
    type_recrutement = fields.Char('type_recrutement')
    cadre_contrat = fields.Char('Cadre de contrat')
    date_inscrit = fields.Date('Date Inscription')
    address = fields.Text('Address')
    codepostale = fields.Char('Code Postale')
    email = fields.Char('email')
    phone1 = fields.Char('phone1')
    phone2 = fields.Char('phone2')
    agent_img = fields.Image(string="Image")

    ################################################################################################

    suiviplancarriere_id = fields.One2many(comodel_name='grh.suiviplandecarriere', inverse_name='agent_id', readonly=True)

    suividepartement_id = fields.One2many(comodel_name='grh.suividepartement', inverse_name='agent_id', readonly=True)

    suiviconge_id = fields.One2many(comodel_name='grh.suiviconge', inverse_name='agent_id', readonly=True)

    suivigrade_id = fields.One2many(comodel_name='grh.suivigrade', inverse_name='agent_id', readonly=True)

    suiviabsence_id = fields.One2many(comodel_name='grh.suiviabsence', inverse_name='agent_id', readonly=True)


    ########### fonction  Pour éviter la répétition du matricule ###########

    _sql_constraints = [
        ('unique_matricule', 'UNIQUE(matricule)', 'Le matricule doit être unique.'),
     ]

    @api.constrains('matricule')
    def _check_unique_matricule(self):
        for record in self:
            if self.search_count([('matricule', '=', record.name)]) > 1:
                raise ValidationError("Le matricule doit être unique.")

    ###########   création d'une' fonctions pour calculer le total des absences   ##############

    total_absences = fields.Float(string="Total des Absences", compute='_compute_total_absences')

    @api.depends('suiviabsence_id')
    def _compute_total_absences(self):
        for agent in self:
            agent.total_absences = len(agent.suiviabsence_id) * 1.5

    ###########   création d'une' fonctions pour faire le calcule des nombre de demande congés   #####

    num_conge = fields.Integer(string='Total Congés', compute='comp_conge')

    def comp_conge(self):
        self.num_conge = len(self.suiviconge_id)

    ##############   création d'une' fonctions pour selectionner le dèrnier grade   #####################

    last_grade_id = fields.Many2one('grh.suivigrade', string='Dernière grade', compute='_compute_last_grade')

    @api.depends('suivigrade_id')
    def _compute_last_grade(self):
        for agent in self:
            if agent.suivigrade_id:
                # Trier les enregistrements de 'suivigrade_id' par le champ 'Datepassage' dans l'ordre décroissant
                last_grade_record = agent.suivigrade_id.sorted(key=lambda r: r.Datepassage, reverse=True)
                # Prendre le premier enregistrement de la liste triée
                agent.last_grade_id = last_grade_record[0] if last_grade_record else False
            else:
                agent.last_grade_id = False

    ##############   création d'une' fonctions pour selectionner le solde congéede de la dèrnière grade   ############

    last_grade_congee = fields.Float(string='Congée dernier grade', compute='_compute_last_grade_congee', store=True)

    @api.depends('last_grade_id')
    def _compute_last_grade_congee(self):
        for agent in self:
            if agent.last_grade_id and agent.last_grade_id.grade_id:
                agent.last_grade_congee = agent.last_grade_id.grade_id.congee
            else:
                agent.last_grade_congee = 0.0

    ################ fonction pour importer la Somme des periodes congés   ###########################

    total_conges = fields.Float(string="Total congés", compute='_compute_total_conges')

    @api.depends('suiviconge_id')
    def _compute_total_conges(self):
        for agent in self:
            total_conges = sum(suiviconge.duree for suiviconge in agent.suiviconge_id)
            agent.total_conges = total_conges

    ################ fonction pour calculer le rest des periodes congés   ###########################

    reste_conges = fields.Float(string='Reste Congés', compute='_compute_reste_conges', store=True)

    @api.depends('total_conges', 'last_grade_congee')
    def _compute_reste_conges(self):
        for agent in self:
            agent.reste_conges = agent.last_grade_congee - agent.total_conges

    #################### pour utiliser le model rapport **IMPRIMER**  ##############################

    @http.route('/grh.agent/imprimer_rapport', type='http', auth='user', methods=['GET'])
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
