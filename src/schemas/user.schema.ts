import { Prop, Schema, SchemaFactory } from "@nestjs/mongoose"
import type { Document } from "mongoose"

export type UserDocument = User & Document

@Schema({ timestamps: true })
export class User {
  @Prop({ required: true, unique: true, lowercase: true })
  email: string

  @Prop({ required: true })
  fullName: string

  @Prop({ required: true, unique: true })
  employeeId: string

  @Prop({ required: true })
  area: string

  @Prop({ required: true })
  position: string

  @Prop({ default: true })
  isActive: boolean

  @Prop({ default: false })
  isAdmin: boolean

  @Prop({ required: true })
  hashedPassword: string
}

export const UserSchema = SchemaFactory.createForClass(User)

// Índices
UserSchema.index({ email: 1 })
UserSchema.index({ employeeId: 1 })
