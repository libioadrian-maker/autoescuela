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


from datetime import date
from odoo import api, fields, models


class Autoescuela(models.Model):
    _name = 'autoescuela.autoescuela'
    _description = 'Autoescuela'

    name = fields.Char(string='Nombre', required=True)
    domicilio = fields.Char(string='Domicilio')
    localidad = fields.Char(string='Localidad')
    provincia = fields.Char(string='Provincia')
    contacto = fields.Char(string='Contacto')

    examen_ids = fields.Many2many('autoescuela.examen', string='Exámenes')
    profesor_ids = fields.One2many('autoescuela.profesor', 'autoescuela_id', string='Profesores')
    alumno_ids = fields.One2many('autoescuela.alumno', 'autoescuela_id', string='Alumnos')


class Profesor(models.Model):
    _name = 'autoescuela.profesor'
    _description = 'Profesor'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)
    coche = fields.Char(string='Coche')
    matricula = fields.Char(string='Matrícula')
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    incorporacion = fields.Date(string='Fecha de incorporación')
    antiguedad = fields.Integer(string='Antigüedad', compute='_compute_antiguedad', store=True)
    alumno_ids = fields.One2many('autoescuela.alumno', 'profesor_id', string='Alumnos')

    @api.depends('incorporacion')
    def _compute_antiguedad(self):
        hoy = fields.Date.today()
        for record in self:
            record.antiguedad = (
                max(relativedelta(hoy, record.incorporacion).years, 0)
                if record.incorporacion else 0
            )


class Alumno(models.Model):
    _name = 'autoescuela.alumno'
    _description = 'Alumno'

    name = fields.Char(string='Nombre y apellidos', required=True)
    dni = fields.Char(string='DNI', required=True)
    autoescuela_id = fields.Many2one('autoescuela.autoescuela', string='Autoescuela')
    profesor_id = fields.Many2one('autoescuela.profesor', string='Profesor')
    examen_ids = fields.One2many('autoescuela.examen', 'alumno_id', string='Exámenes')
    domicilio = fields.Char(string='Domicilio')
    matricula = fields.Char(string='Matrícula')


class Examen(models.Model):
    _name = 'autoescuela.examen'
    _description = 'Examen'

    name = fields.Char(string='Código', readonly=True, copy=False, default='Nuevo')
    fecha = fields.Date(string='Fecha')
    autoescuela_ids = fields.Many2many('autoescuela.autoescuela', string='Autoescuelas')
    alumno_id = fields.Many2one('autoescuela.alumno', string='Alumno', required=True)
    moneda_id = fields.Many2one('res.currency', string='Moneda')
    precio = fields.Monetary(string='Precio del Examen', currency_field='moneda_id')
    clases = fields.Integer(string='Clases')
    carnet = fields.Char(
        string='Carnet',
        required=True,
        help=(
            'AM = Ciclomotores (hasta 50 cc), '
            'A1 = Motocicletas (potencia máxima 11 kW), '
            'A2 = Motocicletas (potencia máxima 35 kW), '
            'A = Motocicletas y triciclos de motor, '
            'B = Automóviles (MMA hasta 3.500 kg)'
        ),
    )
    aprobado = fields.Boolean(string='Aprobado')