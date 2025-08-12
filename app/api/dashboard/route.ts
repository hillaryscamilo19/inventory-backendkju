import { type NextRequest, NextResponse } from "next/server"
import { getCurrentUser } from "@/lib/auth"
import connectDB from "@/lib/mongodb"
import User from "@/models/User"
import Item from "@/models/Item"
import Transaction from "@/models/Transaction"

export async function GET(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)
    if (!currentUser || !currentUser.isAdmin) {
      return NextResponse.json({ error: "No autorizado" }, { status: 403 })
    }

    await connectDB()

    const [totalUsers, totalItems, lowStockItems, totalTransactions] = await Promise.all([
      User.countDocuments({ isActive: true }),
      Item.countDocuments({ isActive: true }),
      Item.countDocuments({
        isActive: true,
        $expr: { $lte: ["$currentStock", "$minimumStock"] },
      }),
      Transaction.countDocuments(),
    ])

    const itemsByCategory = await Item.aggregate([
      { $match: { isActive: true } },
      { $group: { _id: "$category", count: { $sum: 1 } } },
    ])

    const recentTransactions = await Transaction.find()
      .populate("userId", "fullName area")
      .populate("itemId", "name code")
      .sort({ transactionDate: -1 })
      .limit(10)

    return NextResponse.json({
      stats: {
        totalUsers,
        totalItems,
        lowStockItems,
        totalTransactions,
      },
      itemsByCategory,
      recentTransactions,
    })
  } catch (error) {
    console.error("Error obteniendo dashboard:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}
