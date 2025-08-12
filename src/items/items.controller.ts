import {
  Controller,
  Get,
  Post,
  Body,
  Patch,
  Param,
  Delete,
  UseGuards,
  Query,
  Request,
  ForbiddenException,
} from "@nestjs/common"
import { ApiTags, ApiOperation, ApiBearerAuth, ApiQuery } from "@nestjs/swagger"
import type { ItemsService } from "./items.service"
import type { CreateItemDto } from "./dto/create-item.dto"
import type { UpdateItemDto } from "./dto/update-item.dto"
import { JwtAuthGuard } from "../auth/jwt-auth.guard"

@ApiTags("items")
@Controller("items")
@UseGuards(JwtAuthGuard)
@ApiBearerAuth()
export class ItemsController {
  constructor(private readonly itemsService: ItemsService) {}

  @Post()
  @ApiOperation({ summary: "Crear nuevo item (Solo admin)" })
  async create(@Body() createItemDto: CreateItemDto, @Request() req) {
    if (!req.user.isAdmin) {
      throw new ForbiddenException("Solo los administradores pueden crear items")
    }
    return this.itemsService.create(createItemDto)
  }

  @Get()
  @ApiOperation({ summary: "Obtener todos los items" })
  @ApiQuery({ name: "category", required: false })
  @ApiQuery({ name: "lowStock", required: false, type: Boolean })
  async findAll(@Query('category') category?: string, @Query('lowStock') lowStock?: boolean) {
    return this.itemsService.findAll(category, lowStock)
  }

  @Get(':id')
  @ApiOperation({ summary: 'Obtener item por ID' })
  async findOne(@Param('id') id: string) {
    return this.itemsService.findOne(id);
  }

  @Patch(":id")
  @ApiOperation({ summary: "Actualizar item (Solo admin)" })
  async update(@Param('id') id: string, @Body() updateItemDto: UpdateItemDto, @Request() req) {
    if (!req.user.isAdmin) {
      throw new ForbiddenException("Solo los administradores pueden actualizar items")
    }
    return this.itemsService.update(id, updateItemDto)
  }

  @Delete(":id")
  @ApiOperation({ summary: "Eliminar item (Solo admin)" })
  async remove(@Param('id') id: string, @Request() req) {
    if (!req.user.isAdmin) {
      throw new ForbiddenException("Solo los administradores pueden eliminar items")
    }
    return this.itemsService.remove(id)
  }
}
