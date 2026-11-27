# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Bairro(models.Model):
    nome_bairro = models.CharField(max_length=100)
    cod_bairro = models.AutoField(primary_key=True)
    cod_cidade = models.ForeignKey('Cidade', models.DO_NOTHING, db_column='cod_cidade')

    class Meta:
        managed = False
        db_table = 'bairro'


class Cidade(models.Model):
    cod_cidade = models.AutoField(primary_key=True)
    nome_cidade = models.CharField(max_length=100)
    cod_estado = models.ForeignKey('Estado', models.DO_NOTHING, db_column='cod_estado')

    class Meta:
        managed = False
        db_table = 'cidade'


class Consulta(models.Model):
    cod_consulta = models.AutoField(primary_key=True)
    data_hora_cria_agendamento = models.DateTimeField()
    tipo_atendimento = models.CharField(max_length=30)
    agenda_dia_hora_inicio = models.DateTimeField()
    agenda_status = models.CharField(max_length=30, blank=True, null=True)
    agenda_dia_hora_final = models.DateTimeField(blank=True, null=True)
    cod_especialidade = models.ForeignKey('Especialidade', models.DO_NOTHING, db_column='cod_especialidade')
    cod_sala = models.ForeignKey('Sala', models.DO_NOTHING, db_column='cod_sala')
    cod_plano_saude = models.ForeignKey('PlanoSaude', models.DO_NOTHING, db_column='cod_plano_saude', to_field='cod_plano_saude')
    cod_paciente = models.ForeignKey('Paciente', models.DO_NOTHING, db_column='cod_paciente', related_name='consulta_cod_paciente_set')
    cod_profissional = models.ForeignKey('ProfissionalSaude', models.DO_NOTHING, db_column='cod_profissional')
    hipotese_diagnostica = models.CharField(max_length=500, blank=True, null=True)
    exame_fisico_pdf = models.TextField(blank=True, null=True)
    diagnostico_definido = models.CharField(max_length=100, blank=True, null=True)
    valor_consulta = models.DecimalField(max_digits=10, decimal_places=2)
    ficha_anamnese_pdf = models.TextField(blank=True, null=True)
    descricao_consulta = models.CharField(max_length=500, blank=True, null=True)
    cod_tratamento = models.ForeignKey('Tratamento', models.DO_NOTHING, db_column='cod_tratamento')
    valor_total_exame_consulta = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'consulta'


class Convenio(models.Model):
    cod_convenio = models.AutoField(primary_key=True)
    registro_ans_convenio = models.CharField(max_length=20, blank=True, null=True)
    email_convenio = models.CharField(max_length=100, blank=True, null=True)
    telefone_convenio = models.CharField(max_length=30, blank=True, null=True)
    nome_convenio = models.CharField(max_length=100, blank=True, null=True)
    cnpj_convenio = models.CharField(max_length=18, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'convenio'


class Endereco(models.Model):
    nome_logradouro = models.CharField(max_length=100, blank=True, null=True)
    numero_endereco = models.CharField(max_length=10, blank=True, null=True)
    cod_endereco = models.AutoField(primary_key=True)
    cod_bairro = models.ForeignKey(Bairro, models.DO_NOTHING, db_column='cod_bairro')

    class Meta:
        managed = False
        db_table = 'endereco'


class Equipamento(models.Model):
    cod_equipamento = models.AutoField(primary_key=True)
    numero_serie = models.CharField(max_length=40)
    cod_sala = models.ForeignKey('Sala', models.DO_NOTHING, db_column='cod_sala')
    nome_equipamento = models.CharField(max_length=70)

    class Meta:
        managed = False
        db_table = 'equipamento'


class Especialidade(models.Model):
    cod_especialidade = models.AutoField(primary_key=True)
    nome_especialidade = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'especialidade'


class EspecialidadeUsuario(models.Model):
    cod_usuario = models.ForeignKey('ProfissionalSaude', models.DO_NOTHING, db_column='cod_usuario')
    cod_especialidade = models.ForeignKey(Especialidade, models.DO_NOTHING, db_column='cod_especialidade')
    rqe_profissional_saude = models.CharField(db_column='RQE_profissional_saude', max_length=20)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'especialidade_usuario'


class Estado(models.Model):
    cod_estado = models.AutoField(primary_key=True)
    nome_estado = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'estado'


class Exame(models.Model):
    cod_exame = models.IntegerField(primary_key=True)
    resultado_exame_pdf = models.TextField(blank=True, null=True)
    data_resultado_exame = models.DateField(blank=True, null=True)
    cod_consulta = models.ForeignKey(Consulta, models.DO_NOTHING, db_column='cod_consulta')
    cod_tipo_exame = models.ForeignKey('TipoExame', models.DO_NOTHING, db_column='cod_tipo_exame')

    class Meta:
        managed = False
        db_table = 'exame'


class Medicamento(models.Model):
    cod_medicamento = models.AutoField(primary_key=True)
    nome_medicamento = models.CharField(max_length=100)
    concentracao_medicamento = models.CharField(max_length=30, blank=True, null=True)
    via_administracao = models.CharField(max_length=30, blank=True, null=True)
    cuidado_nao_farmacologico = models.CharField(max_length=500, blank=True, null=True)
    forma_farmaceutica = models.CharField(max_length=30, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'medicamento'


class Paciente(models.Model):
    cod_usuario = models.OneToOneField('Usuario', models.DO_NOTHING, db_column='cod_usuario', primary_key=True)
    contato_emergencia = models.CharField(max_length=30)

    class Meta:
        managed = False
        db_table = 'paciente'


class PlanoPaciente(models.Model):
    # pk = models.CompositePrimaryKey('cod_usuario', 'cod_plano_saude')
    cod_plano_saude = models.ForeignKey('PlanoSaude', models.DO_NOTHING, db_column='cod_plano_saude')
    cod_usuario = models.ForeignKey(Paciente, models.DO_NOTHING, db_column='cod_usuario', primary_key=True,)
    carteirinha = models.CharField(unique=True, max_length=20)
    data_inicio = models.DateField()
    data_validade = models.DateField()

    class Meta:
        managed = False
        db_table = 'plano_paciente'
        unique_together = (('cod_usuario', 'cod_plano_saude'),)


class PlanoSaude(models.Model):
    nome_plano_saude = models.CharField(max_length=100)
    cod_plano_saude = models.AutoField(primary_key=True)
    percentual_cobertura_plano = models.DecimalField(max_digits=5, decimal_places=2, blank=True, null=True)
    cod_convenio = models.ForeignKey(Convenio, models.DO_NOTHING, db_column='cod_convenio')

    class Meta:
        managed = False
        db_table = 'plano_saude'


class PrescicaoMedicamento(models.Model):
    cod_medicamento = models.ForeignKey(Medicamento, models.DO_NOTHING, db_column='cod_medicamento')
    cod_prescricao = models.ForeignKey('Prescricao', models.DO_NOTHING, db_column='cod_prescricao')
    cuidado_especifico_paciente = models.CharField(max_length=500, blank=True, null=True)
    orientacao_uso = models.CharField(max_length=100, blank=True, null=True)
    duracao_tratamento = models.CharField(max_length=100, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'prescicao_medicamento'


class Prescricao(models.Model):
    cod_prescricao = models.AutoField(primary_key=True)
    data_receita = models.DateField()
    cod_consulta = models.ForeignKey(Consulta, models.DO_NOTHING, db_column='cod_consulta')
    cod_paciente = models.ForeignKey(Paciente, models.DO_NOTHING, db_column='cod_paciente')

    class Meta:
        managed = False
        db_table = 'prescricao'


class ProfissionalSaude(models.Model):
    cod_usuario = models.OneToOneField('Usuario', models.DO_NOTHING, db_column='cod_usuario', primary_key=True)
    crm_profissional_saude = models.CharField(db_column='CRM_profissional_saude', max_length=20)  # Field name made lowercase.
    data_inicio_clinica_usuario = models.DateField()
    percentual_repasse_profissional = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        managed = False
        db_table = 'profissional_saude'


class Sala(models.Model):
    andar_sala = models.CharField(max_length=20, blank=True, null=True)
    cod_sala = models.AutoField(primary_key=True)
    nome_sala = models.CharField(max_length=100, blank=True, null=True)
    numero_sala = models.CharField(max_length=10)

    class Meta:
        managed = False
        db_table = 'sala'


class Telefone(models.Model):
    numero_telefone = models.CharField(max_length=30)
    cod_telefone = models.AutoField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'telefone'


class TipoExame(models.Model):
    nome_tipo_exame = models.CharField(max_length=100)
    descricao_tipo_exame = models.CharField(max_length=500, blank=True, null=True)
    valor_padrao_tipo_exame = models.DecimalField(max_digits=10, decimal_places=2)
    cod_tipo_exame = models.IntegerField(primary_key=True)

    class Meta:
        managed = False
        db_table = 'tipo_exame'


class Tratamento(models.Model):
    cod_tratamento = models.AutoField(primary_key=True)
    status_tratamento = models.CharField(max_length=20)
    data_inicio_tratamento = models.DateField()
    descricao_tratamento = models.CharField(max_length=500, blank=True, null=True)
    data_fim_tratamento = models.DateField(blank=True, null=True)
    cod_paciente = models.ForeignKey(Paciente, models.DO_NOTHING, db_column='cod_paciente')

    class Meta:
        managed = False
        db_table = 'tratamento'


class Usuario(models.Model):
    cod_usuario = models.AutoField(primary_key=True)
    cpf_usuario = models.CharField(max_length=14)
    nome_usuario = models.CharField(max_length=100)
    sexo_usuario = models.CharField(max_length=1)
    email_usuario = models.CharField(max_length=100, blank=True, null=True)
    nascimento_usuario = models.DateField()
    data_cadastro_usuario = models.DateField()
    sobrenome_usuario = models.CharField(max_length=100)
    tipo_usuario = models.CharField(max_length=30)
    cod_endereco = models.ForeignKey(Endereco, models.DO_NOTHING, db_column='cod_endereco')

    class Meta:
        managed = False
        db_table = 'usuario'


class UsuarioTelefone(models.Model):
    cod_usuario = models.ForeignKey(Usuario, models.DO_NOTHING, db_column='cod_usuario')
    cod_telefone = models.ForeignKey(Telefone, models.DO_NOTHING, db_column='cod_telefone')
    tipo_telefone = models.CharField(max_length=30, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'usuario_telefone'
