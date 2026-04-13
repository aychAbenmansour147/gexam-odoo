# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Departement(models.Model):
    _name = 'gexam.departement'
    _description = 'Département'

    iddep = fields.Char('Id Dep', required=True, size=2)
    name = fields.Char('Nom Dep', required=True)

    ############ Relation One2many avec les spécialités ##############
    specialite_ids = fields.One2many('gexam.specialite', 'departement_id',string='Spécialités')
    ############ Relation One2many avec les enseignant ##############
    enseignant_ids = fields.One2many('gexam.enseignant', 'departement_id', string='Enseignants')

    ########### fonction  Pour éviter la répétition de l'ID Dep ###########

    _sql_constraints = [
        ('unique_iddep', 'UNIQUE(iddep)', 'Le Id Département doit être unique.'),
    ]

    @api.constrains('iddep')
    def _check_unique_iddep(self):
        for record in self:
            if self.search_count([('iddep', '=', record.name)]) > 1:
                raise ValidationError("Le Id Département doit être unique.")

    ##########################################################################

