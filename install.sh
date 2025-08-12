#!/bin/bash
echo "🚀 Instalación rápida del sistema de inventario"
echo

echo "📦 Instalando dependencias..."
npm install

echo
echo "📁 Verificando estructura..."
node scripts/check-setup.js

echo
echo "🧪 Probando conexión MongoDB..."
npm run test-db

echo
echo "🗄️ Inicializando base de datos..."
npm run init-db

echo
echo "🎉 ¡Instalación completada!"
echo
echo "Para ejecutar el servidor:"
echo "  npm run dev"
