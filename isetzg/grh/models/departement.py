# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RhisetzgDepartement(models.Model):
    _name = 'grh.departement'

    iddep = fields.Char('Id Dep', required=True, size=2)
    name = fields.Char('Nom Dep', required=True)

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

