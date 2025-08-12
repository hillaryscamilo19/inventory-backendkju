# Sistema de Inventario - Backend Next.js

Backend completo para el sistema de control de medicamentos y uniformes usando Next.js 14 y MongoDB.

## 🚀 Instalación

### 1. Instalar dependencias
\`\`\`bash
npm install
\`\`\`

### 2. Configurar MongoDB
- Instalar MongoDB localmente o usar MongoDB Atlas
- Crear base de datos: `inventario_medicamentos`

### 3. Configurar variables de entorno
Crear archivo `.env.local`:
\`\`\`env
MONGODB_URI=mongodb://localhost:27017/inventario_medicamentos
JWT_SECRET=tu-clave-secreta-super-segura
\`\`\`

### 4. Inicializar base de datos
\`\`\`bash
npx ts-node scripts/init-db.ts
\`\`\`

### 5. Ejecutar servidor
\`\`\`bash
npm run dev
\`\`\`

## 📚 API Endpoints

### Autenticación
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Usuario actual

### Usuarios
- `GET /api/users` - Listar usuarios (Admin)
- `POST /api/users` - Crear usuario (Admin)

### Categorías
- `GET /api/categories` - Listar categorías
- `POST /api/categories` - Crear categoría (Admin)

### Items
- `GET /api/items` - Listar items
- `POST /api/items` - Crear item (Admin)

### Transacciones
- `GET /api/transactions` - Listar transacciones
- `POST /api/transactions` - Crear transacción

### Dashboard
- `GET /api/dashboard` - Estadísticas (Admin)

## 🔐 Credenciales por defecto

- **Email**: admin@empresa.com
- **Password**: admin123

## 🧪 Pruebas

### Login
\`\`\`bash
curl -X POST http://localhost:3000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "admin@empresa.com", "password": "admin123"}'
\`\`\`

### Crear usuario
\`\`\`bash
curl -X POST http://localhost:3000/api/users \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "email": "nuevo@empresa.com",
    "fullName": "Nuevo Usuario",
    "employeeId": "EMP001",
    "area": "Contabilidad",
    "position": "Contador",
    "password": "password123"
  }'
\`\`\`

## 🏗️ Estructura del proyecto

\`\`\`
├── app/
│   └── api/
│       ├── auth/
│       ├── users/
│       ├── categories/
│       ├── items/
│       ├── transactions/
│       └── dashboard/
├── lib/
│   ├── mongodb.ts
│   └── auth.ts
├── models/
│   ├── User.ts
│   ├── Category.ts
│   ├── Item.ts
│   └── Transaction.ts
└── scripts/
    └── init-db.ts
\`\`\`

## ✨ Características

- ✅ Autenticación JWT
- ✅ Base de datos MongoDB
- ✅ Modelos con Mongoose
- ✅ Transacciones atómicas
- ✅ Paginación
- ✅ Validaciones
- ✅ Control de stock
- ✅ Dashboard con estadísticas
- ✅ TypeScript completo
