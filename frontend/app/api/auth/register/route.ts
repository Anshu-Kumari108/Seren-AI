
import { NextRequest, NextResponse } from "next/server";

export async function POST(req: NextRequest) {
  const API_URL =
    process.env.BACKEND_API_URL || "http://localhost:8000";

  try {
    const body = await req.json();

    const res = await fetch(`${API_URL}/api/auth/register`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
    });

    const data = await res.json();

    return NextResponse.json(data, {
      status: res.status,
    });

  } catch (error) {
    console.error("Registration error:", error);

    return NextResponse.json(
      { message: "Backend connection failed" },
      { status: 500 }
    );
  }
}
