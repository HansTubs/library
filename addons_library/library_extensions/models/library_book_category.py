# -*- coding: utf-8 -*-

from odoo import models, fields, api

class LibraryBookCategory(models.Model):
    _name = "library.book.category"

    name = fields.Char(string="Name",
                           required=True,)
    _sql_constraints = [
        (
            "unique_name",
            "UNIQUE(name)",
            "Must be a Unique Book Category",
        )
    ]

    @api.onchange("name")
    def _onchange_name(self):
        for record in self:
            if record.name:
                record.name = record.name.capitalize()