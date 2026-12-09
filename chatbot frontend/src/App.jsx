import { useEffect, useRef, useState } from 'react';

const Icon = ({ name, size = 18, stroke = 1.8, ...props }) => {
  const paths = {
    bolt: <><path d="m13 2-3 8h7l-6 12 1-9H5l8-11Z" /></>,
    plus: <><path d="M12 5v14M5 12h14" /></>,
    chat: <><path d="M21 11.5a8.4 8.4 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.4 8.4 0 0 1-3.8-.9L3 21l1.9-5.7a8.4 8.4 0 0 1-.9-3.8A8.5 8.5 0 0 1 8.7 3.9a8.4 8.4 0 0 1 3.8-.9h.5a8.5 8.5 0 0 1 8 8v.5Z" /></>,
    clock: <><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2" /></>,
    help: <><circle cx="12" cy="12" r="9"/><path d="M9.6 9a2.5 2.5 0 1 1 4.4 1.6c-1.2 1.2-2 1.5-2 3.4M12 17.5h.01" /></>,
    alert: <><path d="M10.3 3.9 2.8 17a2 2 0 0 0 1.7 3h15a2 2 0 0 0 1.7-3L13.7 3.9a2 2 0 0 0-3.4 0Z"/><path d="M12 9v4m0 3h.01"/></>,
    menu: <><path d="M4 6h16M4 12h16M4 18h16" /></>,
    send: <><path d="m22 2-7 20-4-9-9-4Z"/><path d="M22 2 11 13"/></>,
    arrow: <><path d="M5 12h14M13 6l6 6-6 6" /></>,
    chevron: <><path d="m9 18 6-6-6-6"/></>,
    leaf: <><path d="M20 4c-7 0-13 2-15 8-1 3 1 6 4 6 6 0 9-7 11-14Z"/><path d="M4 21c2-5 6-8 11-11" /></>,
    sun: <><circle cx="12" cy="12" r="4"/><path d="M12 2v2m0 16v2M4.93 4.93l1.42 1.42m11.3 11.3 1.42 1.42M2 12h2m16 0h2M4.93 19.07l1.42-1.42m11.3-11.3 1.42-1.42" /></>,
    file: <><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8m-8 4h8" /></>,
    circleCheck: <><circle cx="12" cy="12" r="9"/><path d="m8 12 2.5 2.5L16 9" /></>,
    close: <><path d="m18 6-12 12M6 6l12 12" /></>,
    spark: <><path d="m12 3 1.9 5.8L20 11l-6.1 2.2L12 19l-2-5.8L4 11l6-2.2L12 3ZM19 14l1.1 2.9L23 18l-2.9 1.1L19 22l-1.1-2.9L15 18l2.9-1.1L19 14Z" /></>,
    bot: <><rect x="4" y="7" width="16" height="13" rx="4"/><path d="M12 3v4m-4 6h.01M16 13h.01M9 17h6M2 12v3m20-3v3"/><circle cx="12" cy="3" r="1" fill="currentColor" stroke="none"/></>,
  };
  return <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth={stroke} strokeLinecap="round" strokeLinejoin="round" aria-hidden="true" {...props}>{paths[name]}</svg>;
};

const suggestions = [
  { icon: 'file', title: 'New electricity connection', text: 'How do I apply for a new connection?' },
  { icon: 'circleCheck', title: 'Paying my bill', text: 'What are the ways to pay my bill?' },
  { icon: 'bolt', title: 'Power interruption', text: 'How can I report a power cut?' },
  { icon: 'leaf', title: 'Rooftop solar', text: 'How do I connect rooftop solar?' },
];

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? '';

function createConversation() {
  return {
    id: globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random().toString(36).slice(2)}`,
    title: 'New conversation',
    messages: [],
  };
}

function messageTime() {
  return new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

function htmlToPlainText(value) {
  const parsed = new DOMParser().parseFromString(value, 'text/html');
  parsed.body.querySelectorAll('a').forEach((anchor) => {
    const href = anchor.getAttribute('href');
    if (href) anchor.replaceWith(`${anchor.textContent} (${href})`);
  });
  parsed.body.querySelectorAll('br').forEach((element) => element.replaceWith('\n'));
  parsed.body.querySelectorAll('p, li').forEach((element) => element.insertAdjacentText('afterend', '\n'));
  return (parsed.body.textContent ?? '').replace(/[ \t]+\n/g, '\n').trim();
}

function App() {
  const [conversations, setConversations] = useState(() => [createConversation()]);
  const [activeConversationId, setActiveConversationId] = useState(() => conversations[0].id);
  const [input, setInput] = useState('');
  const [activeNav, setActiveNav] = useState('New conversation');
  const [sidebarOpen, setSidebarOpen] = useState(false);
  const [showToast, setShowToast] = useState(false);
  const [typingConversationId, setTypingConversationId] = useState(null);
  const bottomRef = useRef(null);
  const inputRef = useRef(null);
  const activeConversation = conversations.find((conversation) => conversation.id === activeConversationId) ?? conversations[0];
  const messages = activeConversation?.messages ?? [];
  const hasUserMessage = messages.some((message) => message.role === 'user');
  const typing = typingConversationId === activeConversationId;

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, typingConversationId]);

  function startNewChat() {
    const nextConversation = createConversation();
    setConversations((current) => [...current.filter((conversation) => conversation.messages.length > 0), nextConversation]);
    setActiveConversationId(nextConversation.id);
    setInput('');
    setActiveNav('New conversation');
    setSidebarOpen(false);
    inputRef.current?.focus();
  }

  function openConversation(conversationId) {
    setActiveConversationId(conversationId);
    setActiveNav('Recent conversations');
    setInput('');
    setSidebarOpen(false);
  }

  async function submitMessage(value = input) {
    const clean = value.trim();
    if (!clean || typingConversationId) return;
    const conversationId = activeConversationId;
    const history = messages
      .filter((message) => !message.isError)
      .slice(-20)
      .map(({ role, text }) => ({
        role,
        content: role === 'assistant' ? htmlToPlainText(text) : text,
      }));
    const userMessage = { role: 'user', text: clean, time: messageTime() };
    setConversations((current) => current.map((conversation) => conversation.id === conversationId
      ? {
          ...conversation,
          title: conversation.messages.length === 0 ? clean.slice(0, 56) : conversation.title,
          messages: [...conversation.messages, userMessage],
        }
      : conversation));
    setInput('');
    setTypingConversationId(conversationId);
    try {
      const response = await fetch(`${API_BASE_URL}/api/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: clean, history, conversation_id: conversationId }),
      });
      let data;
      try {
        data = await response.json();
      } catch {
        data = {};
      }
      if (!response.ok) {
        const error = new Error(data.error || `The chat service returned an error (${response.status}).`);
        error.code = data.code;
        error.requestId = data.request_id;
        throw error;
      }
      const assistantMessage = { role: 'assistant', text: data.answer, sources: data.sources ?? [], time: messageTime() };
      setConversations((current) => current.map((conversation) => conversation.id === conversationId
        ? { ...conversation, messages: [...conversation.messages, assistantMessage] }
        : conversation));
    } catch (error) {
      const errorMessage = {
        role: 'assistant',
        text: error instanceof TypeError
          ? 'I could not reach the chatbot service. Check that the Python backend is running, then try again.'
          : error.message,
        isError: true,
        errorCode: error.code,
        requestId: error.requestId,
        time: messageTime(),
      };
      setConversations((current) => current.map((conversation) => conversation.id === conversationId
        ? { ...conversation, messages: [...conversation.messages, errorMessage] }
        : conversation));
    } finally {
      setTypingConversationId((current) => current === conversationId ? null : current);
    }
  }

  async function copyAnswer(text) {
    try { await navigator.clipboard.writeText(htmlToPlainText(text)); setShowToast(true); window.setTimeout(() => setShowToast(false), 1800); } catch { /* Clipboard may be unavailable in preview. */ }
  }

  return (
    <div className="app-shell">
      {sidebarOpen && <button className="mobile-scrim" aria-label="Close menu" onClick={() => setSidebarOpen(false)} />}
      <aside className={`sidebar ${sidebarOpen ? 'sidebar-open' : ''}`}>
        <div className="brand-row">
          <div className="brand-mark"><Icon name="bolt" size={22} stroke={2.2}/></div>
          <div className="brand-name">CEB<span>Care</span><small>CEYLON ELECTRICITY BOARD</small></div>
          <button className="icon-button mobile-close" onClick={() => setSidebarOpen(false)} aria-label="Close menu"><Icon name="close"/></button>
        </div>

        <button className="new-chat-button" onClick={startNewChat}><Icon name="plus" size={17}/><span>New conversation</span><kbd>⌘ K</kbd></button>
        <div className="sidebar-label">YOUR SPACE</div>
        <nav className="sidebar-nav" aria-label="Main navigation">
          <button className={`nav-item ${activeNav === 'New conversation' ? 'nav-active' : ''}`} onClick={startNewChat}><Icon name="chat"/><span>New conversation</span></button>
          <button className={`nav-item ${activeNav === 'Recent conversations' ? 'nav-active' : ''}`} onClick={() => { setActiveNav('Recent conversations'); setSidebarOpen(false); }}><Icon name="clock"/><span>Recent conversations</span><span className="nav-count">{conversations.filter((conversation) => conversation.messages.length > 0).length}</span></button>
        </nav>
        <div className="conversation-list" aria-label="Recent chat history">
          {conversations.filter((conversation) => conversation.messages.length > 0).slice().reverse().slice(0, 6).map((conversation) => (
            <button className={`conversation-item ${conversation.id === activeConversationId ? 'conversation-active' : ''}`} key={conversation.id} onClick={() => openConversation(conversation.id)} title={conversation.title}>
              <Icon name="chat" size={14}/><span>{conversation.title}</span>
            </button>
          ))}
        </div>

        <div className="sidebar-bottom">
          <div className="profile-row"><div className="profile-avatar">G</div><div className="profile-text"><strong>Guest user</strong><span>CEB customer support</span></div><button className="more-button" aria-label="More options">···</button></div>
        </div>
      </aside>

      <main className="main-panel">
        <header className="topbar">
          <button className="icon-button menu-button" onClick={() => setSidebarOpen(true)} aria-label="Open menu"><Icon name="menu"/></button>
          <div className="breadcrumb"><span>CEB Care</span><Icon name="chevron" size={14}/><strong>{activeNav === 'Recent conversations' ? activeConversation?.title : activeNav}</strong></div>
          <div className="topbar-right"><div className="status-pill"><span className="status-dot"/>Online assistant</div><button className="language-button" onClick={() => setShowToast(true)}>EN <span>⌄</span></button></div>
        </header>

        <section className="chat-area">
          {!hasUserMessage && <div className="welcome-block">
            <div className="welcome-eyebrow"><span className="eyebrow-line"/>YOUR CEB SERVICE ASSISTANT<span className="eyebrow-line"/></div>
            <div className="welcome-emblem"><div className="emblem-inner"><Icon name="bolt" size={33} stroke={1.7}/></div><span className="emblem-spark"><Icon name="spark" size={16}/></span></div>
            <h1 className="welcome-title">Ayubowan! <span className="wave-emoji" aria-label="waving hand">👋</span> I’m <em>CEB Care</em>, your electricity services assistant.</h1>
            <p className="welcome-copy">I can help with connections, billing, power interruptions, and more. What can I help you with today?</p>
            <div className="suggestion-grid">
              {suggestions.map((item) => <button className="suggestion-card" key={item.title} onClick={() => submitMessage(item.text)}><span className="suggestion-icon"><Icon name={item.icon} size={18}/></span><span className="suggestion-text"><strong>{item.title}</strong><small>{item.text}</small></span><Icon name="arrow" className="suggestion-arrow" size={16}/></button>)}
            </div>
            <div className="welcome-note"><span className="note-icon"><Icon name="sun" size={15}/></span><span>Here to make electricity services a little easier.</span></div>
          </div>}

          {hasUserMessage && <div className="message-list">
            <div className="day-divider"><span/>TODAY<span/></div>
            {messages.map((message, index) => <article className={`message-row ${message.role}`} key={`${message.time}-${index}`}>
              {message.role === 'assistant' ? <div className="message-avatar"><Icon name="bot" size={17}/></div> : <div className="message-avatar user-avatar">G</div>}
              <div className="message-content"><div className="message-meta"><strong>{message.role === 'assistant' ? 'CEB Care' : 'You'}</strong><time>{message.time}</time></div>{message.isError ? <div className={`error-card ${message.errorCode === 'input_context_limit_exceeded' ? 'limit-error' : ''}`} role="alert"><div className="error-card-icon"><Icon name="alert" size={17}/></div><div className="error-card-body"><strong>{message.errorCode === 'input_context_limit_exceeded' ? 'Chat limit reached' : 'We couldn’t complete that request'}</strong><p>{message.text}</p>{message.errorCode === 'input_context_limit_exceeded' && <button className="new-chat-cta" onClick={startNewChat}><Icon name="plus" size={14}/> Start a new chat</button>}{message.requestId && <small>Reference: {message.requestId}</small>}</div></div> : <div className={`message-bubble ${message.role}`}>{message.role === 'assistant' ? <span dangerouslySetInnerHTML={{ __html: message.text }} /> : message.text}</div>}{message.sources?.length > 0 && <div className="source-list">{message.sources.map((source, sourceIndex) => <div className="source-card" key={source.id || `${source.title}-${sourceIndex}`}><div className="source-reference" dangerouslySetInnerHTML={{ __html: source.reference_html || '' }} /></div>)}</div>}{message.role === 'assistant' && !message.isError && <button className="copy-button" onClick={() => copyAnswer(message.text)}>Copy answer</button>}</div>
            </article>)}
            {typing && <article className="message-row assistant"><div className="message-avatar"><Icon name="bot" size={17}/></div><div className="message-content"><div className="message-meta"><strong>CEB Care</strong><span className="typing-label">Thinking</span></div><div className="typing-bubble"><i/><i/><i/></div></div></article>}
            <div ref={bottomRef}/>
          </div>}
        </section>

        <footer className="composer-wrap">
          <div className="composer" onClick={() => inputRef.current?.focus()}><textarea ref={inputRef} value={input} onChange={(event) => setInput(event.target.value)} onKeyDown={(event) => { if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); submitMessage(); } }} placeholder="Ask about your electricity service..." rows={1} aria-label="Your message"/><button className={`send-button ${input.trim() ? 'send-ready' : ''}`} onClick={() => submitMessage()} disabled={!input.trim() || typing} aria-label="Send message"><Icon name="send" size={17}/></button></div>
          <div className="composer-caption"><span><Icon name="spark" size={13}/> CEB Care can make mistakes. Verify important information.</span><span>POWERING THE NATION <b>·</b> SERVING YOU</span></div>
        </footer>
      </main>
      {showToast && <div className="toast"><Icon name="circleCheck" size={16}/> Copied to clipboard</div>}
    </div>
  );
}

export default App;
