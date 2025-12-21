async function cargarEquipos() {
    const res = await fetch('/equipos');
    const equipos = await res.json();
    const div = document.getElementById('lista-equipos');
    
    div.innerHTML = equipos.map(e => `
        <div class="equipo-card">
            <b>${e.nombre}</b>
            <span>Ciudad: ${e.ciudad}</span><br>
            <small>Ataque: ${e.nivelAtaque} | Defensa: ${e.nivelDefensa}</small>
        </div>
    `).join('');
}

async function registrarEquipo() {
    const data = {
        nombre: document.getElementById('nombre').value,
        ciudad: document.getElementById('ciudad').value,
        nivelAtaque: document.getElementById('ataque').value,
        nivelDefensa: document.getElementById('defensa').value
    };

    await fetch('/equipos', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify(data)
    });
    cargarEquipos();
}

cargarEquipos();