import { useEffect, useRef, useState, type ReactNode } from "react"
import {
  ArrowUp,
  BrainCircuit,
  FileText,
  Files,
  Menu,
  MessageSquare,
  PanelLeftClose,
  Plus,
  Settings,
} from "lucide-react"
import { askQuestion, checkHealth, type Source } from "./api"

type Page = "chat" | "documents" | "settings"

type ChatMessage = {
  id: string
  role: "user" | "assistant"
  content: string
  sources?: Source[]
  isError?: boolean
}

const SUGGESTIONS = [
  {
    title: "Understand the document",
    prompt: "What is this document about?",
  },
  {
    title: "Get a summary",
    prompt: "Summarize the main points in simple language.",
  },
  {
    title: "Find details",
    prompt: "What important details should I remember from this document?",
  },
  {
    title: "Explain terms",
    prompt: "Explain any key terms from the document in simple words.",
  },
] as const

function newId() {
  return crypto.randomUUID()
}

function App() {
  const [page, setPage] = useState<Page>("chat")
  const [sidebarOpen, setSidebarOpen] = useState(false)
  const [input, setInput] = useState("")
  const [messages, setMessages] = useState<ChatMessage[]>([])
  const [isSending, setIsSending] = useState(false)
  const [isReady, setIsReady] = useState<boolean | null>(null)
  const listRef = useRef<HTMLDivElement>(null)
  const inputRef = useRef<HTMLTextAreaElement>(null)

  useEffect(() => {
    let cancelled = false

    async function ping() {
      const ok = await checkHealth()
      if (!cancelled) setIsReady(ok)
    }

    void ping()
    const timer = window.setInterval(() => {
      void ping()
    }, 15000)

    return () => {
      cancelled = true
      window.clearInterval(timer)
    }
  }, [])

  useEffect(() => {
    const el = listRef.current
    if (!el) return
    el.scrollTo({ top: el.scrollHeight, behavior: "smooth" })
  }, [messages, isSending])

  function closeSidebar() {
    setSidebarOpen(false)
  }

  function goTo(next: Page) {
    setPage(next)
    closeSidebar()
  }

  function startNewConversation() {
    setMessages([])
    setInput("")
    setPage("chat")
    closeSidebar()
    window.setTimeout(() => inputRef.current?.focus(), 0)
  }

  async function sendQuestion(raw: string) {
    const question = raw.trim()
    if (!question || isSending) return

    setPage("chat")
    closeSidebar()
    setInput("")
    setIsSending(true)

    const userMessage: ChatMessage = {
      id: newId(),
      role: "user",
      content: question,
    }

    setMessages((current) => [...current, userMessage])

    try {
      const result = await askQuestion(question)
      const assistantMessage: ChatMessage = {
        id: newId(),
        role: "assistant",
        content: result.answer.trim() || "I could not find an answer in the document.",
        sources: result.sources,
      }
      setMessages((current) => [...current, assistantMessage])
    } catch {
      setMessages((current) => [
        ...current,
        {
          id: newId(),
          role: "assistant",
          isError: true,
          content:
            "I could not reach the LocalMind server. Start the backend, then try again.",
        },
      ])
    } finally {
      setIsSending(false)
      window.setTimeout(() => inputRef.current?.focus(), 0)
    }
  }

  function onSubmit() {
    void sendQuestion(input)
  }

  const showWelcome = page === "chat" && messages.length === 0 && !isSending

  return (
    <div className="min-h-dvh bg-[#111923] text-slate-100 flex">
      {sidebarOpen && (
        <button
          type="button"
          aria-label="Close menu"
          className="fixed inset-0 z-30 bg-black/50 md:hidden"
          onClick={closeSidebar}
        />
      )}

      <aside
        className={`fixed md:static z-40 inset-y-0 left-0 w-[min(18rem,88vw)] bg-[#17212d] border-r border-slate-700/60 p-5 flex flex-col transition-transform duration-200 ${
          sidebarOpen ? "translate-x-0" : "-translate-x-full md:translate-x-0"
        }`}
      >
        <div className="flex items-center gap-3 mb-8">
          <div className="bg-blue-500/15 p-2 rounded-xl">
            <BrainCircuit className="text-blue-400" size={22} />
          </div>
          <h1 className="text-lg font-semibold tracking-tight">LocalMind</h1>
          <button
            type="button"
            className="ml-auto text-slate-500 hover:text-white md:hidden"
            onClick={closeSidebar}
            aria-label="Close sidebar"
          >
            <PanelLeftClose size={19} />
          </button>
        </div>

        <button
          type="button"
          onClick={startNewConversation}
          className="flex items-center gap-3 bg-blue-500 hover:bg-blue-600 transition p-3 rounded-xl font-medium text-sm"
        >
          <Plus size={18} />
          New conversation
        </button>

        <div className="mt-8">
          <p className="text-xs text-slate-500 font-semibold tracking-widest mb-3">
            WORKSPACE
          </p>
          <nav className="space-y-1">
            <SidebarButton
              active={page === "chat"}
              icon={<MessageSquare size={18} />}
              label="Chat"
              onClick={() => goTo("chat")}
            />
            <SidebarButton
              active={page === "documents"}
              icon={<Files size={18} />}
              label="My documents"
              onClick={() => goTo("documents")}
            />
          </nav>
        </div>

        <div className="mt-8">
          <p className="text-xs text-slate-500 font-semibold tracking-widest mb-3">
            YOUR KNOWLEDGE BASE
          </p>
          <div className="flex items-center gap-3 text-sm text-slate-300 p-2 rounded-lg">
            <FileText size={18} className="text-red-400 shrink-0" />
            <span className="truncate">sample.pdf</span>
          </div>
        </div>

        <div className="mt-auto border-t border-slate-700/60 pt-4">
          <SidebarButton
            active={page === "settings"}
            icon={<Settings size={18} />}
            label="Settings"
            onClick={() => goTo("settings")}
          />
          <p className="text-xs text-slate-600 mt-4">Powered by local AI</p>
        </div>
      </aside>

      <main className="flex-1 flex flex-col min-h-dvh min-w-0">
        <header className="h-14 md:h-16 border-b border-slate-700/50 flex items-center justify-between px-4 md:px-8 gap-3">
          <div className="flex items-center gap-3 min-w-0">
            <button
              type="button"
              className="md:hidden text-slate-300 hover:text-white"
              onClick={() => setSidebarOpen(true)}
              aria-label="Open menu"
            >
              <Menu size={22} />
            </button>
            <div className="min-w-0">
              <p className="text-sm font-medium truncate">Knowledge Assistant</p>
              <p className="text-xs text-slate-500 truncate">Answers from sample.pdf</p>
            </div>
          </div>

          <div
            className={`flex items-center gap-2 text-xs shrink-0 ${
              isReady ? "text-green-400" : isReady === false ? "text-amber-400" : "text-slate-500"
            }`}
          >
            <span
              className={`w-2 h-2 rounded-full ${
                isReady ? "bg-green-400" : isReady === false ? "bg-amber-400" : "bg-slate-500"
              }`}
            />
            {isReady ? "Local AI ready" : isReady === false ? "Server offline" : "Checking…"}
          </div>
        </header>

        {page === "documents" && <DocumentsPanel />}
        {page === "settings" && <SettingsPanel />}

        {page === "chat" && (
          <>
            <section
              ref={listRef}
              className="flex-1 overflow-y-auto px-4 md:px-6"
            >
              {showWelcome ? (
                <Welcome onChoose={(prompt) => void sendQuestion(prompt)} />
              ) : (
                <div className="max-w-2xl mx-auto py-6 space-y-5">
                  {messages.map((message) => (
                    <MessageBubble key={message.id} message={message} />
                  ))}
                  {isSending && <TypingIndicator />}
                </div>
              )}
            </section>

            <div className="px-4 md:px-6 pb-5 md:pb-8 pt-2">
              <div className="max-w-2xl mx-auto">
                {isReady === false && (
                  <p className="text-xs text-amber-400/90 mb-2 text-center">
                    The chat needs the backend at localhost:8000. You can still type, then send when it is running.
                  </p>
                )}
                <div className="border border-slate-700 bg-[#192431] rounded-2xl p-3 md:p-4 focus-within:border-blue-400/50">
                  <label htmlFor="question" className="sr-only">
                    Ask a question about your document
                  </label>
                  <textarea
                    id="question"
                    ref={inputRef}
                    value={input}
                    onChange={(event) => setInput(event.target.value)}
                    onKeyDown={(event) => {
                      if (event.key === "Enter" && !event.shiftKey) {
                        event.preventDefault()
                        onSubmit()
                      }
                    }}
                    placeholder="Ask LocalMind anything about your document…"
                    rows={2}
                    className="w-full bg-transparent outline-none resize-none text-sm placeholder:text-slate-500 leading-6"
                  />
                  <div className="flex items-center justify-between mt-2">
                    <p className="text-[11px] text-slate-500 hidden sm:block">
                      Enter to send · Shift+Enter for a new line
                    </p>
                    <button
                      type="button"
                      onClick={onSubmit}
                      disabled={!input.trim() || isSending}
                      aria-label="Send question"
                      className="ml-auto bg-blue-500 hover:bg-blue-600 disabled:bg-slate-700 disabled:text-slate-500 p-2 rounded-lg transition"
                    >
                      <ArrowUp size={18} />
                    </button>
                  </div>
                </div>
                <p className="text-center text-xs text-slate-600 mt-3">
                  LocalMind can make mistakes. Verify important information.
                </p>
              </div>
            </div>
          </>
        )}
      </main>
    </div>
  )
}

function SidebarButton({
  active,
  icon,
  label,
  onClick,
}: {
  active: boolean
  icon: ReactNode
  label: string
  onClick: () => void
}) {
  return (
    <button
      type="button"
      onClick={onClick}
      className={`w-full flex items-center gap-3 p-3 rounded-lg text-sm transition ${
        active
          ? "bg-slate-700/50 text-white"
          : "text-slate-400 hover:bg-slate-700/40 hover:text-white"
      }`}
    >
      {icon}
      {label}
    </button>
  )
}

function Welcome({ onChoose }: { onChoose: (prompt: string) => void }) {
  return (
    <div className="min-h-full flex flex-col items-center justify-center py-10">
      <div className="max-w-2xl w-full text-center">
        <div className="inline-flex p-4 rounded-2xl bg-blue-500/10 mb-6">
          <BrainCircuit size={38} className="text-blue-400" />
        </div>
        <h2 className="text-2xl md:text-3xl font-semibold tracking-tight mb-3">
          Your knowledge, connected.
        </h2>
        <p className="text-slate-400 text-sm leading-6 max-w-md mx-auto">
          Ask a question about <span className="text-slate-200">sample.pdf</span>.
          LocalMind looks up matching parts of the file and answers from those parts only.
        </p>
        <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 mt-10 text-left">
          {SUGGESTIONS.map((item) => (
            <button
              key={item.title}
              type="button"
              onClick={() => onChoose(item.prompt)}
              className="border border-slate-700 hover:border-blue-400/60 rounded-xl p-4 transition text-left"
            >
              <p className="text-sm font-medium mb-1.5">{item.title}</p>
              <p className="text-xs text-slate-500 leading-5">{item.prompt}</p>
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}

function MessageBubble({ message }: { message: ChatMessage }) {
  const isUser = message.role === "user"

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-[92%] sm:max-w-[85%] rounded-2xl px-4 py-3 text-sm leading-6 ${
          isUser
            ? "bg-blue-500 text-white"
            : message.isError
              ? "bg-amber-500/10 border border-amber-500/30 text-amber-100"
              : "bg-[#192431] border border-slate-700/70 text-slate-100"
        }`}
      >
        <p className="whitespace-pre-wrap">{message.content}</p>
        {!isUser && message.sources && message.sources.length > 0 && (
          <div className="mt-3 pt-3 border-t border-slate-700/70">
            <p className="text-[11px] uppercase tracking-wider text-slate-500 mb-2">
              Sources
            </p>
            <ul className="space-y-1">
              {message.sources.map((source, index) => (
                <li
                  key={`${source.source}-${source.chunk_index}-${index}`}
                  className="text-xs text-slate-400 flex items-center gap-2"
                >
                  <FileText size={13} className="text-red-400 shrink-0" />
                  {source.source} · chunk {source.chunk_index}
                </li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  )
}

function TypingIndicator() {
  return (
    <div className="flex justify-start">
      <div className="bg-[#192431] border border-slate-700/70 rounded-2xl px-4 py-3 text-sm text-slate-400">
        Looking through your document…
      </div>
    </div>
  )
}

function DocumentsPanel() {
  return (
    <section className="flex-1 overflow-y-auto px-4 md:px-8 py-8">
      <div className="max-w-xl">
        <h2 className="text-xl font-semibold mb-2">My documents</h2>
        <p className="text-sm text-slate-400 leading-6 mb-6">
          LocalMind currently answers from the PDF that was already added on the backend.
          Uploading new files is not available yet.
        </p>
        <div className="border border-slate-700 rounded-2xl p-4 flex items-start gap-3 bg-[#192431]">
          <FileText size={22} className="text-red-400 mt-0.5 shrink-0" />
          <div>
            <p className="text-sm font-medium">sample.pdf</p>
            <p className="text-xs text-slate-500 mt-1 leading-5">
              This is the file in your knowledge base. Ask about it in Chat.
            </p>
          </div>
        </div>
      </div>
    </section>
  )
}

function SettingsPanel() {
  return (
    <section className="flex-1 overflow-y-auto px-4 md:px-8 py-8">
      <div className="max-w-xl">
        <h2 className="text-xl font-semibold mb-2">Settings</h2>
        <p className="text-sm text-slate-400 leading-6 mb-6">
          There are no extra options in the API yet. The app talks to the local
          LocalMind server through <code className="text-slate-300">/ask</code>.
        </p>
        <ul className="text-sm text-slate-300 space-y-3 list-disc pl-5">
          <li>Model and document ingest stay on your computer.</li>
          <li>Questions are sent as JSON: {`{ "question": "..." }`}</li>
          <li>Answers include the matching PDF chunks as sources.</li>
        </ul>
      </div>
    </section>
  )
}

export default App
