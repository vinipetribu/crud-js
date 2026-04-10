const API = '/registros';

// ── Validação front-end ───────────────────────────────────────
function clearErrors() {
  ['nome', 'descricao', 'categoria', 'status'].forEach(f => {
    document.getElementById('f-' + f).classList.remove('has-error');
    document.getElementById('e-' + f).textContent = '';
  });
}

function showError(field, msg) {
  document.getElementById('f-' + field).classList.add('has-error');
  document.getElementById('e-' + field).textContent = msg;
}

function validate() {
  clearErrors();
  let ok = true;
  const nome      = document.getElementById('nome').value.trim();
  const descricao = document.getElementById('descricao').value.trim();
  const categoria = document.getElementById('categoria').value;
  const status    = document.querySelector('input[name="status"]:checked');

  if (nome.length < 3) {
    showError('nome', 'Nome obrigatório e mínimo de 3 caracteres.'); ok = false;
  }
  if (!descricao) {
    showError('descricao', 'Descrição obrigatória.'); ok = false;
  }
  if (!categoria) {
    showError('categoria', 'Selecione uma categoria.'); ok = false;
  }
  if (!status) {
    showError('status', 'Selecione um status.'); ok = false;
  }
  return ok;
}

// ── Toast ─────────────────────────────────────────────────────
let toastTimer;
function toast(msg, isError = false) {
  const el = document.getElementById('toast');
  el.textContent = msg;
  el.className = 'show' + (isError ? ' error' : '');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => el.className = '', 3000);
}

// ── API calls ─────────────────────────────────────────────────
async function listar() {
  try {
    const res  = await fetch(API);
    const data = await res.json();
    renderTable(data);
  } catch {
    toast('Não foi possível conectar ao backend.', true);
  }
}

async function submitForm() {
  if (!validate()) return;

  const id      = document.getElementById('edit-id').value;
  const payload = {
    nome:      document.getElementById('nome').value.trim(),
    descricao: document.getElementById('descricao').value.trim(),
    categoria: document.getElementById('categoria').value,
    status:    document.querySelector('input[name="status"]:checked').value,
  };
  const isEdit = !!id;
  const url    = isEdit ? `${API}/${id}` : API;
  const method = isEdit ? 'PUT' : 'POST';

  try {
    const res  = await fetch(url, {
      method,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });
    const data = await res.json();

    if (!res.ok) {
      const msgs = data.erros ? data.erros.join(' | ') : data.erro;
      toast('Erro: ' + msgs, true);
      return;
    }

    toast(isEdit ? 'Registro atualizado!' : 'Registro criado!');
    resetForm();
    listar();
  } catch {
    toast('Falha na requisição.', true);
  }
}

async function editar(id) {
  try {
    const res  = await fetch(`${API}/${id}`);
    const data = await res.json();

    document.getElementById('edit-id').value   = data.id;
    document.getElementById('nome').value      = data.nome;
    document.getElementById('descricao').value = data.descricao;
    document.getElementById('categoria').value = data.categoria;
    const radio = document.querySelector(`input[name="status"][value="${data.status}"]`);
    if (radio) radio.checked = true;
    document.getElementById('form-title').textContent = 'Editar registro';
  } catch {
    toast('Erro ao carregar registro.', true);
  }
}

async function excluir(id) {
  if (!confirm('Excluir este registro?')) return;
  try {
    await fetch(`${API}/${id}`, { method: 'DELETE' });
    toast('Registro excluído.');
    listar();
  } catch {
    toast('Erro ao excluir.', true);
  }
}

// ── Render ────────────────────────────────────────────────────
function renderTable(lista) {
  const tbody = document.getElementById('tbody');
  const empty = document.getElementById('empty');
  document.getElementById('count').textContent = lista.length;

  if (!lista.length) {
    tbody.innerHTML = '';
    empty.style.display = 'block';
    return;
  }
  empty.style.display = 'none';
  tbody.innerHTML = lista.map(r => `
    <tr>
      <td><strong>${esc(r.nome)}</strong></td>
      <td style="color:var(--muted);max-width:200px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${esc(r.descricao)}</td>
      <td><span class="cat-badge">${esc(r.categoria)}</span></td>
      <td><span class="status-badge status-${r.status}">${r.status}</span></td>
      <td>
        <div class="actions">
          <button class="btn-sm btn-edit"   onclick="editar('${r.id}')">editar</button>
          <button class="btn-sm btn-delete" onclick="excluir('${r.id}')">excluir</button>
        </div>
      </td>
    </tr>`).join('');
}

function esc(str) {
  return String(str)
    .replace(/&/g,'&amp;').replace(/</g,'&lt;')
    .replace(/>/g,'&gt;').replace(/"/g,'&quot;');
}

function resetForm() {
  clearErrors();
  document.getElementById('edit-id').value = '';
  document.getElementById('nome').value = '';
  document.getElementById('descricao').value = '';
  document.getElementById('categoria').value = '';
  document.querySelectorAll('input[name="status"]').forEach(r => r.checked = false);
  document.getElementById('form-title').textContent = 'Novo registro';
}

// Inicia
listar();
