@echo off
echo 🚀 Instalacion rapida del sistema de inventario
echo.

echo 📦 Instalando dependencias...
call npm install

echo.
echo 📁 Verificando estructura...
call node scripts/check-setup.js

echo.
echo 🧪 Probando conexion MongoDB...
call npm run test-db

echo.
echo 🗄️ Inicializando base de datos...
call npm run init-db

echo.
echo 🎉 ¡Instalacion completada!
echo.
echo Para ejecutar el servidor:
echo   npm run dev
echo.
pause
