import { IsString, IsNotEmpty, IsEnum, IsNumber, IsOptional, Min } from "class-validator"
import { ApiProperty } from "@nestjs/swagger"

export class CreateTransactionDto {
  @ApiProperty({ example: "507f1f77bcf86cd799439011" })
  @IsString()
  @IsNotEmpty()
  itemId: string

  @ApiProperty({ example: 2 })
  @IsNumber()
  @Min(1)
  quantity: number

  @ApiProperty({ example: "ENTREGA", enum: ["ENTREGA", "DEVOLUCION"] })
  @IsEnum(["ENTREGA", "DEVOLUCION"])
  transactionType: string

  @ApiProperty({ example: "Entrega para nuevo empleado", required: false })
  @IsString()
  @IsOptional()
  notes?: string
}
