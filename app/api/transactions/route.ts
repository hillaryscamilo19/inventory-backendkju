import { type NextRequest, NextResponse } from "next/server"
import { getCurrentUser } from "@/lib/auth"
import connectDB from "@/lib/mongodb"
import Transaction from "@/models/Transaction"
import Item from "@/models/Item"
import mongoose from "mongoose"

export async function GET(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)
    if (!currentUser) {
      return NextResponse.json({ error: "No autorizado" }, { status: 401 })
    }

    await connectDB()

    const query: any = {}
    if (!currentUser.isAdmin) {
      query.userId = currentUser._id
    }

    const transactions = await Transaction.find(query)
      .populate("userId", "fullName email employeeId area")
      .populate("itemId", "name code category")
      .sort({ transactionDate: -1 })
      .limit(50)

    return NextResponse.json({ transactions })
  } catch (error) {
    console.error("Error obteniendo transacciones:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}

export async function POST(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)
    if (!currentUser) {
      return NextResponse.json({ error: "No autorizado" }, { status: 401 })
    }

    const { itemId, quantity, transactionType, notes } = await request.json()

    if (!itemId || !quantity || !transactionType) {
      return NextResponse.json({ error: "Campos requeridos: itemId, quantity, transactionType" }, { status: 400 })
    }

    await connectDB()

    const session = await mongoose.startSession()

    try {
      await session.withTransaction(async () => {
        const item = await Item.findById(itemId).session(session)
        if (!item || !item.isActive) {
          throw new Error("Item no encontrado")
        }

        if (transactionType === "ENTREGA" && item.currentStock < quantity) {
          throw new Error(`Stock insuficiente. Disponible: ${item.currentStock}`)
        }

        const newTransaction = new Transaction({
          userId: currentUser._id,
          itemId,
          quantity,
          transactionType,
          notes,
        })

        await newTransaction.save({ session })

        if (transactionType === "ENTREGA") {
          item.currentStock -= quantity
        } else {
          item.currentStock += quantity
        }

        await item.save({ session })
      })

      return NextResponse.json({ message: "Transacción creada exitosamente" }, { status: 201 })
    } finally {
      await session.endSession()
    }
  } catch (error) {
    console.error("Error creando transacción:", error)
    return NextResponse.json(
      { error: error instanceof Error ? error.message : "Error interno del servidor" },
      { status: 500 },
    )
  }
}
