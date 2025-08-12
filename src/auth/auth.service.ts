import { Injectable, UnauthorizedException } from "@nestjs/common"
import type { JwtService } from "@nestjs/jwt"
import type { Model } from "mongoose"
import * as bcrypt from "bcryptjs"
import type { UserDocument } from "../schemas/user.schema"
import type { LoginDto } from "./dto/login.dto"

@Injectable()
export class AuthService {
  private userModel: Model<UserDocument>
  private jwtService: JwtService

  constructor(userModel: Model<UserDocument>, jwtService: JwtService) {
    this.userModel = userModel
    this.jwtService = jwtService
  }

  async validateUser(email: string, password: string): Promise<any> {
    const user = await this.userModel.findOne({ email, isActive: true })
    if (!user) {
      return null
    }

    const isPasswordValid = await bcrypt.compare(password, user.hashedPassword)
    if (!isPasswordValid) {
      return null
    }

    const { hashedPassword, ...result } = user.toObject()
    return result
  }

  async login(loginDto: LoginDto) {
    const user = await this.validateUser(loginDto.email, loginDto.password)
    if (!user) {
      throw new UnauthorizedException("Credenciales inválidas")
    }

    const payload = { email: user.email, sub: user._id }
    return {
      access_token: this.jwtService.sign(payload),
      user: {
        id: user._id,
        email: user.email,
        fullName: user.fullName,
        employeeId: user.employeeId,
        area: user.area,
        position: user.position,
        isAdmin: user.isAdmin,
      },
    }
  }

  async findUserById(id: string): Promise<UserDocument> {
    return this.userModel.findById(id).select("-hashedPassword")
  }
}
