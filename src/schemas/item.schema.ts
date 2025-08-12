import { Prop, Schema, SchemaFactory } from "@nestjs/mongoose"
import type { Document } from "mongoose"

export type ItemDocument = Item & Document

@Schema({ timestamps: true })
export class Item {
  @Prop({ required: true })
  name: string

  @Prop()
  description: string

  @Prop({ required: true, unique: true, uppercase: true })
  code: string

  @Prop({ required: true, enum: ["Uniformes", "Medicamentos", "EPP"] })
  category: string

  @Prop({ required: true })
  unitOfMeasure: string

  @Prop({ default: 0, min: 0 })
  minimumStock: number

  @Prop({ default: 0, min: 0 })
  currentStock: number

  @Prop({ default: 0, min: 0 })
  unitPrice: number

  @Prop({ default: true })
  isActive: boolean
}

export const ItemSchema = SchemaFactory.createForClass(Item)

// Índices
ItemSchema.index({ code: 1 })
ItemSchema.index({ category: 1 })
ItemSchema.index({ name: 1 })
