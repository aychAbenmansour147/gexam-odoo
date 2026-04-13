# -*- coding: utf-8 -*-

from odoo import models, fields, api


class RhisetzgCongee(models.Model):
    _name = 'grh.conge'

    idconge = fields.Char('Id Congé', required=True, size=2)
    name = fields.Char('Congé', required=True)

    ########### fonction  Pour éviter la répétition de l'ID Congée ###########

    _sql_constraints = [
        ('unique_idconge', 'UNIQUE(idconge)', 'Le Id Congé doit être unique.'),
    ]

    @api.constrains('idconge')
    def _check_unique_idconge(self):
        for record in self:
            if self.search_count([('idconge', '=', record.name)]) > 1:
                raise ValidationError("Le Id Congé doit être unique.")

    ##########################################################################



