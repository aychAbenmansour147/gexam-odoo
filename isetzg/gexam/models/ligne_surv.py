from odoo import models, fields

class SeanceSurveillance(models.Model):
    _name = 'gexam.seance_surv'
    _description = 'Séance de Surveillance'

    calendrier_surv_id = fields.Many2one('gexam.calendrier_surv', string="Calendrier de surveillance")

    seance_id = fields.Many2one('gexam.seance', string="Séance")
    groupe_exam_id = fields.Many2one('gexam.groupe_exam', string="Groupe d\'Examen")

    # Enseignant assigné
    enseignant_ids = fields.Many2many(
        comodel_name='gexam.enseignant',
        relation='gexam_surv_enseignant_rel',
        column1='seance_surv_id',
        column2='enseignant_id',
        string='Enseignants assignés'
    )

    # Champs liés à la séance
    date = fields.Date(related='seance_id.date', string="Date", store=True)
    jour = fields.Selection(related='seance_id.jour', string="Jour", store=True)
    heure_debut = fields.Float(related='seance_id.heure_debut', string="Heure Début", store=True)
    heure_fin = fields.Float(related='seance_id.heure_fin', string="Heure Fin", store=True)
    matiere_id = fields.Many2one(related='seance_id.matiere_id', string="Matière", store=True)
    salle_id = fields.Many2one(related='seance_id.salle_id', string="Salle", store=True)
