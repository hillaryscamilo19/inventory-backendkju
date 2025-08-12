import { Prop, Schema, SchemaFactory } from "@nestjs/mongoose"
import { type Document, Types } from "mongoose"

export type TransactionDocument = Transaction & Document

@Schema({ timestamps: true })
export class Transaction {
  @Prop({ type: Types.ObjectId, ref: "User", required: true })
  userId: Types.ObjectId

  @Prop({ type: Types.ObjectId, ref: "Item", required: true })
  itemId: Types.ObjectId

  @Prop({ required: true, min: 1 })
  quantity: number

  @Prop({ required: true, enum: ["ENTREGA", "DEVOLUCION"] })
  transactionType: string

  @Prop()
  notes: string

  @Prop({ default: Date.now })
  transactionDate: Date
}

export const TransactionSchema = SchemaFactory.createForClass(Transaction)

// Índices
TransactionSchema.index({ userId: 1 })
TransactionSchema.index({ itemId: 1 })
TransactionSchema.index({ transactionDate: -1 })
