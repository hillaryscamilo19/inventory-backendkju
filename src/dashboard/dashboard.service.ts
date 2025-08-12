import { Injectable } from "@nestjs/common"
import type { Model } from "mongoose"
import type { UserDocument } from "../schemas/user.schema"
import type { ItemDocument } from "../schemas/item.schema"
import type { TransactionDocument } from "../schemas/transaction.schema"

@Injectable()
export class DashboardService {
  private userModel: Model<UserDocument>
  private itemModel: Model<ItemDocument>
  private transactionModel: Model<TransactionDocument>

  constructor(
    userModel: Model<UserDocument>,
    itemModel: Model<ItemDocument>,
    transactionModel: Model<TransactionDocument>,
  ) {
    this.userModel = userModel
    this.itemModel = itemModel
    this.transactionModel = transactionModel
  }

  async getStats() {
    const [totalUsers, totalItems, lowStockItems, totalTransactions] = await Promise.all([
      this.userModel.countDocuments({ isActive: true }),
      this.itemModel.countDocuments({ isActive: true }),
      this.itemModel.countDocuments({
        isActive: true,
        $expr: { $lte: ["$currentStock", "$minimumStock"] },
      }),
      this.transactionModel.countDocuments(),
    ])

    const itemsByCategory = await this.itemModel.aggregate([
      { $match: { isActive: true } },
      { $group: { _id: "$category", count: { $sum: 1 } } },
    ])

    const recentTransactions = await this.transactionModel
      .find()
      .populate("userId", "fullName area")
      .populate("itemId", "name code")
      .sort({ transactionDate: -1 })
      .limit(10)

    return {
      stats: {
        totalUsers,
        totalItems,
        lowStockItems,
        totalTransactions,
      },
      itemsByCategory,
      recentTransactions,
    }
  }
}
