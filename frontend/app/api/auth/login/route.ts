
import { NextRequest, NextResponse } from "next/server";

export async function POST(req: NextRequest) {
  try {
    const body = await req.json();

    const API_URL =
      process.env.BACKEND_API_URL || "http://localhost:8000";

    const formData = new URLSearchParams();
    formData.append("username", body.email);
    formData.append("password", body.password);

    const res = await fetch(`${API_URL}/api/auth/login`, {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
      },
      body: formData.toString(),
    });

    const data = await res.json();

    if (!res.ok) {
      return NextResponse.json(data, { status: res.status });
    }

    return NextResponse.json({
      token: data.access_token,
      token_type: data.token_type,
    });
  } catch (error) {
    console.error("Login error:", error);

    return NextResponse.json(
      { message: "Unable to connect to the backend" },
      { status: 500 }
    );
  }
}
