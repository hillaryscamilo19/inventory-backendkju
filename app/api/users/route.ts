import { type NextRequest, NextResponse } from "next/server"
import { getCurrentUser, hashPassword } from "@/lib/auth"
import connectDB from "@/lib/mongodb"
import User from "@/models/User"

// GET - Obtener usuarios
export async function GET(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)

    if (!currentUser || !currentUser.isAdmin) {
      return NextResponse.json({ error: "No autorizado" }, { status: 403 })
    }

    await connectDB()

    const { searchParams } = new URL(request.url)
    const page = Number.parseInt(searchParams.get("page") || "1")
    const limit = Number.parseInt(searchParams.get("limit") || "10")
    const area = searchParams.get("area")

    const skip = (page - 1) * limit

    const query: any = { isActive: true }
    if (area) {
      query.area = { $regex: area, $options: "i" }
    }

    const users = await User.find(query).select("-hashedPassword").skip(skip).limit(limit).sort({ createdAt: -1 })

    const total = await User.countDocuments(query)

    return NextResponse.json({
      users,
      pagination: {
        page,
        limit,
        total,
        pages: Math.ceil(total / limit),
      },
    })
  } catch (error) {
    console.error("Error obteniendo usuarios:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}

// POST - Crear usuario
export async function POST(request: NextRequest) {
  try {
    const currentUser = await getCurrentUser(request)

    if (!currentUser || !currentUser.isAdmin) {
      return NextResponse.json({ error: "No autorizado" }, { status: 403 })
    }

    const { email, fullName, employeeId, area, position, password } = await request.json()

    if (!email || !fullName || !employeeId || !area || !position || !password) {
      return NextResponse.json({ error: "Todos los campos son requeridos" }, { status: 400 })
    }

    await connectDB()

    // Verificar si el email ya existe
    const existingUser = await User.findOne({ email })
    if (existingUser) {
      return NextResponse.json({ error: "El email ya está registrado" }, { status: 400 })
    }

    // Verificar si el employeeId ya existe
    const existingEmployee = await User.findOne({ employeeId })
    if (existingEmployee) {
      return NextResponse.json({ error: "El ID de empleado ya existe" }, { status: 400 })
    }

    const hashedPassword = await hashPassword(password)

    const newUser = new User({
      email,
      fullName,
      employeeId,
      area,
      position,
      hashedPassword,
    })

    await newUser.save()

    const userResponse = {
      id: newUser._id,
      email: newUser.email,
      fullName: newUser.fullName,
      employeeId: newUser.employeeId,
      area: newUser.area,
      position: newUser.position,
      isActive: newUser.isActive,
      isAdmin: newUser.isAdmin,
      createdAt: newUser.createdAt,
    }

    return NextResponse.json(
      {
        message: "Usuario creado exitosamente",
        user: userResponse,
      },
      { status: 201 },
    )
  } catch (error) {
    console.error("Error creando usuario:", error)
    return NextResponse.json({ error: "Error interno del servidor" }, { status: 500 })
  }
}
