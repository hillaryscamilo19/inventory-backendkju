import { Injectable, BadRequestException } from "@nestjs/common"
import type { Model } from "mongoose"
import type { TransactionDocument } from "../schemas/transaction.schema"
import type { ItemsService } from "../items/items.service"
import type { CreateTransactionDto } from "./dto/create-transaction.dto"

@Injectable()
export class TransactionsService {
  constructor(
    private transactionModel: Model<TransactionDocument>,
    private itemsService: ItemsService,
  ) {}

  async create(createTransactionDto: CreateTransactionDto, userId: string): Promise<TransactionDocument> {
    // Verificar que el item existe
    const item = await this.itemsService.findOne(createTransactionDto.itemId)

    // Verificar stock para entregas
    if (createTransactionDto.transactionType === "ENTREGA" && item.currentStock < createTransactionDto.quantity) {
      throw new BadRequestException(
        `Stock insuficiente. Disponible: ${item.currentStock}, Solicitado: ${createTransactionDto.quantity}`,
      )
    }

    // Crear la transacción
    const transaction = new this.transactionModel({
      ...createTransactionDto,
      userId,
    })

    const savedTransaction = await transaction.save()

    // Actualizar stock del item
    const operation = createTransactionDto.transactionType === "ENTREGA" ? "subtract" : "add"
    await this.itemsService.updateStock(createTransactionDto.itemId, createTransactionDto.quantity, operation)

    return savedTransaction.populate(["userId", "itemId"])
  }

  async findAll(userId?: string, isAdmin?: boolean): Promise<TransactionDocument[]> {
    const query: any = {}

    // Si no es admin, solo puede ver sus propias transacciones
    if (!isAdmin && userId) {
      query.userId = userId
    }

    return this.transactionModel
      .find(query)
      .populate("userId", "fullName email employeeId area")
      .populate("itemId", "name code category")
      .sort({ transactionDate: -1 })
      .limit(100)
  }

  async findByUser(userId: string): Promise<TransactionDocument[]> {
    return this.transactionModel.find({ userId }).populate("itemId", "name code category").sort({ transactionDate: -1 })
  }
}
