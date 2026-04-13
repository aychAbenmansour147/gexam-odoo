from odoo import models, fields, api
from odoo.exceptions import ValidationError


class Responsableped(models.Model):
    _name = 'gexam.responsableped'
    _description = 'responsable pedagogique'

    name = fields.Char(string='Nom et Prénom', required=True)
    resPed_id = fields.Char(string='Matricule', required=True)
    ncin = fields.Char(string='NCIN', required=True)
    email = fields.Char(string='Email')
    resPed_img = fields.Image(string="Image")
    user_id = fields.Many2one('res.users', string="Utilisateur lié", readonly=True)

    @api.model
    def create(self, vals):
        responsable = super(Responsableped, self).create(vals)

        if not responsable.user_id and responsable.email:
            user = self.env['res.users'].create({
                'name': responsable.name,
                'login': responsable.email,
                'email': responsable.email,
                'password': 'azerty',
                'groups_id': [(6, 0, [self.env.ref('gexam.group_responsable_pedagogique').id])],
            })
            responsable.user_id = user.id

        return responsable