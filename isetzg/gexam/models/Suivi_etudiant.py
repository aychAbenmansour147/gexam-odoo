from odoo import models, fields, api


class SuiviEtudiant(models.Model):
    _name = 'gexam.suivi_etu'
    _description = 'Suivi des étudiants'

    code = fields.Char(string="Code")
    name = fields.Char(string="Nom de suivi")

    # Champs avec des valeurs par défaut
    annee_universitaire = fields.Char(string="Année Universitaire", default="2025/2026")
    semestre = fields.Char(string="Semestre", default="Semestre 1")
    session = fields.Char(string="Session", default="DC1")

    groupe_exam_id = fields.Many2one('gexam.groupe_exam', string="Groupe Examen")
    calendrier_id = fields.Many2one('gexam.calendrier_salle', string="Calendrier")
    # Autres champs existants
    matiere_id = fields.Many2one('gexam.matiere', string="Matière", ondelete='set null')

    specialite_id = fields.Many2one('gexam.specialite', string="Spécialité")
    seance_id = fields.Many2one('gexam.seance', string="Séance")

    ligne_presence_ids = fields.One2many('gexam.suivi_etu.ligne_presence', 'suivi_id', string='Lignes de présence')

    @api.onchange('groupe_exam_id')
    def _onchange_groupe_exam_id(self):
        if self.groupe_exam_id:
            self.ligne_presence_ids = [(5, 0, 0)]
            lines = []

            students = self.env['gexam.student'].search([
                ('groupe_id', 'in', self.groupe_exam_id.groupe_ids.ids)
            ])
            for student in students:
                lines.append((0, 0, {
                    'student_id': student.id,
                }))
            self.ligne_presence_ids = lines

    @api.depends('calendrier_id')
    def _compute_disponible_matiere_ids(self):
        for record in self:
            if record.calendrier_id:
                record.disponible_matiere_ids = record.calendrier_id.matiere_ids
            else:
                record.disponible_matiere_ids = False

    @api.onchange('matiere_id')
    def _onchange_matiere_id(self):
        if self.matiere_id and self.groupe_exam_id:
            calendrier = self.env['gexam.calendrier_salle'].search([
                ('matiere_id', '=', self.matiere_id.id),
                ('groupe_exam_id', '=', self.groupe_exam_id.id)
            ], limit=1)
            if calendrier:
                self.calendrier_id = calendrier.id
        else:
            self.calendrier_id = False


class GexamPresenceLine(models.Model):
    _name = 'gexam.suivi_etu.ligne_presence'
    _description = "Ligne de présence par étudiant"

    suivi_id = fields.Many2one('gexam.suivi_etu', string="Suivi")
    student_id = fields.Many2one('gexam.student', string="Étudiant")
    name = fields.Char(related='student_id.name', string="Nom", store=True)
    ncin = fields.Char(related='student_id.ncin', string="NCIN", store=True)
    present = fields.Boolean("Présent")
    absent = fields.Boolean("Absent")