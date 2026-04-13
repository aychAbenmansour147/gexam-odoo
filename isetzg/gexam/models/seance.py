import re
from odoo import models, fields, api
from odoo.exceptions import ValidationError

class Seance(models.Model):
    _name = 'gexam.seance'
    _description = 'Séance des examens'
    _rec_name = 'name'

    name = fields.Char(string='Séance')
    code=fields.Char(string="code")
    date = fields.Date(string="Date",store=True)
    jour = fields.Selection([
        ('Lundi', 'Lundi'),
        ('Mardi', 'Mardi'),
        ('Mercredi', 'Mercredi'),
        ('Jeudi', 'Jeudi'),
        ('Vendredi', 'Vendredi'),
        ('Samedi', 'Samedi')
    ], string="Jour")

    heure_debut = fields.Float(string='Heure Début', required=True,
                               help="Heure de début au format HH.MM (ex: 8.30 pour 8h30)")
    heure_fin = fields.Float(string='Heure Fin', required=True, help="Heure de fin calculée automatiquement")
    duree = fields.Float(string="Durée (en heures)", compute="_compute_duree", store=True,
                         help="Durée de la séance en heures calculée automatiquement")
  ########################################################################################
    matiere_id = fields.Many2one('gexam.matiere', string="Matière", ondelete='set null')
    salle_id = fields.Many2one('gexam.salle', string="Salle")
    groupe_exam_id = fields.Many2one('gexam.groupe_exam', string="Groupe d'examen")
    calendrier_salle_id = fields.Many2one('gexam.calendrier_salle', string="Calendrier Salle")

    enseignant_id = fields.Many2one('gexam.enseignant', string="Enseignant")
    calendrier_surv_id = fields.Many2one('gexam.calendrier_surv', string="Calendrier de surveillance")


    #################################################################################"

    @api.onchange('name')
    def _onchange_name(self):
        if self.name:
            match = re.search(r"(\d{1,2})h(\d{2})\s*[aà]?\s*(\d{1,2})h(\d{2})", self.name)
            if match:
                heure_debut = int(match.group(1)) + int(match.group(2)) / 60.0
                heure_fin = int(match.group(3)) + int(match.group(4)) / 60.0
                self.heure_debut = heure_debut
                self.heure_fin = heure_fin
            else:
                self.heure_debut = 0.0
                self.heure_fin = 0.0

    @api.depends('heure_debut', 'heure_fin')
    def _compute_duree(self):
        for record in self:
            if record.heure_debut and record.heure_fin:
                start_heures = int(record.heure_debut)
                start_minutes = (record.heure_debut - start_heures) * 60
                start_total_minutes = start_heures * 60 + start_minutes

                end_heures = int(record.heure_fin)
                end_minutes = (record.heure_fin - end_heures) * 60
                end_total_minutes = end_heures * 60 + end_minutes

                duree_minutes = end_total_minutes - start_total_minutes
                record.duree = duree_minutes / 60

    @api.constrains('salle_id', 'heure_debut', 'heure_fin', 'date', 'groupe_exam_id')
    def _check_salle_non_partagee_entre_groupes(self):
        for seance in self:
            if not seance.salle_id or not seance.date or not seance.groupe_exam_id:
                continue  # sécurité si champs manquants

            conflits = self.search([
                ('id', '!=', seance.id),
                ('salle_id', '=', seance.salle_id.id),
                ('date', '=', seance.date),
                ('heure_debut', '<', seance.heure_fin),
                ('heure_fin', '>', seance.heure_debut),
                ('groupe_exam_id', '!=', seance.groupe_exam_id.id),
            ])

            if conflits:
                raise ValidationError(
                    f"La salle {seance.salle_id.name} est déjà utilisée pour une autre séance (autre groupe d'examen) le {seance.date} à cette plage horaire.")
