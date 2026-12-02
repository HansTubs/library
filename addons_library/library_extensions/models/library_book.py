# -*- coding: utf-8 -*-

from odoo import models, fields, api


class LibraryBook(models.Model):
    #_inherit is a strict (?) keyword reminder lang 
    #keywords uses _ first (check ORM API part in the documentation para hindi malito)
    
    _inherit = "library.book"

    author_id = fields.Many2one(
        comodel_name="res.partner",
        string="Author",
        required=True,
    )
    category_id = fields.Many2many(
        comodel_name="library.book.category",
        string="Categories",
    )