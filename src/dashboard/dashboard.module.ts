import { Module } from "@nestjs/common"
import { MongooseModule } from "@nestjs/mongoose"
import { DashboardService } from "./dashboard.service"
import { DashboardController } from "./dashboard.controller"
import { User, UserSchema } from "../schemas/user.schema"
import { Item, ItemSchema } from "../schemas/item.schema"
import { Transaction, TransactionSchema } from "../schemas/transaction.schema"

@Module({
  imports: [
    MongooseModule.forFeature([
      { name: User.name, schema: UserSchema },
      { name: Item.name, schema: ItemSchema },
      { name: Transaction.name, schema: TransactionSchema },
    ]),
  ],
  controllers: [DashboardController],
  providers: [DashboardService],
})
export class DashboardModule {}
