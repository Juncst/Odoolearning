from odoo import fields, models

class PropertyOffer(models.Model):
    _name = "estate.property.offer"
    _description = "Property Offer"

    price = fields.Float(string="Price")
    status = fields.Selection([('accepted', 'Accepted'),('rejected', 'Rejected')],string="Status")
    partner_id = fields.Many2one('res.partner',string="Customer")
    property_id = fields.Many2one('estate.property',string="Property")

