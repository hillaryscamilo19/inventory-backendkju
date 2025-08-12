import { type NextRequest, NextResponse } from "next/server"
import { getCurrentUser } from "@/lib/auth"
import connectDB from "@/lib/mongodb"
import Item from "@/models/Item"

export async function GET(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)
    if (!currentUser) {
      return NextResponse.json({ error: "No autorizado" }, { status: 401 })
    }

    await connectDB()

    const { searchParams } = new URL(request.url)
    const category = searchParams.get("category")
    const lowStock = searchParams.get("lowStock") === "true"

    const query: any = { isActive: true }

    if (category) {
      query.category = category
    }

    if (lowStock) {
      query.$expr = { $lte: ["$currentStock", "$minimumStock"] }
    }

    const items = await Item.find(query).sort({ name: 1 })

    return NextResponse.json({ items })
  } catch (error) {
    console.error("Error obteniendo items:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}

export async function POST(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)
    if (!currentUser || !currentUser.isAdmin) {
      return NextResponse.json({ error: "No autorizado" }, { status: 403 })
    }

    const { name, description, code, category, unitOfMeasure, minimumStock, currentStock, unitPrice } =
      await request.json()

    if (!name || !code || !category || !unitOfMeasure) {
      return NextResponse.json({ error: "Campos requeridos: name, code, category, unitOfMeasure" }, { status: 400 })
    }

    await connectDB()

    const existingItem = await Item.findOne({ code })
    if (existingItem) {
      return NextResponse.json({ error: "El código del item ya existe" }, { status: 400 })
    }

    const newItem = new Item({
      name,
      description,
      code: code.toUpperCase(),
      category,
      unitOfMeasure,
      minimumStock: minimumStock || 0,
      currentStock: currentStock || 0,
      unitPrice: unitPrice || 0,
    })

    await newItem.save()

    return NextResponse.json({ message: "Item creado exitosamente", item: newItem }, { status: 201 })
  } catch (error) {
    console.error("Error creando item:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}
