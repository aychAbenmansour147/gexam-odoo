# -*- coding: utf-8 -*-

from odoo import models, fields,api

from odoo.exceptions import ValidationError
import secrets
import re
import random
import string

class Student(models.Model):
    _name = 'gexam.student'
    _description = 'Étudiant'

    name = fields.Char(string='Nom et Prénom', required=True)
    student_id = fields.Char(string='Matricule', required=True)
    ncin = fields.Char(string='NCIN', required=True)
    sexe = fields.Selection([('male', 'Male'), ('femelle', 'Femelle')])
    date_naissance = fields.Date('Date de Naissance', date_format='%d/%m/%y')
    email = fields.Char(string='Email')
    phone = fields.Char(string='Téléphone')
    student_img = fields.Image(string="Image")
    # Relation Many2one avec Groupe
    groupe_id = fields.Many2one('gexam.groupe', string='Groupe', ondelete='set null')






    ##############"relation Many2one avec calendrier salle
    calendrier_salle_id = fields.Many2one('gexam.calendrier.salle', string='Calendrier Salle', ondelete='set null')

    suivi_etu_id = fields.Many2one('gexam.suivi_etu', string="Suivi Étudiant", ondelete='set null')

    user_id = fields.Many2one('res.users', string="Utilisateur", ondelete='set null')
    calendrier_salle_ids = fields.One2many('gexam.calendrier_salle', 'student_id', string="Calendriers des Salles")

    _sql_constraints = [
        ('unique_student_id', 'UNIQUE(student_id)', 'Le matricule doit être unique.'),
        ('unique_email', 'UNIQUE(email)', 'L\'email de l\'étudiant doit être unique.')
    ]

    #### pour enregistrer les etudiants dans la liste uilisateurs###
    @api.model
    def create(self, vals):
        print("Création étudiant : ", vals)
        student = super().create(vals)

        if vals.get('email') and not vals.get('user_id'):
            print("Création utilisateur pour l'étudiant : ", vals.get('email'))

            # Générer un mot de passe si nécessaire
            password = self._generate_password()

            group_user = self.env.ref('base.group_user')

            # Créer l'utilisateur
            user = self.env['res.users'].create({
                'name': student.name,
                'login': student.email,
                'email': student.email,
                'groups_id': [(6, 0, [group_user.id])],
                'password': password,
            })

            # Assigner l'utilisateur à l'étudiant
            student.user_id = user.id

        return student

    def _generate_password(self):
        # Génération d'un mot de passe aléatoire
        return ''.join(random.choices(string.ascii_letters + string.digits, k=8))
    @api.constrains('email')
    def _check_email(self):
        for record in self:
            if record.email and not re.match(r"[^@]+@[^@]+\.[^@]+", record.email):
                raise ValidationError("Adresse email invalide : %s" % record.email)
##################################################################################################
            @api.model
            def nettoyer_references_cassees(self):
                Groupe = self.env['gexam.groupe']
                Calendrier = self.env['gexam.calendrier.salle']
                Suivi = self.env['gexam.suivi_etu']
                Users = self.env['res.users']

                students = self.search([])

                for student in students:
                    if student.groupe_id and not Groupe.browse(student.groupe_id.id).exists():
                        student.groupe_id = False
                    if student.calendrier_salle_id and not Calendrier.browse(student.calendrier_salle_id.id).exists():
                        student.calendrier_salle_id = False
                    if student.suivi_etu_id and not Suivi.browse(student.suivi_etu_id.id).exists():
                        student.suivi_etu_id = False
                    if student.user_id and not Users.browse(student.user_id.id).exists():
                        student.user_id = False

                return "Nettoyage terminé"

        ###########################################################"""



