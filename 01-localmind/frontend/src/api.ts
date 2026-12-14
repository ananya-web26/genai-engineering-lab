export type Source = {
  source: string
  chunk_index: number
}

export type AskResponse = {
  answer: string
  sources: Source[]
}

export async function checkHealth(): Promise<boolean> {
  try {
    const response = await fetch("/api/health", {
      signal: AbortSignal.timeout(3000),
    })
    return response.ok
  } catch {
    return false
  }
}

export async function askQuestion(question: string): Promise<AskResponse> {
  const response = await fetch("/api/ask", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ question }),
  })

  if (!response.ok) {
    throw new Error(`The server returned ${response.status}`)
  }

  return response.json() as Promise<AskResponse>
}
