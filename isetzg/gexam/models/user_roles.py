from odoo import models, fields,api

class ResUsers(models.Model):
    _inherit = 'res.users'

    gexam_student_id = fields.One2many('gexam.student', 'user_id', string="Étudiant lié")
    student_ids = fields.One2many('gexam.student', 'user_id', string="Students")

    calendrier_salle_ids = fields.Many2many(
        comodel_name='gexam.calendrier.salle',
        compute='_compute_calendrier_salle_ids',
        store=False,
        string="Mon Calendrier"
    )

    @api.depends('groups_id')
    def _compute_calendrier_salle_ids(self):
        for user in self:
            student = self.env['gexam.student'].search([('user_id', '=', user.id)], limit=1)
            if student and student.groupe_id:
                user.calendrier_salle_ids = self.env['gexam.calendrier.salle'].search([
                    ('groupe_exam_id', '=', student.groupe_id.id)
                ])
            else:
                user.calendrier_salle_ids = self.env['gexam.calendrier.salle'].browse()