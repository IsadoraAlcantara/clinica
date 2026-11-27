from rest_framework import serializers
from .models import (
    Estado,
    Cidade,
    Bairro,
    Endereco,
    Telefone,
    Usuario,
    UsuarioTelefone,
    Paciente,
    ProfissionalSaude,
    Especialidade,
    EspecialidadeUsuario,
    Convenio,
    PlanoSaude,
    PlanoPaciente,
    Sala,
    Equipamento,
    Tratamento,
    Consulta,
    Prescricao,
    Medicamento,
    PrescicaoMedicamento,
    TipoExame,
    Exame,
)


# --- Localização ---
class EstadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estado
        fields = "__all__"


class CidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cidade
        fields = "__all__"


class BairroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Bairro
        fields = "__all__"


class EnderecoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Endereco
        fields = "__all__"


# --- Utilizadores e Contactos ---
class TelefoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Telefone
        fields = "__all__"


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = "__all__"


class UsuarioTelefoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = UsuarioTelefone
        fields = "__all__"


class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = "__all__"


class ProfissionalSaudeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProfissionalSaude
        fields = "__all__"


class EspecialidadeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Especialidade
        fields = "__all__"


class EspecialidadeUsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = EspecialidadeUsuario
        fields = "__all__"


# --- Convénios e Planos de Saúde ---
class ConvenioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Convenio
        fields = "__all__"


class PlanoSaudeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanoSaude
        fields = "__all__"


class PlanoPacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlanoPaciente
        fields = "__all__"


# --- Infraestrutura da Clínica ---
class SalaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Sala
        fields = "__all__"


class EquipamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipamento
        fields = "__all__"


# --- Atendimentos, Prescrições e Exames ---
class TratamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tratamento
        fields = "__all__"


class ConsultaSerializer(serializers.ModelSerializer):
    # Deixe o MySQL validar o código do plano no trigger. Um campo de relação
    # padrão do DRF rejeitaria códigos inexistentes antes do INSERT chegar ao banco.
    cod_plano_saude = serializers.IntegerField(source="cod_plano_saude_id")

    class Meta:
        model = Consulta
        fields = "__all__"
        extra_kwargs = {
            "data_hora_cria_agendamento": {"required": False, "allow_null": True},
            "agenda_status": {"required": False, "allow_null": True},
            "cod_tratamento": {"required": False, "allow_null": True},
        }


class PrescricaoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Prescricao
        fields = "__all__"


class MedicamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicamento
        fields = "__all__"


class PrescicaoMedicamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = PrescicaoMedicamento
        fields = "__all__"


class TipoExameSerializer(serializers.ModelSerializer):
    class Meta:
        model = TipoExame
        fields = "__all__"


class ExameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exame
        fields = "__all__"
