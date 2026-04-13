from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Salle(models.Model):
    _name = 'gexam.salle'
    _description = 'Salle'

    code = fields.Char(string='Code Salle',ondelete='set null')
    name = fields.Char(string='Nom Salle',ondelete='set null')
    capacite = fields.Integer(string='Capacité', required=True)


    ####################################################""

    seance_ids = fields.One2many('gexam.seance', 'salle_id', string="Séances")
    ###################################################################

    calendrier_ids = fields.One2many('gexam.calendrier_salle', 'salle_id', string='Calendriers')


    _sql_constraints = [
        ('unique_code', 'UNIQUE(code)', 'Le Code Salle doit être unique.')
    ]

    @api.constrains('code')
    def _check_unique_code(self):
        for record in self:
            if self.search_count([('code', '=', record.code)]) > 1:
                raise ValidationError("Le Code Salle doit être unique.")

            def name_get(self):
                result = []
                for salle in self:
                    name = f"{salle.name} ({salle.capacite} places)"
                    result.append((salle.id, name))
                return result
