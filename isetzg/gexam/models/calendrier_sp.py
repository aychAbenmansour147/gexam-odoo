from odoo import models, fields,api
from odoo.exceptions import ValidationError
class CalendrierSP(models.Model):
    _name = 'gexam.calendrier.sp'  # Correction ici
    _description = 'Calendrier des examens'

    annee_universitaire = fields.Char(string='Année Universitaire', required=True)
    semestre = fields.Selection([
        ('SU1', 'SU1'),
        ('SU2', 'SU2')
    ], string='Semestre', required=True)
    session = fields.Selection([
        ('DC1', 'DC1'),
        ('DS1', 'DS1'),
        ('DC2', 'DC2'),
        ('DS2', 'DS2'),
        ('DC3', 'DC3')
    ], string='Session', required=True)
    jour = fields.Selection([
        ('Lundi', 'Lundi'),
        ('Mardi', 'Mardi'),
        ('Mercredi', 'Mercredi'),
        ('Jeudi', 'Jeudi'),
        ('Vendredi', 'Vendredi'),
        ('Samedi', 'Samedi')
    ], string='Jour', required=True)
    date = fields.Date(string='Date', required=True)
    seance_id = fields.Many2one('gexam.seance', string='Séance', ondelete='set null')  # Correction de 'seance' en 'gexam.seance'
    specialite_id = fields.Many2one("gexam.specialite", string="Spécialité", ondelete="cascade")
    matiere_id = fields.Many2one('gexam.matiere', string='Matière',ondelete='set null')  # Correction de 'matiere' en 'gexam.matiere'


#################Controle de saisie sur le matire dat seance #####################################
    _sql_constraints = [
        ('unique_matiere_date_seance', 'UNIQUE(matiere_id, date, seance_id)',
         'Un examen avec la même matière, date et séance existe déjà !')
    ]

    @api.constrains('matiere_id', 'date', 'seance_id')
    def _check_duplicate_exam(self):
        for record in self:
            duplicate = self.env['gexam.calendrier.sp'].search([
                ('matiere_id', '=', record.matiere_id.id),
                ('date', '=', record.date),
                ('seance_id', '=', record.seance_id.id),
                ('id', '!=', record.id)  # Exclure l'enregistrement actuel en cas de modification
            ])
            if duplicate:
                raise ValidationError("Un examen avec la même matière, date et séance existe déjà !")




            ###########################################################################""""

