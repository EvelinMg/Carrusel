const express = require('express');
const path = require('path');
const os = require('os');

const app = express();
const PORT = 8000;

// Servir archivos estáticos
app.use(express.static(__dirname));

// Ruta principal
app.get('/', (req, res) => {
    res.sendFile(path.join(__dirname, 'index.html'));
});

// Obtener IP local
function getLocalIP() {
    const interfaces = os.networkInterfaces();
    for (const name of Object.keys(interfaces)) {
        for (const iface of interfaces[name]) {
            if (iface.family === 'IPv4' && !iface.internal) {
                return iface.address;
            }
        }
    }
    return '127.0.0.1';
}

// Iniciar servidor
app.listen(PORT, () => {
    const localIP = getLocalIP();
    
    console.log('='.repeat(60));
    console.log('🚀 SERVIDOR INICIADO');
    console.log('='.repeat(60));
    console.log(`📱 Para acceder desde tu celular:`);
    console.log(`   http://${localIP}:${PORT}`);
    console.log('='.repeat(60));
    console.log(`💻 Para acceder desde tu computadora:`);
    console.log(`   http://localhost:${PORT}`);
    console.log('='.repeat(60));
    console.log('📋 INSTRUCCIONES:');
    console.log('1. Asegúrate de que tu celular y computadora estén en la misma red WiFi');
    console.log('2. Abre el navegador en tu celular');
    console.log(`3. Ve a: http://${localIP}:${PORT}`);
    console.log('4. ¡Disfruta tu carrusel móvil!');
    console.log('='.repeat(60));
    console.log('⏹️  Presiona Ctrl+C para detener el servidor');
    console.log('='.repeat(60));
});
