<script setup>
import { reactive, ref } from 'vue'

const apiUrl = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api'
const localDateTime = new Date(Date.now() + 86400000)
localDateTime.setMinutes(localDateTime.getMinutes() - localDateTime.getTimezoneOffset())

const form = reactive({
  tipo_atendimento: 'Consulta',
  agenda_dia_hora_inicio: localDateTime.toISOString().slice(0, 16),
  cod_especialidade: 1,
  cod_sala: 1,
  cod_plano_saude: 1,
  cod_paciente: 1,
  cod_profissional: 41,
  valor_consulta: '150.00',
})
const saving = ref(false)
const error = ref('')
const saved = ref(null)

async function request(path, options) {
  const response = await fetch(`${apiUrl}${path}`, {
    ...options,
    headers: { 'Content-Type': 'application/json', ...options?.headers },
  })
  const data = await response.json().catch(() => ({}))
  if (!response.ok) throw new Error(data.detail || `Falha na API (${response.status})`)
  return data
}

async function createConsultation() {
  saving.value = true
  error.value = ''
  saved.value = null
  try {
    const created = await request('/consultas/', {
      method: 'POST',
      body: JSON.stringify({
        ...form,
        agenda_dia_hora_inicio: new Date(form.agenda_dia_hora_inicio).toISOString(),
        valor_consulta: String(form.valor_consulta),
        cod_tratamento: null,
        data_hora_cria_agendamento: null,
        agenda_status: null,
      }),
    })
    // Releia o registro para exibir os valores que o trigger gravou no MySQL.
    saved.value = await request(`/consultas/${created.cod_consulta}/`)
  } catch (e) {
    error.value = e.message
  } finally {
    saving.value = false
  }
}
</script>

<template>
  <main class="page">
    <header class="header">
      <span class="logo">CS</span>
      <div><strong>Clínica</strong><small>Demonstração de consulta</small></div>
    </header>

    <section class="card">
      <p class="eyebrow">AGENDAMENTO</p>
      <h1>Criar consulta</h1>
      <p class="intro">Preencha os dados da consulta. O MySQL valida o plano e completa os campos automáticos.</p>

      <form @submit.prevent="createConsultation">
        <label>Tipo de atendimento
          <input v-model="form.tipo_atendimento" required />
        </label>
        <label>Data e hora
          <input v-model="form.agenda_dia_hora_inicio" type="datetime-local" required />
        </label>
        <div class="grid">
          <label>Código do paciente
            <input v-model.number="form.cod_paciente" type="number" min="1" required />
          </label>
          <label>Código do plano
            <input v-model.number="form.cod_plano_saude" type="number" min="1" required />
          </label>
          <label>Código da especialidade
            <input v-model.number="form.cod_especialidade" type="number" min="1" required />
          </label>
          <label>Código da sala
            <input v-model.number="form.cod_sala" type="number" min="1" required />
          </label>
          <label>Código do profissional
            <input v-model.number="form.cod_profissional" type="number" min="1" required />
          </label>
          <label>Valor da consulta (R$)
            <input v-model="form.valor_consulta" type="number" min="0" step="0.01" required />
          </label>
        </div>

        <div class="auto-note">
          O trigger preenche data de criação e status, e cria um tratamento ativo.
        </div>
        <button type="submit" :disabled="saving">
          {{ saving ? 'Gravando…' : 'Criar consulta' }}
        </button>
      </form>

      <p v-if="error" class="message error">{{ error }}</p>
      <section v-if="saved" class="result">
        <h2>Consulta gravada</h2>
        <p>A função validou o plano pelo trigger trg_consulta_before_insert.</p>
        <dl>
          <dt>Código da consulta</dt><dd>{{ saved.cod_consulta }}</dd>
          <dt>Código do paciente</dt><dd>{{ saved.cod_paciente }}</dd>
          <dt>Tratamento criado</dt><dd>{{ saved.cod_tratamento }}</dd>
          <dt>Agendamento criado em</dt><dd>{{ saved.data_hora_cria_agendamento }}</dd>
          <dt>Status</dt><dd>{{ saved.agenda_status }}</dd>
        </dl>
      </section>
    </section>
  </main>
</template>
