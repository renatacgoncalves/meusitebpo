{% extends "base.html" %}
{% block title %}Conciliação — BPO Financeiro{% endblock %}

{% block content %}
<div class="top-bar">
  <div>
    <div class="page-title">Conciliação Bancária</div>
    <div class="page-subtitle">Compare extratos com lançamentos internos</div>
  </div>
  <div class="top-actions">
    <button class="btn btn-primary" id="btn-conciliar" onclick="executarConciliacao()">
      ⚡ Conciliar Automaticamente
    </button>
  </div>
</div>

<div class="content-area">

  <!-- Resumo da conciliação -->
  <div class="stats-grid mb-3" id="resumo-conciliacao" style="display:none">
    <div class="stat-card">
      <div class="stat-label">Automáticos</div>
      <div class="stat-value positive" id="res-auto">0</div>
      <div class="stat-meta">score ≥ 80%</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">Sugestões</div>
      <div class="stat-value accent" id="res-sug">0</div>
      <div class="stat-meta">aguardando confirmação</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">Não Conciliados</div>
      <div class="stat-value negative" id="res-nao">0</div>
      <div class="stat-meta">requerem atenção</div>
    </div>
    <div class="stat-card">
      <div class="stat-label">Total do Extrato</div>
      <div class="stat-value neutral" id="res-total">0</div>
      <div class="stat-meta">transações analisadas</div>
    </div>
  </div>

  <!-- Abas -->
  <div style="border-bottom:1px solid var(--border);margin-bottom:1.5rem;display:flex;gap:0">
    <button class="tab-btn active" id="tab-sugestoes" onclick="trocarAba('sugestoes')">
      Sugestões <span class="badge badge-yellow" id="cnt-sugestoes" style="margin-left:0.4rem">0</span>
    </button>
    <button class="tab-btn" id="tab-pendentes" onclick="trocarAba('pendentes')">
      Não Conciliados <span class="badge badge-red" id="cnt-pendentes" style="margin-left:0.4rem">0</span>
    </button>
    <button class="tab-btn" id="tab-conciliados" onclick="trocarAba('conciliados')">
      Conciliados <span class="badge badge-green" id="cnt-conciliados" style="margin-left:0.4rem">0</span>
    </button>
  </div>

  <!-- Conteúdo das abas -->
  <div id="painel-sugestoes">
    <div id="lista-sugestoes">
      <div class="empty-state card" style="border:none">
        <div class="icon">⇄</div>
        <p>Clique em <strong>"Conciliar Automaticamente"</strong> para analisar os extratos.</p>
      </div>
    </div>
  </div>

  <div id="painel-pendentes" style="display:none">
    <div id="lista-pendentes">
      <div class="empty-state">
        <div class="icon">✓</div>
        <p>Tudo conciliado! Nenhum item pendente.</p>
      </div>
    </div>
  </div>

  <div id="painel-conciliados" style="display:none">
    <div class="card">
      <div class="card-header">
        <div class="card-title">Transações Conciliadas</div>
      </div>
      <div class="table-wrap" id="tabela-conciliados">
        <div class="empty-state" style="padding:2rem">
          <div class="icon">✓</div>
          <p>Execute a conciliação para ver os resultados.</p>
        </div>
      </div>
    </div>
  </div>

</div>

<style>
  .tab-btn {
    padding: 0.6rem 1.25rem;
    background: transparent;
    border: none;
    border-bottom: 2px solid transparent;
    font-family: var(--sans);
    font-size: 0.825rem;
    font-weight: 500;
    color: var(--gray);
    cursor: pointer;
    transition: all 0.15s;
    display: flex;
    align-items: center;
    margin-bottom: -1px;
  }

  .tab-btn:hover { color: var(--ink); }
  .tab-btn.active { color: var(--ink); border-bottom-color: var(--ink); }

  .match-card {
    background: white;
    border: 1px solid var(--border);
    border-radius: 8px;
    margin-bottom: 0.875rem;
    overflow: hidden;
    box-shadow: var(--shadow);
  }

  .match-header {
    display: grid;
    grid-template-columns: 1fr auto 1fr auto;
    gap: 1rem;
    padding: 1rem 1.25rem;
    align-items: center;
  }

  .match-side {
    min-width: 0;
  }

  .match-side-label {
    font-family: var(--mono);
    font-size: 0.6rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--gray);
    margin-bottom: 0.25rem;
  }

  .match-desc {
    font-size: 0.85rem;
    font-weight: 500;
    white-space: nowrap;
    overflow: hidden;
    text-overflow: ellipsis;
  }

  .match-meta {
    font-size: 0.75rem;
    color: var(--gray);
    margin-top: 0.15rem;
  }

  .match-arrow {
    color: #ccc;
    font-size: 1.25rem;
    flex-shrink: 0;
  }

  .match-score {
    text-align: center;
    flex-shrink: 0;
  }

  .score-circle {
    width: 48px;
    height: 48px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-family: var(--mono);
    font-size: 0.75rem;
    font-weight: 600;
    border: 2px solid;
    margin: 0 auto 0.2rem;
  }

  .score-high { border-color: var(--green); color: var(--green); background: #f0fdf4; }
  .score-med { border-color: #d97706; color: #d97706; background: #fefce8; }
  .score-low { border-color: var(--gray); color: var(--gray); background: #f9fafb; }

  .match-actions {
    padding: 0.75rem 1.25rem;
    background: var(--paper);
    border-top: 1px solid var(--border);
    display: flex;
    gap: 0.5rem;
    justify-content: flex-end;
  }
</style>

{% endblock %}

{% block scripts %}
<script>
  let dadosConciliacao = null;

  function trocarAba(aba) {
    ['sugestoes','pendentes','conciliados'].forEach(a => {
      document.getElementById(`painel-${a}`).style.display = a === aba ? 'block' : 'none';
      document.getElementById(`tab-${a}`).classList.toggle('active', a === aba);
    });
  }

  // ── Executa conciliação automática ───────────────────────────────────
  async function executarConciliacao() {
    const btn = document.getElementById('btn-conciliar');
    btn.disabled = true;
    btn.innerHTML = '<span class="loading"></span> Analisando...';

    const resultado = await apiFetch('/api/conciliar', { method: 'POST', body: {} });
    
    btn.disabled = false;
    btn.textContent = '⚡ Conciliar Automaticamente';

    if (!resultado) return;

    dadosConciliacao = resultado;

    // Atualiza resumo
    document.getElementById('res-auto').textContent = resultado.automaticos;
    document.getElementById('res-sug').textContent = resultado.sugestoes;
    document.getElementById('res-nao').textContent = resultado.nao_conciliados;
    document.getElementById('res-total').textContent = resultado.total_extrato;
    document.getElementById('resumo-conciliacao').style.display = 'grid';

    // Atualiza contadores das abas
    document.getElementById('cnt-sugestoes').textContent = resultado.sugestoes;
    document.getElementById('cnt-pendentes').textContent = resultado.nao_conciliados;
    document.getElementById('cnt-conciliados').textContent = resultado.automaticos;

    // Renderiza listas
    renderizarSugestoes(resultado.detalhes.sugestoes);
    renderizarPendentes(resultado.detalhes.nao_conciliados);
    renderizarConciliados(resultado.detalhes.automaticos);

    const msg = `${resultado.automaticos} conciliados automaticamente, ${resultado.sugestoes} sugestões para revisar.`;
    toast(msg, resultado.automaticos > 0 ? 'success' : 'info');
  }

  function criarMatchCard(item, tipo) {
    const ext = item.extrato;
    const lanc = item.lancamento;
    const score = item.score;

    const scoreClass = score >= 80 ? 'score-high' : score >= 50 ? 'score-med' : 'score-low';

    const ladoLancamento = lanc ? `
      <div class="match-side">
        <div class="match-side-label">Lançamento Interno</div>
        <div class="match-desc">${lanc.descricao}</div>
        <div class="match-meta">${formatData(lanc.data_lancamento)} · ${formatMoeda(lanc.valor)}</div>
      </div>
    ` : `
      <div class="match-side">
        <div class="match-side-label">Lançamento Interno</div>
        <div class="match-desc" style="color:#ccc;font-style:italic">Sem match encontrado</div>
        <div class="match-meta">—</div>
      </div>
    `;

    const acoesHtml = tipo === 'sugestao' ? `
      <div class="match-actions">
        <button class="btn btn-sm btn-secondary" onclick="rejeitarSugestao(${ext.id})">✕ Rejeitar</button>
        <button class="btn btn-sm btn-success" onclick="aprovarSugestao(${ext.id}, ${lanc?.id})">✓ Confirmar Conciliação</button>
      </div>
    ` : tipo === 'pendente' ? `
      <div class="match-actions">
        <button class="btn btn-sm btn-secondary" onclick="conciliarManual(${ext.id})">Conciliar Manualmente</button>
        <span style="font-size:0.75rem;color:#999;display:flex;align-items:center">Nenhum lançamento compatível encontrado</span>
      </div>
    ` : `
      <div class="match-actions">
        <span style="font-size:0.75rem;color:#666;display:flex;align-items:center">✓ Conciliado automaticamente</span>
      </div>
    `;

    return `
      <div class="match-card">
        <div class="match-header">
          <div class="match-side">
            <div class="match-side-label">Extrato Bancário</div>
            <div class="match-desc">${ext.descricao}</div>
            <div class="match-meta">${formatData(ext.data_transacao)} · <span class="${classeValor(ext.valor)}">${formatMoeda(ext.valor)}</span></div>
          </div>
          <div class="match-arrow">→</div>
          ${ladoLancamento}
          <div class="match-score">
            <div class="score-circle ${scoreClass}">${Math.round(score)}%</div>
            <div style="font-size:0.65rem;color:#999">score</div>
          </div>
        </div>
        ${acoesHtml}
      </div>
    `;
  }

  function renderizarSugestoes(sugestoes) {
    const el = document.getElementById('lista-sugestoes');
    if (!sugestoes || sugestoes.length === 0) {
      el.innerHTML = `<div class="empty-state"><div class="icon">✓</div><p>Nenhuma sugestão pendente.</p></div>`;
      return;
    }
    el.innerHTML = sugestoes.map(s => criarMatchCard(s, 'sugestao')).join('');
  }

  function renderizarPendentes(pendentes) {
    const el = document.getElementById('lista-pendentes');
    if (!pendentes || pendentes.length === 0) {
      el.innerHTML = `<div class="empty-state"><div class="icon">✓</div><p>Tudo conciliado!</p></div>`;
      return;
    }
    el.innerHTML = pendentes.map(p => criarMatchCard(p, 'pendente')).join('');
  }

  function renderizarConciliados(auto) {
    const el = document.getElementById('tabela-conciliados');
    if (!auto || auto.length === 0) {
      el.innerHTML = `<div class="empty-state" style="padding:2rem"><div class="icon">✓</div><p>Nenhum item conciliado ainda.</p></div>`;
      return;
    }
    el.innerHTML = `<table>
      <thead><tr>
        <th>Data Extrato</th><th>Descrição Extrato</th><th>Valor</th>
        <th>Lançamento</th><th>Score</th>
      </tr></thead>
      <tbody>${auto.map(a => `<tr>
        <td class="text-mono text-sm">${formatData(a.extrato.data_transacao)}</td>
        <td style="font-size:0.8rem;max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${a.extrato.descricao}</td>
        <td class="${classeValor(a.extrato.valor)} text-mono text-sm">${formatMoeda(a.extrato.valor)}</td>
        <td style="font-size:0.8rem;max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${a.lancamento?.descricao || '—'}</td>
        <td><span class="badge badge-green">${Math.round(a.score)}%</span></td>
      </tr>`).join('')}</tbody>
    </table>`;
  }

  async function aprovarSugestao(extratoId, lancamentoId) {
    const resp = await apiFetch('/api/conciliar/aprovar', {
      method: 'POST',
      body: { extrato_id: extratoId, lancamento_id: lancamentoId }
    });
    if (resp?.sucesso) {
      toast('Conciliação confirmada!', 'success');
      executarConciliacao(); // recarrega
    }
  }

  function rejeitarSugestao(extratoId) {
    // Por ora apenas remove da lista visual
    toast('Sugestão rejeitada.', 'info');
    executarConciliacao();
  }

  function conciliarManual(extratoId) {
    toast('Conciliação manual: selecione o lançamento correspondente.', 'info');
    // TODO: abrir modal de seleção manual
  }
</script>
{% endblock %}
