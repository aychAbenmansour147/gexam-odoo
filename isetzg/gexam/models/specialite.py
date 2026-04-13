from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Specialite(models.Model):
    _name = 'gexam.specialite'
    _description = 'Spécialité'
    _order = 'code'  # Trie les spécialités par code par défaut

    code = fields.Char(string='Code Spécialité', required=True)
    name = fields.Char(string='Désignation', required=True)
    niveau_etude = fields.Selection([
        ('1', '1er niveau'),
        ('2', '2ème niveau'),
        ('3', '3ème niveau')
    ], string="Niveau d'étude", required=True)

    departement_id = fields.Many2one('gexam.departement', string='Département', ondelete='cascade')

    groupe_ids = fields.One2many('gexam.groupe', 'specialite_id', string='Groupes')

    # Correction : Une spécialité a plusieurs matières
    matiere_ids = fields.One2many('gexam.matiere', 'specialite_id', string='Matières', ondelete='set null')

    # Relation inverse vers le modèle CalendrierSP
    calendrier_sp_ids = fields.One2many("gexam.calendrier.sp", "specialite_id", string="Calendrier SP")
    # Relation inverse vers le modèle groupe_exam_id
    ###groupe_exam_ids = fields.One2many('gexam.groupe_exam', 'specialite_id', string='Groupes examen')


    _sql_constraints = [
        ('unique_code', 'UNIQUE(code)', 'Le Code Spécialité doit être unique.')
    ]

    @api.constrains('code')
    def _check_unique_code(self):
        for record in self:
            if self.search_count([('code', '=', record.code)]) > 1:
                raise ValidationError("Le Code Spécialité doit être unique.")

