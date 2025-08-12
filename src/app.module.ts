import { Module } from "@nestjs/common"
import { ConfigModule } from "@nestjs/config"
import { MongooseModule } from "@nestjs/mongoose"
import { AuthModule } from "./auth/auth.module"
import { UsersModule } from "./users/users.module"
import { ItemsModule } from "./items/items.module"
import { TransactionsModule } from "./transactions/transactions.module"
import { DashboardModule } from "./dashboard/dashboard.module"

@Module({
  imports: [
    ConfigModule.forRoot({
      isGlobal: true,
    }),
    MongooseModule.forRoot(process.env.MONGODB_URI || "mongodb://localhost:27017/inventario_medicamentos"),
    AuthModule,
    UsersModule,
    ItemsModule,
    TransactionsModule,
    DashboardModule,
  ],
})
export class AppModule {}
