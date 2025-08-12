const fs = require("fs")
const path = require("path")

console.log("🔍 Verificando configuración del proyecto...")

// Verificar archivos necesarios
const requiredFiles = ["package.json", ".env.local", "scripts/init-db.js", "scripts/test-connection.js"]

const requiredDirs = ["lib", "models", "app/api", "scripts"]

let allGood = true

// Verificar archivos
requiredFiles.forEach((file) => {
  if (fs.existsSync(file)) {
    console.log(`✅ ${file}`)
  } else {
    console.log(`❌ ${file} - FALTANTE`)
    allGood = false
  }
})

// Verificar directorios
requiredDirs.forEach((dir) => {
  if (fs.existsSync(dir)) {
    console.log(`✅ ${dir}/`)
  } else {
    console.log(`❌ ${dir}/ - FALTANTE`)
    allGood = false
  }
})

// Verificar package.json
try {
  const packageJson = JSON.parse(fs.readFileSync("package.json", "utf8"))
  const requiredScripts = ["dev", "init-db", "test-db"]

  requiredScripts.forEach((script) => {
    if (packageJson.scripts && packageJson.scripts[script]) {
      console.log(`✅ Script: ${script}`)
    } else {
      console.log(`❌ Script: ${script} - FALTANTE`)
      allGood = false
    }
  })

  // Verificar dependencias importantes
  const requiredDeps = ["mongodb", "bcryptjs", "jsonwebtoken", "mongoose"]
  requiredDeps.forEach((dep) => {
    if (packageJson.dependencies && packageJson.dependencies[dep]) {
      console.log(`✅ Dependencia: ${dep}`)
    } else {
      console.log(`❌ Dependencia: ${dep} - FALTANTE`)
      allGood = false
    }
  })
} catch (error) {
  console.log("❌ Error leyendo package.json")
  allGood = false
}

if (allGood) {
  console.log("\n🎉 ¡Todo está configurado correctamente!")
  console.log("\n📋 Comandos disponibles:")
  console.log("   npm run test-db    # Probar MongoDB")
  console.log("   npm run init-db    # Inicializar BD")
  console.log("   npm run dev        # Ejecutar servidor")
} else {
  console.log("\n⚠️  Hay problemas en la configuración")
  console.log("💡 Ejecuta: node scripts/setup.js")
}
