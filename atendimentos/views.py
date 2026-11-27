from django.db import DatabaseError, transaction
from rest_framework import status, viewsets
from rest_framework.response import Response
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
from .serializers import (
    EstadoSerializer,
    CidadeSerializer,
    BairroSerializer,
    EnderecoSerializer,
    TelefoneSerializer,
    UsuarioSerializer,
    UsuarioTelefoneSerializer,
    PacienteSerializer,
    ProfissionalSaudeSerializer,
    EspecialidadeSerializer,
    EspecialidadeUsuarioSerializer,
    ConvenioSerializer,
    PlanoSaudeSerializer,
    PlanoPacienteSerializer,
    SalaSerializer,
    EquipamentoSerializer,
    TratamentoSerializer,
    ConsultaSerializer,
    PrescricaoSerializer,
    MedicamentoSerializer,
    PrescicaoMedicamentoSerializer,
    TipoExameSerializer,
    ExameSerializer,
)


# --- Localização ---
class EstadoViewSet(viewsets.ModelViewSet):
    queryset = Estado.objects.all()
    serializer_class = EstadoSerializer


class CidadeViewSet(viewsets.ModelViewSet):
    queryset = Cidade.objects.all()
    serializer_class = CidadeSerializer


class BairroViewSet(viewsets.ModelViewSet):
    queryset = Bairro.objects.all()
    serializer_class = BairroSerializer


class EnderecoViewSet(viewsets.ModelViewSet):
    queryset = Endereco.objects.all()
    serializer_class = EnderecoSerializer


# --- Utilizadores e Contactos ---
class TelefoneViewSet(viewsets.ModelViewSet):
    queryset = Telefone.objects.all()
    serializer_class = TelefoneSerializer


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer


class UsuarioTelefoneViewSet(viewsets.ModelViewSet):
    queryset = UsuarioTelefone.objects.all()
    serializer_class = UsuarioTelefoneSerializer


class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer


class ProfissionalSaudeViewSet(viewsets.ModelViewSet):
    queryset = ProfissionalSaude.objects.all()
    serializer_class = ProfissionalSaudeSerializer


class EspecialidadeViewSet(viewsets.ModelViewSet):
    queryset = Especialidade.objects.all()
    serializer_class = EspecialidadeSerializer


class EspecialidadeUsuarioViewSet(viewsets.ModelViewSet):
    queryset = EspecialidadeUsuario.objects.all()
    serializer_class = EspecialidadeUsuarioSerializer


# --- Convénios e Planos de Saúde ---
class ConvenioViewSet(viewsets.ModelViewSet):
    queryset = Convenio.objects.all()
    serializer_class = ConvenioSerializer


class PlanoSaudeViewSet(viewsets.ModelViewSet):
    queryset = PlanoSaude.objects.all()
    serializer_class = PlanoSaudeSerializer


class PlanoPacienteViewSet(viewsets.ModelViewSet):
    queryset = PlanoPaciente.objects.all()
    serializer_class = PlanoPacienteSerializer


# --- Infraestrutura da Clínica ---
class SalaViewSet(viewsets.ModelViewSet):
    queryset = Sala.objects.all()
    serializer_class = SalaSerializer


class EquipamentoViewSet(viewsets.ModelViewSet):
    queryset = Equipamento.objects.all()
    serializer_class = EquipamentoSerializer


# --- Atendimentos, Prescrições e Exames ---
class TratamentoViewSet(viewsets.ModelViewSet):
    queryset = Tratamento.objects.all()
    serializer_class = TratamentoSerializer


class ConsultaViewSet(viewsets.ModelViewSet):
    queryset = Consulta.objects.all()
    serializer_class = ConsultaSerializer

    def create(self, request, *args, **kwargs):
        try:
            with transaction.atomic():
                return super().create(request, *args, **kwargs)
        except DatabaseError as exc:
            trigger_message = (
                "Erro: O plano de saúde do paciente está expirado ou não está vinculado a este paciente."
            )
            database_message = f"{exc} {exc.__cause__ or ''}"
            detail = (
                trigger_message
                if trigger_message in database_message
                else "Não foi possível salvar a consulta. Confira os códigos informados."
            )
            return Response(
                {"detail": detail},
                status=status.HTTP_400_BAD_REQUEST,
            )


class PrescricaoViewSet(viewsets.ModelViewSet):
    queryset = Prescricao.objects.all()
    serializer_class = PrescricaoSerializer


class MedicamentoViewSet(viewsets.ModelViewSet):
    queryset = Medicamento.objects.all()
    serializer_class = MedicamentoSerializer


class PrescicaoMedicamentoViewSet(viewsets.ModelViewSet):
    queryset = PrescicaoMedicamento.objects.all()
    serializer_class = PrescicaoMedicamentoSerializer


class TipoExameViewSet(viewsets.ModelViewSet):
    queryset = TipoExame.objects.all()
    serializer_class = TipoExameSerializer


class ExameViewSet(viewsets.ModelViewSet):
    queryset = Exame.objects.all()
    serializer_class = ExameSerializer
