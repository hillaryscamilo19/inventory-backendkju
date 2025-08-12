import mongoose, { type Document, Schema } from "mongoose"

export interface IItem extends Document {
  name: string
  description?: string
  code: string
  category: string
  unitOfMeasure: string
  minimumStock: number
  currentStock: number
  unitPrice: number
  isActive: boolean
  createdAt: Date
  updatedAt: Date
}

const ItemSchema = new Schema<IItem>(
  {
    name: {
      type: String,
      required: true,
      trim: true,
    },
    description: {
      type: String,
      trim: true,
    },
    code: {
      type: String,
      required: true,
      unique: true,
      uppercase: true,
      trim: true,
    },
    category: {
      type: String,
      required: true,
      enum: ["Uniformes", "Medicamentos", "EPP"],
    },
    unitOfMeasure: {
      type: String,
      required: true,
      trim: true,
    },
    minimumStock: {
      type: Number,
      default: 0,
      min: 0,
    },
    currentStock: {
      type: Number,
      default: 0,
      min: 0,
    },
    unitPrice: {
      type: Number,
      default: 0,
      min: 0,
    },
    isActive: {
      type: Boolean,
      default: true,
    },
  },
  {
    timestamps: true,
  },
)

ItemSchema.index({ code: 1 })
ItemSchema.index({ category: 1 })
ItemSchema.index({ name: 1 })

export default mongoose.models.Item || mongoose.model<IItem>("Item", ItemSchema)
