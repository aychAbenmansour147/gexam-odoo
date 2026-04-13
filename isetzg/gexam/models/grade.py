# -*- coding: utf-8 -*-

from odoo import models, fields, api


class Grade(models.Model):
    _name = 'gexam.grade'

    idgrade = fields.Char('Id Grade', required=True, size=2)
    name = fields.Char('Grade', required=True)
    display_name = fields.Char(string='Display Name', compute='_compute_display_name', store=True)


    ########### Relation One2many pour afficher les enseignants associés ##############
    enseignant_ids = fields.One2many('gexam.enseignant', 'grade_id', string='Enseignants')

    # Compute method to generate the display name
    @api.depends('name')
    def _compute_display_name(self):
        for grade in self:
            grade.display_name = grade.name

    ########### fonction  Pour éviter la répétition de l'ID Grade ###########

    _sql_constraints = [
        ('unique_idgrade', 'UNIQUE(idgrade)', 'Le Id Grade doit être unique.'),
    ]

    @api.constrains('idgrade')
    def _check_unique_idgrade(self):
        for record in self:
            if self.search_count([('idgrade', '=', record.name)]) > 1:
                raise ValidationError("Le Id Grade doit être unique.")

    ##########################################################################
