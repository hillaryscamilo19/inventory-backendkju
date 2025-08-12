import mongoose, { type Document, Schema } from "mongoose"

export interface ITransaction extends Document {
  userId: mongoose.Types.ObjectId
  itemId: mongoose.Types.ObjectId
  quantity: number
  transactionType: "ENTREGA" | "DEVOLUCION"
  notes?: string
  transactionDate: Date
  createdAt: Date
}

const TransactionSchema = new Schema<ITransaction>(
  {
    userId: {
      type: Schema.Types.ObjectId,
      ref: "User",
      required: true,
    },
    itemId: {
      type: Schema.Types.ObjectId,
      ref: "Item",
      required: true,
    },
    quantity: {
      type: Number,
      required: true,
      min: 1,
    },
    transactionType: {
      type: String,
      required: true,
      enum: ["ENTREGA", "DEVOLUCION"],
    },
    notes: {
      type: String,
      trim: true,
    },
    transactionDate: {
      type: Date,
      default: Date.now,
    },
  },
  {
    timestamps: true,
  },
)

TransactionSchema.index({ userId: 1 })
TransactionSchema.index({ itemId: 1 })
TransactionSchema.index({ transactionDate: -1 })

export default mongoose.models.Transaction || mongoose.model<ITransaction>("Transaction", TransactionSchema)
