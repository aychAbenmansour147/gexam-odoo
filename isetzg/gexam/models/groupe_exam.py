from odoo import models, fields,api
from odoo.exceptions import ValidationError

class GroupeExam(models.Model):
    _name = 'gexam.groupe_exam'
    _description = "Groupe d'examen"

    code = fields.Char(string="Code")
    name = fields.Char(string="Nom")
    effectif = fields.Char(string="Effectif")

    seance_ids = fields.One2many('gexam.seance', 'groupe_exam_id', string="Séances", ondelete='set null')


    calendrier_salle_ids = fields.One2many(
        'gexam.calendrier_salle',
        'groupe_exam_id',
        string="Calendriers d'examen",
         ondelete = 'set null'
    )
    groupe_id = fields.Many2one(
        'gexam.groupe',
        string="Groupe pédagogique",
        required=False,
        ondelete='set null',
        help="Groupe pédagogique concerné par cet examen"
    )

    student_ids = fields.Many2many(
        'gexam.student',
        string="Étudiants",
        help="Étudiants liés aux groupes sélectionnés"

    )

    @api.onchange('groupe_id')
    def _onchange_groupe_ids_temp(self):
        if self.groupe_ids:
            self.student_ids = [(6, 0, self.groupe_ids.mapped('student_ids').ids)]
        else:
            self.student_ids = [(6, 0, [])]

    ###groupe_id = fields.Many2one('gexam.groupe', string="Groupe")  # 👈 Ajoute ce champ


    # Relation inverse vers le modèle groupe
   ### groupe_ids = fields.One2many('gexam.groupe', 'groupe_exam_ids', string='Groupes')

    # relation inverse vers model calendrier salle
    ###calendrier_salle_ids = fields.One2many('gexam.calendrier_salle', 'groupe_exam_id', string='Calendriers')
     #relation inverse vers model stident
    ###student_ids = fields.Many2many('gexam.student', string="Étudiants")
     #relation iverse vers model specialite
   ### specialite_id = fields.Many2one('gexam.specialite', string='Spécialité')





    matiere_ids = fields.Many2many(
        'gexam.matiere',
        compute='_compute_matiere_ids',
        string="Matières disponibles"

    )




    #pour implementer tous les etudiant qui appartient a un groupe de maniere automatique
   # @api.onchange('groupe_ids_temp')
   # def _onchange_groupe_ids_temp(self):
        # Met à jour automatiquement les étudiants liés aux groupes sélectionnés
        #students = self.groupe_ids_temp.mapped('student_ids')
        #self.student_ids = [(6, 0, students.ids)]

    # modèle gexam.groupe_exam
    groupe_ids = fields.Many2many(
        'gexam.groupe',
        'gexam_groupe_exam_groupe_rel',
        'groupe_exam_id', 'groupe_id',
        string='Groupes liés',
    )



    @api.onchange('groupe_ids')
    def _onchange_groupe_ids_temp(self):
        self.groupe_ids = self.groupe_ids
        self.student_ids = [(6, 0, self.groupe_ids.mapped('student_ids').ids)]

        @api.depends('calendrier_salle_ids.matiere_id')
        def _compute_matiere_ids(self):
            for record in self:
                record.matiere_ids = record.calendrier_salle_ids.mapped('matiere_id')




