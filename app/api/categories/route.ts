import { type NextRequest, NextResponse } from "next/server"
import { getCurrentUser } from "@/lib/auth"
import connectDB from "@/lib/mongodb"
import Category from "@/models/Category"

// GET - Obtener categorías
export async function GET(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)

    if (!currentUser) {
      return NextResponse.json({ error: "No autorizado" }, { status: 401 })
    }

    await connectDB()

    const categories = await Category.find({ isActive: true }).sort({ name: 1 })

    return NextResponse.json({ categories })
  } catch (error) {
    console.error("Error obteniendo categorías:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}

// POST - Crear categoría
export async function POST(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)

    if (!currentUser || !currentUser.isAdmin) {
      return NextResponse.json({ error: "No autorizado" }, { status: 403 })
    }

    const { name, description } = await request.json()

    if (!name) {
      return NextResponse.json({ error: "El nombre es requerido" }, { status: 400 })
    }

    await connectDB()

    // Verificar si la categoría ya existe
    const existingCategory = await Category.findOne({ name })
    if (existingCategory) {
      return NextResponse.json({ error: "La categoría ya existe" }, { status: 400 })
    }

    const newCategory = new Category({
      name,
      description,
    })

    await newCategory.save()

    return NextResponse.json(
      {
        message: "Categoría creada exitosamente",
        category: newCategory,
      },
      { status: 201 },
    )
  } catch (error) {
    console.error("Error creando categoría:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}
