const { MongoClient } = require("mongodb")

const MONGODB_URI = process.env.MONGODB_URI || "mongodb://localhost:27017/inventario_medicamentos"

async function testConnection() {
  const client = new MongoClient(MONGODB_URI)

  try {
    console.log("🧪 Probando conexión a MongoDB...")
    console.log(`📍 URI: ${MONGODB_URI}`)

    await client.connect()
    console.log("✅ Conexión exitosa a MongoDB")

    const db = client.db()
    const collections = await db.listCollections().toArray()

    console.log(`📊 Base de datos: ${db.databaseName}`)
    console.log(`📁 Colecciones encontradas: ${collections.length}`)

    collections.forEach((col) => {
      console.log(`   - ${col.name}`)
    })
  } catch (error) {
    console.error("❌ Error conectando a MongoDB:", error.message)
    console.log("\n💡 Posibles soluciones:")
    console.log("   1. Verificar que MongoDB esté ejecutándose")
    console.log("   2. Verificar la URI de conexión")
    console.log("   3. Instalar MongoDB: https://www.mongodb.com/try/download/community")
  } finally {
    await client.close()
  }
}

testConnection()
