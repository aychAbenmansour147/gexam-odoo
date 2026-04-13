from odoo import models, fields, api
from odoo.exceptions import ValidationError

class CalendrierSalle(models.Model):
    _name = 'gexam.calendrier_salle'
    _description = 'Calendrier des examens'



    code=fields.Char(string='code')
    name=fields.Char(string='name')

    annee_universitaire = fields.Char(string="Année Universitaire", required=True, default="2025/2026")

    semestre = fields.Selection([
        ('SU1', 'SU1'),
        ('SU2', 'SU2')
    ], string='Semestre', required=True, default='SU1')

    session = fields.Selection([
        ('DC1', 'DC1'),
        ('DS1', 'DS1'),
        ('DC2', 'DC2'),
        ('DS2', 'DS2'),
        ('DC3', 'DC3')
    ], string='Session', required=True, default='DC1')

    ###jour = fields.Selection([
       ### ('Lundi', 'Lundi'),
        ###('Mardi', 'Mardi'),
        ###('Mercredi', 'Mercredi'),
       ### ('Jeudi', 'Jeudi'),
       ### ('Vendredi', 'Vendredi'),
       ### ('Samedi', 'Samedi')
    ###], string='Jour', required=True)###

    groupe_exam_id = fields.Many2one('gexam.groupe_exam', string="Groupe Examen", required=True)


    salle_id = fields.Many2one('gexam.salle', string='Salle')


    seance_ids = fields.One2many('gexam.seance', 'calendrier_salle_id', string="Séances liées au calendrier")

    seance_groupe_ids = fields.One2many(
        'gexam.seance',
        'groupe_exam_id',
        string="Séances du groupe",
        compute='_compute_seance_groupe_ids',
        readonly=True
    )

    date = fields.Date(string="Date d'examen", compute="_compute_date", store=True)


    student_id = fields.Many2one('gexam.student', string="Étudiant")  # clé inverse
    @api.depends('seance_ids.date')
    def _compute_date(self):
        for record in self:
            # ^pour appeler la seance selon date
            record.date = record.seance_ids and record.seance_ids[0].date or False
    # 🔽 Relation avec spécialité
    specialite_id = fields.Many2one('gexam.specialite', string="Spécialité")

    @api.depends('groupe_exam_id')
    def _compute_seance_groupe_ids(self):
        for record in self:
            if record.groupe_exam_id:
                record.seance_groupe_ids = record.groupe_exam_id.seance_ids
            else:
                record.seance_groupe_ids = self.env['gexam.seance']







