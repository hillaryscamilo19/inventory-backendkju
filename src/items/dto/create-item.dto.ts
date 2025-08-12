import { IsString, IsNotEmpty, IsEnum, IsNumber, IsOptional, Min } from "class-validator"
import { ApiProperty } from "@nestjs/swagger"

export class CreateItemDto {
  @ApiProperty({ example: "Camisa Polo Azul" })
  @IsString()
  @IsNotEmpty()
  name: string

  @ApiProperty({ example: "Camisa polo azul marino talla M", required: false })
  @IsString()
  @IsOptional()
  description?: string

  @ApiProperty({ example: "UNI-POLO-M" })
  @IsString()
  @IsNotEmpty()
  code: string

  @ApiProperty({ example: "Uniformes", enum: ["Uniformes", "Medicamentos", "EPP"] })
  @IsEnum(["Uniformes", "Medicamentos", "EPP"])
  category: string

  @ApiProperty({ example: "unidad" })
  @IsString()
  @IsNotEmpty()
  unitOfMeasure: string

  @ApiProperty({ example: 10, default: 0 })
  @IsNumber()
  @Min(0)
  @IsOptional()
  minimumStock?: number

  @ApiProperty({ example: 50, default: 0 })
  @IsNumber()
  @Min(0)
  @IsOptional()
  currentStock?: number

  @ApiProperty({ example: 25000, default: 0 })
  @IsNumber()
  @Min(0)
  @IsOptional()
  unitPrice?: number
}
