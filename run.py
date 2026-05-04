<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{% block title %}BPO Financeiro{% endblock %}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500;600&family=IBM+Plex+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  :root {
    --ink: #0f1117;
    --paper: #f5f3ee;
    --cream: #ede9e0;
    --white: #ffffff;
    --accent: #1a472a;
    --accent2: #2d6a4f;
    --accent-light: #e8f5e9;
    --gold: #c9a84c;
    --red: #c0392b;
    --red-light: #fef2f2;
    --green: #27ae60;
    --green-light: #f0fdf4;
    --blue: #2563eb;
    --blue-light: #eff6ff;
    --gray: #6b7280;
    --border: #e5e1d8;
    --sidebar-w: 240px;
    --mono: 'IBM Plex Mono', monospace;
    --sans: 'IBM Plex Sans', sans-serif;
    --shadow: 0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.04);
    --shadow-md: 0 4px 6px rgba(0,0,0,0.07), 0 2px 4px rgba(0,0,0,0.05);
  }

  html, body {
    height: 100%;
    font-family: var(--sans);
    background: var(--paper);
    color: var(--ink);
    font-size: 14px;
  }

  /* ── LAYOUT ── */
  .app {
    display: grid;
    grid-template-columns: var(--sidebar-w) 1fr;
    grid-template-rows: 100vh;
    overflow: hidden;
  }

  /* ── SIDEBAR ── */
  .sidebar {
    background: var(--ink);
    color: var(--paper);
    display: flex;
    flex-direction: column;
    overflow-y: auto;
    overflow-x: hidden;
  }

  .sidebar-logo {
    padding: 1.5rem 1.25rem 1.25rem;
    border-bottom: 1px solid rgba(255,255,255,0.08);
  }

  .sidebar-logo .brand {
    font-family: var(--mono);
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    color: var(--gold);
  }

  .sidebar-logo .subtitle {
    font-size: 0.7rem;
    opacity: 0.4;
    margin-top: 0.15rem;
  }

  .sidebar-section {
    padding: 1rem 0;
  }

  .sidebar-section-label {
    padding: 0.25rem 1.25rem 0.5rem;
    font-family: var(--mono);
    font-size: 0.6rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    opacity: 0.35;
  }

  .nav-item {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    padding: 0.6rem 1.25rem;
    font-size: 0.825rem;
    color: rgba(245,243,238,0.65);
    text-decoration: none;
    transition: all 0.15s;
    border-left: 2px solid transparent;
    cursor: pointer;
  }

  .nav-item:hover {
    color: var(--paper);
    background: rgba(255,255,255,0.05);
  }

  .nav-item.active {
    color: var(--paper);
    border-left-color: var(--gold);
    background: rgba(201,168,76,0.08);
  }

  .nav-icon {
    width: 16px;
    text-align: center;
    opacity: 0.8;
    flex-shrink: 0;
    font-size: 0.9rem;
  }

  .sidebar-footer {
    margin-top: auto;
    padding: 1rem 1.25rem;
    border-top: 1px solid rgba(255,255,255,0.08);
  }

  .user-info {
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }

  .user-avatar {
    width: 28px;
    height: 28px;
    border-radius: 50%;
    background: var(--accent2);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.7rem;
    font-weight: 600;
    color: white;
    flex-shrink: 0;
  }

  .user-name { font-size: 0.8rem; font-weight: 500; }
  .user-role { font-size: 0.7rem; opacity: 0.4; }

  .btn-logout {
    margin-top: 0.75rem;
    width: 100%;
    padding: 0.5rem;
    background: transparent;
    border: 1px solid rgba(255,255,255,0.15);
    color: rgba(245,243,238,0.5);
    border-radius: 5px;
    font-size: 0.75rem;
    font-family: var(--sans);
    cursor: pointer;
    transition: all 0.15s;
  }

  .btn-logout:hover { background: rgba(255,255,255,0.08); color: var(--paper); }

  /* ── MAIN CONTENT ── */
  .main {
    overflow-y: auto;
    display: flex;
    flex-direction: column;
  }

  .top-bar {
    position: sticky;
    top: 0;
    z-index: 10;
    background: var(--paper);
    border-bottom: 1px solid var(--border);
    padding: 0.875rem 1.75rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
  }

  .page-title {
    font-size: 1rem;
    font-weight: 600;
    letter-spacing: -0.01em;
  }

  .page-subtitle {
    font-size: 0.75rem;
    color: var(--gray);
    margin-top: 0.1rem;
  }

  .top-actions { display: flex; align-items: center; gap: 0.75rem; }

  .content-area {
    padding: 1.75rem;
    flex: 1;
  }

  /* ── CARDS ── */
  .card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 8px;
    box-shadow: var(--shadow);
  }

  .card-header {
    padding: 1rem 1.25rem 0.75rem;
    border-bottom: 1px solid var(--border);
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
  }

  .card-title {
    font-size: 0.825rem;
    font-weight: 600;
    letter-spacing: -0.01em;
  }

  .card-body { padding: 1.25rem; }

  /* ── STAT CARDS ── */
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 1rem;
    margin-bottom: 1.5rem;
  }

  .stat-card {
    background: var(--white);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1.25rem;
    box-shadow: var(--shadow);
  }

  .stat-label {
    font-family: var(--mono);
    font-size: 0.65rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--gray);
    margin-bottom: 0.5rem;
  }

  .stat-value {
    font-size: 1.6rem;
    font-weight: 600;
    letter-spacing: -0.03em;
    line-height: 1;
  }

  .stat-value.positive { color: var(--green); }
  .stat-value.negative { color: var(--red); }
  .stat-value.neutral { color: var(--ink); }
  .stat-value.accent { color: var(--accent); }

  .stat-meta {
    font-size: 0.7rem;
    color: var(--gray);
    margin-top: 0.4rem;
  }

  /* ── BUTTONS ── */
  .btn {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    padding: 0.55rem 1rem;
    border-radius: 6px;
    font-family: var(--sans);
    font-size: 0.8rem;
    font-weight: 500;
    cursor: pointer;
    border: none;
    transition: all 0.15s;
    text-decoration: none;
    white-space: nowrap;
  }

  .btn-primary { background: var(--ink); color: var(--paper); }
  .btn-primary:hover { background: var(--accent); }

  .btn-secondary { background: var(--cream); color: var(--ink); border: 1px solid var(--border); }
  .btn-secondary:hover { background: var(--border); }

  .btn-success { background: var(--green); color: white; }
  .btn-danger { background: var(--red); color: white; }
  .btn-sm { padding: 0.35rem 0.7rem; font-size: 0.75rem; }

  .btn:disabled { opacity: 0.5; cursor: not-allowed; }

  /* ── BADGES ── */
  .badge {
    display: inline-flex;
    align-items: center;
    padding: 0.2rem 0.55rem;
    border-radius: 4px;
    font-family: var(--mono);
    font-size: 0.65rem;
    font-weight: 500;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    white-space: nowrap;
  }

  .badge-green { background: var(--green-light); color: #15803d; }
  .badge-red { background: var(--red-light); color: var(--red); }
  .badge-yellow { background: #fefce8; color: #854d0e; }
  .badge-blue { background: var(--blue-light); color: var(--blue); }
  .badge-gray { background: #f3f4f6; color: var(--gray); }

  /* ── TABLE ── */
  .table-wrap { overflow-x: auto; }

  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.8rem;
  }

  thead th {
    padding: 0.6rem 0.875rem;
    text-align: left;
    font-family: var(--mono);
    font-size: 0.65rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--gray);
    border-bottom: 1px solid var(--border);
    background: var(--paper);
    white-space: nowrap;
  }

  tbody td {
    padding: 0.7rem 0.875rem;
    border-bottom: 1px solid #f3f0e8;
    vertical-align: middle;
  }

  tbody tr:hover { background: #fafaf7; }
  tbody tr:last-child td { border-bottom: none; }

  .amount-positive { color: var(--green); font-weight: 500; font-family: var(--mono); }
  .amount-negative { color: var(--red); font-weight: 500; font-family: var(--mono); }
  .amount-neutral { font-family: var(--mono); }

  /* ── FORMS ── */
  .form-group { margin-bottom: 1rem; }

  .form-group label {
    display: block;
    font-family: var(--mono);
    font-size: 0.65rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--gray);
    margin-bottom: 0.4rem;
  }

  .form-group input,
  .form-group select,
  .form-group textarea {
    width: 100%;
    padding: 0.65rem 0.875rem;
    border: 1.5px solid var(--border);
    background: var(--white);
    font-family: var(--sans);
    font-size: 0.85rem;
    color: var(--ink);
    border-radius: 6px;
    transition: border-color 0.2s;
    outline: none;
  }

  .form-group input:focus,
  .form-group select:focus,
  .form-group textarea:focus {
    border-color: var(--accent);
    box-shadow: 0 0 0 3px rgba(26,71,42,0.08);
  }

  /* ── TOAST NOTIFICATIONS ── */
  .toast-container {
    position: fixed;
    bottom: 1.5rem;
    right: 1.5rem;
    z-index: 9999;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }

  .toast {
    padding: 0.75rem 1rem;
    background: var(--ink);
    color: var(--paper);
    border-radius: 6px;
    font-size: 0.8rem;
    box-shadow: var(--shadow-md);
    animation: slideUp 0.2s ease;
    max-width: 320px;
  }

  .toast.success { background: var(--green); }
  .toast.error { background: var(--red); }
  .toast.warning { background: #d97706; }

  @keyframes slideUp {
    from { transform: translateY(8px); opacity: 0; }
    to { transform: translateY(0); opacity: 1; }
  }

  /* ── EMPTY STATE ── */
  .empty-state {
    text-align: center;
    padding: 3rem 1rem;
    color: var(--gray);
  }

  .empty-state .icon { font-size: 2.5rem; margin-bottom: 0.75rem; opacity: 0.4; }
  .empty-state p { font-size: 0.85rem; }

  /* ── LOADING ── */
  .loading {
    display: inline-block;
    width: 14px;
    height: 14px;
    border: 2px solid rgba(255,255,255,0.3);
    border-top-color: white;
    border-radius: 50%;
    animation: spin 0.6s linear infinite;
  }

  @keyframes spin { to { transform: rotate(360deg); } }

  /* ── UTILITIES ── */
  .grid-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; }
  .grid-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1rem; }
  .flex { display: flex; }
  .flex-center { display: flex; align-items: center; justify-content: center; }
  .gap-1 { gap: 0.5rem; }
  .gap-2 { gap: 1rem; }
  .mb-1 { margin-bottom: 0.5rem; }
  .mb-2 { margin-bottom: 1rem; }
  .mb-3 { margin-bottom: 1.5rem; }
  .text-sm { font-size: 0.75rem; }
  .text-muted { color: var(--gray); }
  .text-mono { font-family: var(--mono); }
  .font-semibold { font-weight: 600; }
</style>
</head>
<body>
<div class="app">

  <!-- ── SIDEBAR ── -->
  <aside class="sidebar">
    <div class="sidebar-logo">
      <div class="brand">BPO Financeiro</div>
      <div class="subtitle">Sistema de Conciliação</div>
    </div>

    <div class="sidebar-section">
      <div class="sidebar-section-label">Principal</div>
      <a href="/dashboard" class="nav-item {% if request.path == '/dashboard' %}active{% endif %}">
        <span class="nav-icon">◈</span> Dashboard
      </a>
      <a href="/conciliacao" class="nav-item {% if request.path == '/conciliacao' %}active{% endif %}">
        <span class="nav-icon">⇄</span> Conciliação
      </a>
      <a href="/importar" class="nav-item {% if request.path == '/importar' %}active{% endif %}">
        <span class="nav-icon">↑</span> Importar Extrato
      </a>
    </div>

    <div class="sidebar-section">
      <div class="sidebar-section-label">Financeiro</div>
      <a href="/lancamentos" class="nav-item {% if request.path == '/lancamentos' %}active{% endif %}">
        <span class="nav-icon">≡</span> Lançamentos
      </a>
    </div>

    <div class="sidebar-footer">
      <div class="user-info">
        <div class="user-avatar">{{ (usuario_nome or 'U')[0] | upper }}</div>
        <div>
          <div class="user-name">{{ usuario_nome or 'Usuário' }}</div>
          <div class="user-role">Operador</div>
        </div>
      </div>
      <button class="btn-logout" onclick="window.location='/logout'">Sair</button>
    </div>
  </aside>

  <!-- ── MAIN ── -->
  <main class="main">
    {% block content %}{% endblock %}
  </main>

</div>

<!-- Toast container para notificações -->
<div class="toast-container" id="toast-container"></div>

<script>
  // ── Utilitários globais ─────────────────────────────────
  
  function toast(msg, tipo = 'info', duracao = 3000) {
    const container = document.getElementById('toast-container');
    const el = document.createElement('div');
    el.className = `toast ${tipo}`;
    el.textContent = msg;
    container.appendChild(el);
    setTimeout(() => el.remove(), duracao);
  }

  function formatMoeda(valor) {
    if (valor === null || valor === undefined) return '—';
    return new Intl.NumberFormat('pt-BR', {
      style: 'currency', currency: 'BRL'
    }).format(valor);
  }

  function formatData(data) {
    if (!data) return '—';
    const d = new Date(data + 'T12:00:00');
    return d.toLocaleDateString('pt-BR');
  }

  function classeValor(valor) {
    if (valor > 0) return 'amount-positive';
    if (valor < 0) return 'amount-negative';
    return 'amount-neutral';
  }

  async function apiFetch(url, opcoes = {}) {
    try {
      const resp = await fetch(url, {
        headers: { 'Content-Type': 'application/json' },
        ...opcoes,
        body: opcoes.body ? JSON.stringify(opcoes.body) : undefined,
      });
      
      if (resp.status === 401) {
        window.location = '/login';
        return null;
      }
      
      const data = await resp.json();
      
      if (!resp.ok) {
        throw new Error(data.erro || `Erro ${resp.status}`);
      }
      
      return data;
    } catch (e) {
      toast(e.message || 'Erro de conexão', 'error');
      throw e;
    }
  }
</script>

{% block scripts %}{% endblock %}
</body>
</html>
