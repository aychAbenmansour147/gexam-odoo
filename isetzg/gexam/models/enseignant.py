# -*- coding: utf-8 -*-
# models/student.py
from odoo import models, fields, api
from odoo.exceptions import ValidationError
import secrets
import re
import random
import string


class Enseignant(models.Model):
    _name = 'gexam.enseignant'
    _description = 'Enseignant'

    name = fields.Char(string='Nom et Prénom', required=True)
    enseignant_id = fields.Char(string='Matricule', required=True)
    ncin = fields.Char(string='NCIN', required=True)
    sexe = fields.Selection([('male', 'Male'), ('femelle', 'Femelle')])
    date_naissance = fields.Date('D_naissance', date_format='%d/%m/%y')
    email = fields.Char(string='Email',required=True)
    phone = fields.Char(string='Téléphone')
    enseignant_img = fields.Image(string="Image")
    user_id = fields.Many2one('res.users', string="Utilisateur", ondelete='set null')

    ############### Relation Many2one avec Département ###############

    departement_id = fields.Many2one(
        'gexam.departement',
        string='Département',
        required=False,
        ondelete='cascade'
    )
    ############### Relation Many2one avec grade ###############

    grade_id = fields.Many2one(
        'gexam.grade',
        string='Grade',
        required=True,
        ondelete='cascade'
    )
    seance_surv_ids = fields.Many2many(
        comodel_name='gexam.seance_surv',
        relation='gexam_surv_enseignant_rel',
        column1='enseignant_id',
        column2='seance_surv_id',  # nom correct
        string='Calendrier de surveillance'
    )

    ########### fonction  Pour éviter la répétition de la Matricule Enseignant ###########

    _sql_constraints = [
        ('unique_enseignant_id', 'UNIQUE(enseignant_id)', 'La Matricule Enseignant doit être unique.'),
        ('unique_ncin', 'UNIQUE(ncin)', 'Le N°CIN Enseignant doit être unique.'),
    ]

    @api.constrains('enseignant_id')
    def _check_unique_enseignant_id(self):
        for record in self:
            if self.search_count([('enseignant_id', '=', record.enseignant_id)]) > 1:
                raise ValidationError("La Matricule Enseignant doit être unique.")

    @api.constrains('ncin')
    def _check_unique_ncin(self):
        for record in self:
            if self.search_count([('ncin', '=', record.ncin)]) > 1:
                raise ValidationError("Le N°CIN Enseignant doit être unique.")

    @api.model
    def _update_invalid_enseignants(self):
        enseignants = self.search([('grade_id', '=', False)])
        for enseignant in enseignants:
            enseignant.grade_id = self.env['gexam.grade'].search([], limit=1)
    #### pour enregistrer les enseignants dans la liste uilisateurs###
    @api.model
    def create(self, vals):
        print("Création enseignant : ", vals)
        enseignant = super().create(vals)

        if vals.get('email') and not vals.get('user_id'):
            print("Création utilisateur pour l'enseignant : ", vals.get('email'))

            # Générer un mot de passe
            password = self._generate_password()

            # Groupe utilisateur basique (vous pouvez remplacer par un groupe spécifique aux enseignants si besoin)
            group_user = self.env.ref('base.group_user')

            # Création de l'utilisateur
            user = self.env['res.users'].create({
                'name': enseignant.name,
                'login': enseignant.email,
                'email': enseignant.email,
                'groups_id': [(6, 0, [group_user.id])],
                'password': password,
            })

            # Lier l'utilisateur à l'enseignant
            enseignant.user_id = user.id

        return enseignant

    def _generate_password(self):
        return ''.join(random.choices(string.ascii_letters + string.digits, k=8))

    @api.constrains('email')
    def _check_email(self):
        for record in self:
            if record.email and not re.match(r"[^@]+@[^@]+\.[^@]+", record.email):
                raise ValidationError("Adresse email invalide : %s" % record.email)
