import { IsEmail, IsString, IsNotEmpty, MinLength, IsOptional, IsBoolean } from "class-validator"
import { ApiProperty } from "@nestjs/swagger"

export class CreateUserDto {
  @ApiProperty({ example: "juan.perez@empresa.com" })
  @IsEmail()
  email: string

  @ApiProperty({ example: "Juan Pérez García" })
  @IsString()
  @IsNotEmpty()
  fullName: string

  @ApiProperty({ example: "EMP001" })
  @IsString()
  @IsNotEmpty()
  employeeId: string

  @ApiProperty({ example: "Gestión Humana" })
  @IsString()
  @IsNotEmpty()
  area: string

  @ApiProperty({ example: "Analista de Personal" })
  @IsString()
  @IsNotEmpty()
  position: string

  @ApiProperty({ example: "password123" })
  @IsString()
  @MinLength(6)
  password: string

  @ApiProperty({ example: false, default: false })
  @IsBoolean()
  @IsOptional()
  isAdmin?: boolean
}
