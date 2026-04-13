# -*- coding: utf-8 -*-
from odoo import models, fields,api
from odoo.exceptions import ValidationError

class Groupe(models.Model):
    _name = 'gexam.groupe'
    _description = 'Groupe'
    _order = 'code_groupe'  # Trie les groupes par code_groupe par défaut

    code_groupe = fields.Char(string='Code Groupe', required=True, help="Code unique pour chaque groupe")
    name = fields.Char(string='Nom du Groupe', required=True, help="Nom du groupe")
    effectif = fields.Integer(string='Effectif', default=0, help="Nombre d'étudiants dans le groupe")
    niveau_etude = fields.Selection([
        ('1', '1er niveau'),
        ('2', '2ème niveau'),
        ('3', '3ème niveau')
    ], string='Niveau d\'étude', required=True)


    ############### Relation Many2one avec la Spécialité ###############
    specialite_id = fields.Many2one('gexam.specialite', string='Spécialité',
                                    required=True, ondelete='cascade',
                                    help="La spécialité à laquelle appartient ce groupe")

    ############### Relation One2many avec Student ###############
    student_ids = fields.One2many('gexam.student', 'groupe_id', string='Étudiants')

    ###groupe_exam_ids = fields.Many2one(
      ###  'gexam.groupe_exam',
       ### string='groupe_exam',
        ###required=False,  # enlever l'obligation
        ###ondelete='set null'  # éviter les erreurs à la suppression
    ###)

    # Contrainte SQL pour l'unicité du code_groupe
    _sql_constraints = [
        ('unique_code_groupe', 'UNIQUE(code_groupe)', 'Le Code Groupe doit être unique.')
    ]

    # Fonction de validation pour vérifier l'unicité du code_groupe
    @api.constrains('code_groupe')
    def _check_unique_code_groupe(self):
        for record in self:
            # Recherche si un autre groupe existe avec le même code_groupe
            if self.search_count([('code_groupe', '=', record.code_groupe)]) > 1:
                raise ValidationError("Le Code Groupe doit être unique.")