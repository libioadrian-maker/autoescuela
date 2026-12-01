# -*- coding: utf-8 -*-

# from odoo import models, fields, api


# class autoescuela(models.Model):
#     _name = 'autoescuela.autoescuela'
#     _description = 'autoescuela.autoescuela'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

from odoo import models, fields, api
class autoescuela (models.model):
    _name = 'autoescuela.name'
    _domicilio = 'autoescuela.domicilio'
    _localidad = 'autoescuela.localidad'
    _provincia = 'autoescuela.provincia'
    _contacto = 'autoescuela.contacto'


class profesor (models.model):
    _name = 'profesor.name'
    _dni = 'profesor.dni'
    _coche = 'profesor.coche'
    _matricula = 'profesor.matricula'
    _incorporacion = 'profesor.incorporacion'
    _antiguedad = 'profesor.antiguedad'

class examen (models.model):
    _name = 'examen.name'
    _fecha = 'examen.fecha'
    _precio = 'exmane.precio'
    _clases = 'examen.clases'
    _carnet = 'examen.carnet'
    _aprobado = 'examen.aprovado'

