import { Controller, Get, Post, Body, Param, UseGuards, Request, ForbiddenException } from "@nestjs/common"
import { ApiTags, ApiOperation, ApiBearerAuth } from "@nestjs/swagger"
import type { UsersService } from "./users.service"
import type { CreateUserDto } from "./dto/create-user.dto"
import { JwtAuthGuard } from "../auth/jwt-auth.guard"

@ApiTags("users")
@Controller("users")
@UseGuards(JwtAuthGuard)
@ApiBearerAuth()
export class UsersController {
  constructor(private readonly usersService: UsersService) {}

  @Post()
  @ApiOperation({ summary: "Crear nuevo usuario (Solo admin)" })
  async create(@Body() createUserDto: CreateUserDto, @Request() req) {
    if (!req.user.isAdmin) {
      throw new ForbiddenException("Solo los administradores pueden crear usuarios")
    }
    return this.usersService.create(createUserDto)
  }

  @Get()
  @ApiOperation({ summary: 'Obtener todos los usuarios (Solo admin)' })
  async findAll(@Request() req) {
    if (!req.user.isAdmin) {
      throw new ForbiddenException('Solo los administradores pueden ver todos los usuarios');
    }
    return this.usersService.findAll();
  }

  @Get(":id")
  @ApiOperation({ summary: "Obtener usuario por ID" })
  async findOne(@Param('id') id: string, @Request() req) {
    // Solo admin o el mismo usuario pueden ver los detalles
    if (!req.user.isAdmin && req.user._id.toString() !== id) {
      throw new ForbiddenException("No tienes permisos para ver este usuario")
    }
    return this.usersService.findOne(id)
  }
}
