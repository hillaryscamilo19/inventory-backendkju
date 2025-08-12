import { Injectable, NotFoundException, BadRequestException } from "@nestjs/common"
import type { Model } from "mongoose"
import type { ItemDocument } from "../schemas/item.schema"
import type { CreateItemDto } from "./dto/create-item.dto"
import type { UpdateItemDto } from "./dto/update-item.dto"

@Injectable()
export class ItemsService {
  private itemModel: Model<ItemDocument>

  constructor(itemModel: Model<ItemDocument>) {
    this.itemModel = itemModel
  }

  async create(createItemDto: CreateItemDto): Promise<ItemDocument> {
    // Verificar si el código ya existe
    const existingItem = await this.itemModel.findOne({ code: createItemDto.code.toUpperCase() })
    if (existingItem) {
      throw new BadRequestException("El código del item ya existe")
    }

    const createdItem = new this.itemModel({
      ...createItemDto,
      code: createItemDto.code.toUpperCase(),
    })
    return createdItem.save()
  }

  async findAll(category?: string, lowStock?: boolean): Promise<ItemDocument[]> {
    const query: any = { isActive: true }

    if (category) {
      query.category = category
    }

    if (lowStock) {
      query.$expr = { $lte: ["$currentStock", "$minimumStock"] }
    }

    return this.itemModel.find(query).sort({ name: 1 })
  }

  async findOne(id: string): Promise<ItemDocument> {
    const item = await this.itemModel.findById(id)
    if (!item || !item.isActive) {
      throw new NotFoundException("Item no encontrado")
    }
    return item
  }

  async update(id: string, updateItemDto: UpdateItemDto): Promise<ItemDocument> {
    const updatedItem = await this.itemModel.findByIdAndUpdate(id, updateItemDto, { new: true })
    if (!updatedItem) {
      throw new NotFoundException("Item no encontrado")
    }
    return updatedItem
  }

  async updateStock(id: string, quantity: number, operation: "add" | "subtract"): Promise<ItemDocument> {
    const item = await this.findOne(id)

    if (operation === "subtract" && item.currentStock < quantity) {
      throw new BadRequestException(`Stock insuficiente. Disponible: ${item.currentStock}`)
    }

    const newStock = operation === "add" ? item.currentStock + quantity : item.currentStock - quantity

    return this.itemModel.findByIdAndUpdate(id, { currentStock: newStock }, { new: true })
  }

  async remove(id: string): Promise<void> {
    const result = await this.itemModel.findByIdAndUpdate(id, { isActive: false }, { new: true })
    if (!result) {
      throw new NotFoundException("Item no encontrado")
    }
  }
}
