from flask import Flask, render_template, request, redirect, url_for, flash, session
from models import db, Sucursal, Paquete, Repartidor, Transporte
import random
from datetime import datetime as dt

# Inicialización de la aplicación Flask
app = Flask(__name__)
app.config.from_pyfile('config.py')

# Inicialización de la base de datos
db.init_app(app)
with app.app_context():
    db.create_all()

# Función para generar identificadores únicos
def generarID(a, b):
    while True:
        identifier = random.randint(a, b)  # Genera un número aleatorio entre a y b
        if not Paquete.query.filter_by(numeroenvio=identifier).first():
            return identifier

# Ruta principal - Página de inicio
@app.route('/')
def index():
    return render_template('index.html')

# Ruta para seleccionar sucursal
@app.route('/select_sucursal')
def select_sucursal():
    sucursales = Sucursal.query.all()
    return render_template('select_sucursal.html', sucursales=sucursales)

# Ruta para el despachante
@app.route('/despachante', methods=['POST'])
def despachante():
    if 'idsucursal' not in request.form:
        flash('Error: Sucursal no seleccionada', 'danger')
        return redirect(url_for('select_sucursal'))

    sucursal_id = request.form['idsucursal']
    session['idsucursal'] = sucursal_id  # Almacena la sucursal seleccionada en la sesión
    sucursal = Sucursal.query.get(sucursal_id)
    session['sucursal_numero'] = sucursal.numero
    return render_template('despachante.html', sucursal=sucursal)

# Ruta para el repartidor
@app.route('/repartidor')
def repartidor():
    if 'repartidor_id' not in session:
        flash('Error: Debe iniciar sesión primero', 'danger')
        return redirect(url_for('repartidor_login'))

    repartidor_id = session['repartidor_id']
    repartidor = Repartidor.query.get(repartidor_id)

    if not repartidor:
        flash('Error: Repartidor no encontrado', 'danger')
        return redirect(url_for('repartidor_login'))

    return render_template('repartidor.html', repartidor=repartidor)

# Ruta para registrar un paquete
@app.route('/register_package', methods=['GET', 'POST'])
def register_package():
    if request.method == 'POST':
        # Validar los datos del formulario
        if 'peso' not in request.form or 'nomdestinatario' not in request.form or 'dirdestinatario' not in request.form:
            flash('Error: Todos los campos son requeridos', 'danger')
            return redirect(url_for('register_package'))

        peso = request.form['peso']
        nomdestinatario = request.form['nomdestinatario']
        dirdestinatario = request.form['dirdestinatario']

        idsucursal = session.get('idsucursal')

        if not idsucursal:
            flash('Error: ID de sucursal no encontrado en la sesión', 'danger')
            return redirect(url_for('select_sucursal'))

        numeroenvio = generarID(1000, 9999)  # Identificador único de 4 dígitos
        new_paquete = Paquete(
            numeroenvio=numeroenvio,
            peso=peso,
            nomdestinatario=nomdestinatario,
            dirdestinatario=dirdestinatario,
            entregado=False,  # Suponiendo que no ha sido entregado aún
            observaciones=None,
            idsucursal=idsucursal,
            idtransporte=0,  # No se ha asignado transporte aún
            idrepartidor=0  # No se ha asignado repartidor aún
        )
        db.session.add(new_paquete)
        db.session.commit()
        flash('Paquete registrado exitosamente', 'success')
        return redirect(url_for('index'))

    # Si es una solicitud GET, renderiza el formulario de registro
    sucursal_numero = session.get('sucursal_numero')
    return render_template('register_package.html', sucursal_numero=sucursal_numero)

# Ruta para registrar la salida de un transporte
@app.route('/salidatransporte', methods=['GET', 'POST'])
def salidatransporte():
    if request.method == 'POST':
        idsucursal_destino = request.form.get('idsucursal_destino')
        paquetes_ids = request.form.getlist('paquetes_ids')

        if not idsucursal_destino:
            flash('Error: No se ha seleccionado la sucursal de destino', 'danger')
            return redirect(url_for('salidatransporte'))

        if not paquetes_ids:
            flash('Error: No se han seleccionado paquetes para transportar', 'danger')
            return redirect(url_for('salidatransporte'))

        try:
            # Crear un nuevo objeto Transporte
            nuevo_transporte = Transporte(
                numerotransporte=generarID(100, 1000),
                fechahorasalida=dt.now(),
                fechahorallegada=None,  # Se establecerá cuando el transporte llegue
                idsucursal=idsucursal_destino
            )

            db.session.add(nuevo_transporte)
            db.session.flush()  # Flush para generar el ID del transporte

            # Actualizar cada paquete con el nuevo ID de transporte
            for paquete_id in paquetes_ids:
                paquete = Paquete.query.get(paquete_id)
                if paquete:
                    paquete.idtransporte = nuevo_transporte.id
                else:
                    flash(f'Error: No se encontró el paquete con ID {paquete_id}', 'danger')
                    return redirect(url_for('salidatransporte'))

            db.session.commit()
            flash('Transporte registrado exitosamente', 'success')
        except Exception as e:
            db.session.rollback()
            flash(f'Error registrando transporte: {str(e)}', 'danger')

        return redirect(url_for('index'))

    # Para solicitudes GET
    sucursales = Sucursal.query.order_by(Sucursal.numero).all()
    idsucursal = session.get('idsucursal')

    if not idsucursal:
        flash('Error: No se ha seleccionado la sucursal', 'danger')
        return redirect(url_for('select_sucursal'))

    paquetes = Paquete.query.filter_by(entregado=False, idrepartidor=0, idsucursal=idsucursal).all()

    return render_template('salidatransporte.html', sucursales=sucursales, paquetes=paquetes)

# Ruta para registrar la llegada de un transporte
@app.route('/llegadatransporte', methods=['GET', 'POST'])
def llegadatransporte():
    idsucursal = session.get('idsucursal')

    if not idsucursal:
        flash('Error: No se ha seleccionado la sucursal', 'danger')
        return redirect(url_for('select_sucursal'))

    if request.method == 'POST':
        idtransporte = request.form.get('idtransporte')

        if not idtransporte:
            flash('Error: No se ha seleccionado ningún transporte', 'danger')
            return redirect(url_for('llegadatransporte'))

        # Recuperar el objeto transporte
        transporte = Transporte.query.get(idtransporte)
        if not transporte:
            flash('Error: Transporte no encontrado', 'danger')
            return redirect(url_for('llegadatransporte'))

        # Actualizar la hora de llegada
        transporte.fechahorallegada = dt.now()
        db.session.commit()
        flash('Llegada del transporte registrada exitosamente', 'success')
        return redirect(url_for('index'))

    # Para solicitudes GET, mostrar la lista de transportes
    transportes = Transporte.query.filter_by(idsucursal=idsucursal, fechahorallegada=None).all()

    return render_template('llegadatransporte.html', transportes=transportes)

# Ruta para asignar paquetes a repartidores
@app.route('/asignar_paquetes', methods=['GET', 'POST'])
def asignar_paquetes():
    idsucursal = session.get('idsucursal')

    if not idsucursal:
        flash('Error: No se ha seleccionado la sucursal', 'danger')
        return redirect(url_for('select_sucursal'))

    if request.method == 'POST':
        idrepartidor = request.form.get('idrepartidor')
        paquete_ids = request.form.getlist('paquete_ids')

        if not idrepartidor or not paquete_ids:
            flash('Error: Debe seleccionar un repartidor y al menos un paquete', 'danger')
            return redirect(url_for('asignar_paquetes'))

        for paquete_id in paquete_ids:
            paquete = Paquete.query.get(paquete_id)
            if paquete:
                paquete.idrepartidor = idrepartidor

        db.session.commit()

        flash('Paquetes asignados exitosamente', 'success')
        return redirect(url_for('index'))

    # Para solicitudes GET, mostrar el formulario con repartidores y paquetes
    repartidores = Repartidor.query.filter_by(idsucursal=idsucursal).all()
    paquetes = Paquete.query.filter_by(idsucursal=idsucursal, idrepartidor=0, entregado=False).all()

    return render_template('asignar_paquetes.html', repartidores=repartidores, paquetes=paquetes)

# Ruta para iniciar sesión como repartidor
@app.route('/repartidor_login', methods=['GET', 'POST'])
def repartidor_login():
    if request.method == 'POST':
        repartidor_id = request.form.get('repartidor_id')
        dni = request.form.get('dni')

        # Verificar las credenciales
        repartidor = Repartidor.query.filter_by(id=repartidor_id, dni=dni).first()

        if repartidor:
            session['repartidor_id'] = repartidor.id
            session['repartidor_nombre'] = repartidor.nombre
            flash('Inicio de sesión exitoso', 'success')
            return redirect(url_for('repartidor'))
        else:
            flash('Error: Datos incorrectos', 'danger')
            return redirect(url_for('repartidor_login'))

    return render_template('repartidor_login.html')

# Ruta para ingresar el número de envío
@app.route('/ingresar_nro_envio', methods=['GET', 'POST'])
def ingresar_nro_envio():
    if 'repartidor_id' not in session:
        flash('Error: Debe iniciar sesión primero', 'danger')
        return redirect(url_for('repartidor_login'))

    if request.method == 'POST':
        numeroenvio = request.form.get('numeroenvio')
        repartidor_id = session['repartidor_id']

        # Verificar si el paquete existe
        paquete = Paquete.query.filter_by(numeroenvio=numeroenvio).first()
        if not paquete:
            flash('Error: Paquete no encontrado', 'danger')
            return render_template('ingresar_nro_envio.html')

        # Verificar si el paquete está asignado al repartidor
        paquete_asignado = Paquete.query.filter_by(numeroenvio=numeroenvio, idrepartidor=repartidor_id).first()
        if not paquete_asignado:
            flash('Error: Paquete no asignado a este repartidor', 'danger')
            return render_template('ingresar_nro_envio.html')

        # Verificar si el paquete no ha sido entregado
        paquete_no_entregado = Paquete.query.filter_by(numeroenvio=numeroenvio, idrepartidor=repartidor_id, entregado=0).first()
        if not paquete_no_entregado:
            flash('Error: Paquete ya entregado', 'danger')
            return render_template('ingresar_nro_envio.html')

        # Si todas las condiciones se cumplen, redirigir a la página de manipular_paquete
        return redirect(url_for('manipular_paquete', paquete_id=paquete_no_entregado.id))

    return render_template('ingresar_nro_envio.html')

# Ruta para manipular un paquete
@app.route('/manipular_paquete/<int:paquete_id>', methods=['GET', 'POST'])
def manipular_paquete(paquete_id):
    if 'repartidor_id' not in session:
        flash('Error: Debe iniciar sesión primero', 'danger')
        return redirect(url_for('repartidor_login'))

    repartidor_id = session['repartidor_id']
    paquete = Paquete.query.get(paquete_id)

    if not paquete or paquete.idrepartidor != repartidor_id or paquete.entregado:
        flash('Error: Paquete no encontrado o ya entregado', 'danger')
        return redirect(url_for('repartidor'))

    if request.method == 'POST':
        entregado = request.form.get('entregado') == 'true'
        observaciones = request.form.get('observaciones')
        if entregado:
            paquete.entregado = True
            paquete.observaciones = f"Entregado a {observaciones}"
        else:
            paquete.observaciones = f"No entregado: {observaciones}"

        db.session.commit()
        flash('Paquete actualizado exitosamente', 'success')
        return redirect(url_for('repartidor'))

    return render_template('manipular_paquete.html', paquete=paquete)

if __name__ == '__main__':
    app.run(debug=True)
