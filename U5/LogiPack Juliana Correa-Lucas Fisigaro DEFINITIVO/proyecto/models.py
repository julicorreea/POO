from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
db = SQLAlchemy()

# Defino los modelos de la aplicación
class Sucursal(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    numero=db.Column(db.Integer, nullable=False)
    provincia=db.Column(db.String(100),nullable=False)
    localidad = db.Column(db.String(100), nullable=False)
    direccion = db.Column(db.String(200), nullable=False)
    
    # Relaciones
    paquete = db.relationship('Paquete', backref=db.backref('sucursales', lazy=True, single_parent=True))
    transporte=db.relationship('Transporte', backref=db.backref('sucursales', cascade='all, delete-orphan', lazy=True, single_parent=True))
    repartidor=db.relationship('Repartidor', backref=db.backref('sucursales', cascade='all, delete-orphan', lazy=True, single_parent=True))

class Paquete(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    numeroenvio = db.Column(db.Integer, unique=True, nullable=False)
    peso = db.Column(db.Float, nullable=False)
    nomdestinatario = db.Column(db.String(100), nullable=False)
    dirdestinatario = db.Column(db.String(200), nullable=False)
    entregado=db.Column(db.Boolean,nullable=True)
    observaciones=db.Column(db.String(500),nullable=True)
    idtransporte = db.Column(db.Integer, nullable=False)
    idrepartidor= db.Column(db.Integer, nullable=False)
    
    # Llaves foráneas
    idsucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id', ondelete='CASCADE'),nullable=False)
    idtransporte=db.Column(db.Integer, db.ForeignKey("transporte.id", ondelete='CASCADE'),nullable=False) 
    idrepartidor=db.Column(db.Integer, db.ForeignKey('repartidor.id', ondelete='CASCADE'),nullable=False)
    
class Transporte(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    numerotransporte = db.Column(db.String(50), nullable=False)
    fechahorasalida = db.Column(db.DateTime, nullable=False)
    fechahorallegada= db.Column(db.DateTime, nullable=False)
    
    # Llave foránea a sucursal
    idsucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id', ondelete='CASCADE'),nullable=False)
    

class Repartidor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    numero= db.Column(db.Integer, nullable=False)
    nombre = db.Column(db.String(60), nullable=False)
    dni= db.Column(db.String(8), nullable=False)
    idsucursal = db.Column(db.Integer, db.ForeignKey('sucursal.id', ondelete='CASCADE'), nullable=False)


