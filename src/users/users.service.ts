import { Injectable, BadRequestException, NotFoundException } from "@nestjs/common"
import type { Model } from "mongoose"
import * as bcrypt from "bcryptjs"
import type { UserDocument } from "../schemas/user.schema"
import type { CreateUserDto } from "./dto/create-user.dto"

@Injectable()
export class UsersService {
  private userModel: Model<UserDocument>

  constructor(userModel: Model<UserDocument>) {
    this.userModel = userModel
  }

  async create(createUserDto: CreateUserDto): Promise<UserDocument> {
    // Verificar si el email ya existe
    const existingUser = await this.userModel.findOne({ email: createUserDto.email })
    if (existingUser) {
      throw new BadRequestException("El email ya está registrado")
    }

    // Verificar si el employeeId ya existe
    const existingEmployee = await this.userModel.findOne({ employeeId: createUserDto.employeeId })
    if (existingEmployee) {
      throw new BadRequestException("El ID de empleado ya existe")
    }

    // Hash de la contraseña
    const hashedPassword = await bcrypt.hash(createUserDto.password, 12)

    const createdUser = new this.userModel({
      ...createUserDto,
      hashedPassword,
    })

    return createdUser.save()
  }

  async findAll(): Promise<UserDocument[]> {
    return this.userModel.find({ isActive: true }).select("-hashedPassword")
  }

  async findOne(id: string): Promise<UserDocument> {
    const user = await this.userModel.findById(id).select("-hashedPassword")
    if (!user) {
      throw new NotFoundException("Usuario no encontrado")
    }
    return user
  }
}
