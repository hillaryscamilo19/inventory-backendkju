const { execSync } = require("child_process")
const fs = require("fs")
const path = require("path")

console.log("🚀 Configurando proyecto de inventario...")

// Verificar que estamos en el directorio correcto
const packageJsonPath = path.join(process.cwd(), "package.json")
if (!fs.existsSync(packageJsonPath)) {
  console.error("❌ No se encuentra package.json. Asegúrate de estar en el directorio del proyecto.")
  process.exit(1)
}

// Verificar estructura de directorios
const directories = ["scripts", "lib", "models", "app/api"]

directories.forEach((dir) => {
  const dirPath = path.join(process.cwd(), dir)
  if (!fs.existsSync(dirPath)) {
    fs.mkdirSync(dirPath, { recursive: true })
    console.log(`📁 Directorio creado: ${dir}`)
  }
})

// Verificar archivo .env.local
const envPath = path.join(process.cwd(), ".env.local")
if (!fs.existsSync(envPath)) {
  const envContent = `# MongoDB
MONGODB_URI=mongodb://localhost:27017/inventario_medicamentos

# JWT Secret
JWT_SECRET=tu-clave-secreta-super-segura-para-jwt-tokens-2024

# Next.js
NEXTAUTH_SECRET=nextauth-secret-key
NEXTAUTH_URL=http://localhost:3000
`
  fs.writeFileSync(envPath, envContent)
  console.log("✅ Archivo .env.local creado")
}

console.log("\n📦 Instalando dependencias...")
try {
  execSync("npm install", { stdio: "inherit" })
  console.log("✅ Dependencias instaladas")
} catch (error) {
  console.error("❌ Error instalando dependencias:", error.message)
  process.exit(1)
}

console.log("\n🎉 ¡Configuración completada!")
console.log("\n📋 Próximos pasos:")
console.log("   1. npm run test-db    # Probar conexión MongoDB")
console.log("   2. npm run init-db    # Inicializar base de datos")
console.log("   3. npm run dev        # Ejecutar servidor")
