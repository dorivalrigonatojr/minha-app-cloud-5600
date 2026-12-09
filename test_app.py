from app import app


def test_health():
    cliente = app.test_client()

    resposta = cliente.get('/health')

    assert resposta.status_code == 200

    dados = resposta.get_json()

    assert dados['status'] == 'erro'
    assert dados['aluno_id'] == 'aluno-5600'
