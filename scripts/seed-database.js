const { MongoClient } = require("mongodb")
const bcrypt = require("bcryptjs")

const MONGODB_URI = process.env.MONGODB_URI || "mongodb://localhost:27017/inventario_medicamentos"

async function seedDatabase() {
  const client = new MongoClient(MONGODB_URI)

  try {
    console.log("🚀 Conectando a MongoDB...")
    await client.connect()
    console.log("✅ Conectado a MongoDB")

    const db = client.db()

    // Crear usuario administrador
    const usersCollection = db.collection("users")
    const existingAdmin = await usersCollection.findOne({ email: "admin@empresa.com" })

    if (!existingAdmin) {
      const hashedPassword = await bcrypt.hash("admin123", 12)

      const adminUser = {
        email: "admin@empresa.com",
        fullName: "Administrador Sistema",
        employeeId: "ADMIN001",
        area: "Gestión Humana",
        position: "Administrador Sistema",
        isAdmin: true,
        isActive: true,
        hashedPassword,
        createdAt: new Date(),
        updatedAt: new Date(),
      }

      await usersCollection.insertOne(adminUser)
      console.log("✅ Usuario administrador creado")
      console.log("   📧 Email: admin@empresa.com")
      console.log("   🔐 Password: admin123")
    } else {
      console.log("⚠️  Usuario administrador ya existe")
    }

    // Crear items de ejemplo
    const itemsCollection = db.collection("items")
    const items = [
      {
        name: "Camisa Polo Azul",
        description: "Camisa polo azul marino talla M",
        code: "UNI-POLO-M",
        category: "Uniformes",
        unitOfMeasure: "unidad",
        minimumStock: 10,
        currentStock: 50,
        unitPrice: 25000,
        isActive: true,
        createdAt: new Date(),
        updatedAt: new Date(),
      },
      {
        name: "Acetaminofén 500mg",
        description: "Acetaminofén tabletas 500mg",
        code: "MED-ACET-500",
        category: "Medicamentos",
        unitOfMeasure: "tableta",
        minimumStock: 50,
        currentStock: 200,
        unitPrice: 150,
        isActive: true,
        createdAt: new Date(),
        updatedAt: new Date(),
      },
      {
        name: "Guantes de Nitrilo",
        description: "Guantes de nitrilo desechables talla M",
        code: "EPP-GUAN-M",
        category: "EPP",
        unitOfMeasure: "par",
        minimumStock: 100,
        currentStock: 500,
        unitPrice: 800,
        isActive: true,
        createdAt: new Date(),
        updatedAt: new Date(),
      },
    ]

    for (const itemData of items) {
      const existingItem = await itemsCollection.findOne({ code: itemData.code })
      if (!existingItem) {
        await itemsCollection.insertOne(itemData)
        console.log(`✅ Item creado: ${itemData.name}`)
      }
    }

    console.log("\n🎉 ¡Base de datos inicializada correctamente!")
    console.log("\n📋 Próximos pasos:")
    console.log("   1. npm run start:dev")
    console.log("   2. Abrir http://localhost:4000/api/docs")
  } catch (error) {
    console.error("❌ Error inicializando base de datos:", error)
  } finally {
    await client.close()
    process.exit(0)
  }
}

seedDatabase()
