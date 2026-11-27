from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    EstadoViewSet,
    CidadeViewSet,
    BairroViewSet,
    EnderecoViewSet,
    TelefoneViewSet,
    UsuarioViewSet,
    UsuarioTelefoneViewSet,
    PacienteViewSet,
    ProfissionalSaudeViewSet,
    EspecialidadeViewSet,
    EspecialidadeUsuarioViewSet,
    ConvenioViewSet,
    PlanoSaudeViewSet,
    PlanoPacienteViewSet,
    SalaViewSet,
    EquipamentoViewSet,
    TratamentoViewSet,
    ConsultaViewSet,
    PrescricaoViewSet,
    MedicamentoViewSet,
    PrescicaoMedicamentoViewSet,
    TipoExameViewSet,
    ExameViewSet,
)

router = DefaultRouter()
router.register(r"estados", EstadoViewSet)
router.register(r"cidades", CidadeViewSet)
router.register(r"bairros", BairroViewSet)
router.register(r"enderecos", EnderecoViewSet)
router.register(r"telefones", TelefoneViewSet)
router.register(r"usuarios", UsuarioViewSet)
router.register(r"usuarios-telefones", UsuarioTelefoneViewSet)
router.register(r"pacientes", PacienteViewSet)
router.register(r"profissionais-saude", ProfissionalSaudeViewSet)
router.register(r"especialidades", EspecialidadeViewSet)
router.register(r"especialidades-usuarios", EspecialidadeUsuarioViewSet)
router.register(r"convenios", ConvenioViewSet)
router.register(r"planos-saude", PlanoSaudeViewSet)
router.register(r"planos-pacientes", PlanoPacienteViewSet)
router.register(r"salas", SalaViewSet)
router.register(r"equipamentos", EquipamentoViewSet)
router.register(r"tratamentos", TratamentoViewSet)
router.register(r"consultas", ConsultaViewSet)
router.register(r"prescricoes", PrescricaoViewSet)
router.register(r"medicamentos", MedicamentoViewSet)
router.register(r"prescricoes-medicamentos", PrescicaoMedicamentoViewSet)
router.register(r"tipos-exames", TipoExameViewSet)
router.register(r"exames", ExameViewSet)

urlpatterns = [
    path("", include(router.urls)),
]
