# -*- coding: utf-8 -*-

from odoo import models, fields, api


class GrhPlanDeCarriere(models.Model):
    _name = 'grh.plandecarriere'

    idplancarriere = fields.Char('Id Plan de Carrière', unique=True, required=True)

    ########### fonction  Pour éviter la répétition de l'Id Plan de carrière ###########

    _sql_constraints = [
        ('unique_idplancarriere', 'UNIQUE(idplancarriere)', 'Le ID plan de Carriere doit être unique.'),
    ]

    @api.constrains('idplancarriere')
    def _check_unique_idplancarriere(self):
        for record in self:
            if self.search_count([('idplancarriere', '=', record.name)]) > 1:
                raise ValidationError("Le ID plan de Carriere doit être unique.")

    ##########################################################################

    name = fields.Char('Plan de Carrière', required=True)

    suiviplancarriere_id = fields.One2many(comodel_name='grh.suiviplandecarriere', inverse_name='plancarriere_id')
