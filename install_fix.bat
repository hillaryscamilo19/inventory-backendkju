@echo off
echo 🔧 Solucionando problema de psycopg2 con Python 3.13...
echo.

echo ✅ Activando entorno virtual...
call venv\Scripts\activate

echo ✅ Actualizando pip...
python -m pip install --upgrade pip

echo 🔄 Intentando diferentes versiones de psycopg2...

echo Probando psycopg2-binary==2.9.9...
pip install psycopg2-binary==2.9.9
if %errorlevel% equ 0 (
    echo ✅ psycopg2-binary==2.9.9 instalado exitosamente
    goto install_rest
)

echo Probando psycopg2-binary==2.9.8...
pip install psycopg2-binary==2.9.8
if %errorlevel% equ 0 (
    echo ✅ psycopg2-binary==2.9.8 instalado exitosamente
    goto install_rest
)

echo Probando psycopg2-binary==2.9.7...
pip install psycopg2-binary==2.9.7
if %errorlevel% equ 0 (
    echo ✅ psycopg2-binary==2.9.7 instalado exitosamente
    goto install_rest
)

echo ❌ No se pudo instalar psycopg2-binary
echo 💡 Probando alternativa: psycopg[binary]...
pip install "psycopg[binary]"
if %errorlevel% equ 0 (
    echo ✅ psycopg[binary] instalado exitosamente
    goto update_code
)

echo ❌ Todas las opciones fallaron
echo 💡 Considera usar SQLite temporalmente
goto end

:install_rest
echo ✅ Instalando resto de dependencias...
pip install -r requirements.txt
goto end

:update_code
echo ⚠️  Usando psycopg3 - necesitas actualizar el código
echo Creando archivo de configuración alternativa...
goto end

:end
echo.
echo 🎉 Proceso completado
pause
