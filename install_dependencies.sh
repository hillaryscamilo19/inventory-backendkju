#!/bin/bash
echo "🚀 Instalando dependencias del sistema..."
echo

echo "✅ Activando entorno virtual..."
source venv/bin/activate

echo "✅ Actualizando pip..."
python -m pip install --upgrade pip

echo "✅ Instalando psycopg2-binary..."
pip install psycopg2-binary==2.9.9

echo "✅ Instalando todas las dependencias..."
pip install -r requirements.txt

echo
echo "🎉 ¡Instalación completada!"
echo
echo "Para ejecutar el servidor:"
echo "  python run.py"
echo
echo "Para inicializar la base de datos:"
echo "  python scripts/init_database.py"
echo
