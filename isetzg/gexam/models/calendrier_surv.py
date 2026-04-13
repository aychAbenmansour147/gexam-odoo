from odoo import models, fields, api

from odoo import models, fields, api

class CalendrierSurv(models.Model):
    _name = 'gexam.calendrier_surv'
    _description = 'Calendrier de surveillance'

    code = fields.Char(string="code")
    name = fields.Char(string="Nom")
    annee_universitaire = fields.Char(string="Année Universitaire", required=True, default="2025/2026")

    semestre = fields.Selection([
        ('SU1', 'SU1'),
        ('SU2', 'SU2')
    ], string='Semestre', required=True, default='SU1')

    session = fields.Selection([
        ('DC1', 'DC1'),
        ('DS1', 'DS1'),
        ('DC2', 'DC2'),
        ('DS2', 'DS2'),
        ('DC3', 'DC3')
    ], string='Session', required=True, default='DC1')
    groupe_exam_id = fields.Many2one('gexam.groupe_exam', string="Groupe d'examen")
    seance_ids = fields.One2many('gexam.seance', 'calendrier_surv_id', string="Séances de surveillance")
    seance_surv_ids = fields.One2many(
        'gexam.seance_surv',  # nom exact du modèle corrigé ici aussi
        'calendrier_surv_id',  # nom exact du champ Many2one dans seance_surv
        string="Séances de surveillance"
    )

    @api.model
    def create(self, vals):
        record = super().create(vals)
        if record.groupe_exam_id:
            record._create_seance_surv()
        return record

    def write(self, vals):
        res = super().write(vals)
        if 'groupe_exam_id' in vals:
            self._create_seance_surv()
        return res

    def _create_seance_surv(self):
        for rec in self:
            # Supprime les anciennes séances liées
            rec.seance_surv_ids.unlink()
            # Crée les nouvelles liées au groupe
            seance_surv_vals = []
            for seance in rec.groupe_exam_id.seance_ids:
                seance_surv_vals.append((0, 0, {
                    'seance_id': seance.id,
                    'groupe_exam_id': rec.groupe_exam_id.id,
                    'calendrier_surv_id': rec.id,
                }))
            rec.seance_surv_ids = seance_surv_vals

    @api.onchange('groupe_exam_id')
    def _onchange_groupe_exam_id(self):
        if self.groupe_exam_id:
            seance_surv_vals = []
            for seance in self.groupe_exam_id.seance_ids:
                seance_surv_vals.append((0, 0, {
                    'seance_id': seance.id,
                    'groupe_exam_id': self.groupe_exam_id.id,
                }))
            self.seance_surv_ids = seance_surv_vals
        else:
            self.seance_surv_ids = [(5, 0, 0)]

