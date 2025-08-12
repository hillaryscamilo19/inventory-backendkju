import { Controller, Get, Post, Body, UseGuards, Request } from "@nestjs/common"
import { ApiTags, ApiOperation, ApiBearerAuth } from "@nestjs/swagger"
import type { TransactionsService } from "./transactions.service"
import type { CreateTransactionDto } from "./dto/create-transaction.dto"
import { JwtAuthGuard } from "../auth/jwt-auth.guard"

@ApiTags("transactions")
@Controller("transactions")
@UseGuards(JwtAuthGuard)
@ApiBearerAuth()
export class TransactionsController {
  constructor(private readonly transactionsService: TransactionsService) {}

  @Post()
  @ApiOperation({ summary: "Crear nueva transacción" })
  async create(@Body() createTransactionDto: CreateTransactionDto, @Request() req) {
    return this.transactionsService.create(createTransactionDto, req.user._id)
  }

  @Get()
  @ApiOperation({ summary: 'Obtener transacciones' })
  async findAll(@Request() req) {
    return this.transactionsService.findAll(req.user._id, req.user.isAdmin);
  }

  @Get('my-transactions')
  @ApiOperation({ summary: 'Obtener mis transacciones' })
  async findMyTransactions(@Request() req) {
    return this.transactionsService.findByUser(req.user._id);
  }
}
