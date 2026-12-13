
import { NextRequest, NextResponse } from "next/server";

export async function GET(req: NextRequest) {
  const API_URL =
    process.env.BACKEND_API_URL || "http://localhost:8000";

  const token = req.headers.get("Authorization");

  if (!token) {
    return NextResponse.json(
      { isAuthenticated: false, user: null },
      { status: 401 }
    );
  }

  try {
    const response = await fetch(`${API_URL}/api/auth/me`, {
      headers: {
        Authorization: token,
      },
      cache: "no-store",
    });

    const data = await response.json();

    if (!response.ok) {
      return NextResponse.json(
        { isAuthenticated: false, user: null },
        { status: response.status }
      );
    }

    return NextResponse.json({
      isAuthenticated: true,
      user: data,
    });
  } catch (error) {
    console.error("Session verification failed:", error);

    return NextResponse.json(
      { isAuthenticated: false, user: null },
      { status: 500 }
    );
  }
}
