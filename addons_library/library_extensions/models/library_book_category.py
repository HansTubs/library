# -*- coding: utf-8 -*-

from odoo import models, fields, api

class LibraryBookCategory(models.Model):
    _name = "library.book.category"

    name = fields.Char(string="Name",
                           required=True,)
    
    _sql_constraints = [
        (
            "name_unique",
            "UNIQUE(name)",
            "The book category name must be unique.",
        )
    ]