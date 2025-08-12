import { NestFactory } from "@nestjs/core"
import { ValidationPipe } from "@nestjs/common"
import { SwaggerModule, DocumentBuilder } from "@nestjs/swagger"
import { AppModule } from "./app.module"

async function bootstrap() {
  const app = await NestFactory.create(AppModule)

  // Configurar CORS
  app.enableCors({
    origin: ["http://localhost:3000", "http://localhost:3001"],
    credentials: true,
  })

  // Configurar validación global
  app.useGlobalPipes(
    new ValidationPipe({
      whitelist: true,
      forbidNonWhitelisted: true,
      transform: true,
    }),
  )

  // Configurar Swagger
  const config = new DocumentBuilder()
    .setTitle("Sistema de Inventario API")
    .setDescription("API para gestión de medicamentos y uniformes")
    .setVersion("1.0")
    .addBearerAuth()
    .build()

  const document = SwaggerModule.createDocument(app, config)
  SwaggerModule.setup("api/docs", app, document)

  // Prefijo global para todas las rutas
  app.setGlobalPrefix("api")

  await app.listen(4000)
  console.log("🚀 Servidor NestJS ejecutándose en http://localhost:4000")
  console.log("📖 Documentación Swagger: http://localhost:4000/api/docs")
}
bootstrap()
