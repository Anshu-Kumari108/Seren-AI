
import { NextRequest, NextResponse } from "next/server";

export async function GET(req: NextRequest) {
  const API_URL =
    process.env.BACKEND_API_URL || "http://localhost:8000";

  const token = req.headers.get("Authorization");

  if (!token) {
    return NextResponse.json(
      { message: "No token provided" },
      { status: 401 }
    );
  }

  try {
    const res = await fetch(`${API_URL}/api/auth/me`, {
      headers: {
        Authorization: token,
      },
      cache: "no-store",
    });

    const data = await res.json();

    return NextResponse.json(data, {
      status: res.status,
    });

  } catch (error) {
    console.error("Error fetching user:", error);

    return NextResponse.json(
      { message: "Backend connection failed" },
      { status: 500 }
    );
  }
}
