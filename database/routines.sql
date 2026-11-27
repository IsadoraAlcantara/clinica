-- Rotinas demonstrativas fornecidas para o fluxo de agendamento.
-- Execute no schema clinica_v6 após preparar as tabelas e dados do banco.
-- A validade verifica apenas a associação e a data de expiração, conforme
-- a regra informada. O trigger também cria um tratamento quando necessário.

DROP FUNCTION IF EXISTS f_ValidarPlanoPaciente;

DELIMITER $$

CREATE FUNCTION f_ValidarPlanoPaciente(
    p_cod_paciente INT,
    p_cod_plano INT,
    p_data_consulta DATE
)
RETURNS BOOLEAN
READS SQL DATA
BEGIN
    RETURN EXISTS (
        SELECT 1
          FROM plano_paciente
         WHERE cod_usuario = p_cod_paciente
           AND cod_plano_saude = p_cod_plano
           AND data_validade >= p_data_consulta
    );
END$$

DELIMITER ;

DROP TRIGGER IF EXISTS trg_consulta_before_insert;

DELIMITER $$

CREATE TRIGGER trg_consulta_before_insert
BEFORE INSERT ON consulta
FOR EACH ROW
BEGIN
    IF NEW.cod_plano_saude IS NULL OR NOT f_ValidarPlanoPaciente(
        NEW.cod_paciente,
        NEW.cod_plano_saude,
        DATE(NEW.agenda_dia_hora_inicio)
    ) THEN
        SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'Erro: O plano de saúde do paciente está expirado ou não está vinculado a este paciente.';
    END IF;

    IF NEW.cod_tratamento IS NULL THEN
        INSERT INTO tratamento (
            status_tratamento,
            data_inicio_tratamento,
            cod_paciente
        ) VALUES (
            'Ativo',
            DATE(NEW.agenda_dia_hora_inicio),
            NEW.cod_paciente
        );
        SET NEW.cod_tratamento = LAST_INSERT_ID();
    END IF;

    IF NEW.data_hora_cria_agendamento IS NULL THEN
        SET NEW.data_hora_cria_agendamento = NOW();
    END IF;

    IF NEW.agenda_status IS NULL THEN
        SET NEW.agenda_status = 'Agendado';
    END IF;
END$$

DELIMITER ;
