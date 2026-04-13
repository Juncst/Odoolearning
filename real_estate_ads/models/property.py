from odoo import fields, models

class Property(models.Model):
    _name = "estate.property"
    _description = "Property"

    name= fields.Char(string="Name", required=True, default="Insert a name here")
    tag_ids = fields.Many2many('estate.property.tag', string="Property Tags")
    type_id = fields.Many2one(comodel_name="estate.property.type", string="Property Type")
    description = fields.Text(string="Description")
    postcode = fields.Char(string="Postcode")
    date_availability = fields.Date(string="Available from")
    expected_price = fields.Float(string="Expected Price")
    best_offer = fields.Float(string="Best Offer")
    selling_price = fields.Float(string="Selling Price")
    bedrooms = fields.Integer(string="Bedrooms")
    living_area = fields.Integer(string="Living Area(sqm)")
    facades = fields.Integer(string="Facades")
    garages = fields.Boolean(string="Garage", default=False)
    garden = fields.Boolean(string="Garden", default=False)
    garden_area = fields.Integer(string="Garden Area")
    offer_ids = fields.One2many('estate.property.offer', 'property_id', string="Offers")

    #[(valor, etiqueta), (valor, etiqueta)]
    garden_orientation = fields.Selection(
        [('north', 'North'),
         ('south', 'South'),
         ('east', 'East'),
         ('west', 'West'),],
        string="Total Orientation", default="north")

    #Models that odoo automatically create are: id, create_date, create_uid, write_date, write_uid

class PropertyType(models.Model):
    _name = "estate.property.type"

    name = fields.Char(string="Name", required=True)

class PropertyTag(models.Model):
    _name = "estate.property.tag"
    _description = "Property Tag"

    name = fields.Char(string="Name", required=True)
