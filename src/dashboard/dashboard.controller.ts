import { Controller, Get, UseGuards, ForbiddenException } from "@nestjs/common"
import { ApiTags, ApiOperation, ApiBearerAuth } from "@nestjs/swagger"
import type { DashboardService } from "./dashboard.service"
import { JwtAuthGuard } from "../auth/jwt-auth.guard"

@ApiTags("dashboard")
@Controller("dashboard")
@UseGuards(JwtAuthGuard)
@ApiBearerAuth()
export class DashboardController {
  constructor(private readonly dashboardService: DashboardService) {}

  @Get("stats")
  @ApiOperation({ summary: "Obtener estadísticas del dashboard (Solo admin)" })
  async getStats(req) {
    if (!req.user.isAdmin) {
      throw new ForbiddenException("Solo los administradores pueden ver las estadísticas")
    }
    return this.dashboardService.getStats()
  }
}
