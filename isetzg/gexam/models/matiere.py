from odoo import models, fields, api
from odoo.exceptions import ValidationError
class Matiere(models.Model):
    _name = 'gexam.matiere'
    _description = 'Matière'
    _order = 'code'  # Trie les matières par code par défaut
    _rec_name = 'name'

    code = fields.Char(string='Code Matière', required=True)
    name = fields.Char(string='Matière', required=True)
    niveau_etude = fields.Selection([
        ('1', '1er niveau'),
        ('2', '2ème niveau'),
        ('3', '3ème niveau')
    ], string="Niveau d'étude", required=True)

    semestre_universitaire = fields.Selection([
        ('1', 'SU1'),
        ('2', 'SU2')
    ], string="Semestre Universitaire", required=True)
    regime = fields.Selection([
        ('DS', 'DS'),
        ('Examen', 'Examen')
    ], string="regime", required=True)

    coefficient=fields.Selection([
        ('1', '1'),
        ('1.5', '1.5'),
        ('2', '2'),
        ('2.5', '2.5'),
        ('3', '3'),
    ], string="coefficient", required=True)

    # Correction : Une matière appartient à une seule spécialité
    specialite_id = fields.Many2one('gexam.specialite', string='Spécialité', ondelete='cascade')



    _sql_constraints = [
        ('unique_code', 'UNIQUE(code)', 'Le Code Matière doit être unique.')
    ]

    @api.constrains('code')
    def _check_unique_code(self):
        for record in self:
            if self.search_count([('code', '=', record.code)]) > 1:
                raise ValidationError("Le Code Matière doit être unique.")
