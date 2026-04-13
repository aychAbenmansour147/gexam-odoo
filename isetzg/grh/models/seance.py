# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import time

class RhisetzgSeance(models.Model):
    _name = 'grh.seance'
    _description = 'Séance'

    idseance = fields.Char('Id seance', required=True, size=2)
    name = fields.Char('Séance', required=True)
    heurd = fields.Float('Début', required=True, help="Heure de début (au format décimal, par exemple, 14.5 pour 14h30)")
    heurf = fields.Float('Fin', required=True, help="Heure de fin (au format décimal, par exemple, 16.75 pour 16h45)")

    @api.model
    def _float_to_time(self, float_hour):
        """Convert a float representing hours (e.g., 14.5) to a time object."""
        hours = int(float_hour)
        minutes = int((float_hour - hours) * 60)
        return time(hour=hours, minute=minutes)

    @api.model
    def _time_to_float(self, time_obj):
        """Convert a time object to a float representing hours (e.g., 14:30 -> 14.5)."""
        return time_obj.hour + time_obj.minute / 60.0

    ########### fonction  Pour éviter la répétition de l'ID Congée ###########

    _sql_constraints = [
        ('unique_idseance', 'UNIQUE(idseance)', 'Le Id Séance doit être unique.'),
    ]

    @api.constrains('idseance')
    def _check_unique_idseance(self):
        for record in self:
            if self.search_count([('idseance', '=', record.name)]) > 1:
                raise ValidationError("Le Id Séance doit être unique.")

    ##########################################################################

