import azure.functions as func
import json
import re

app = func.FunctionApp()

def validar_cpf(cpf: str) -> bool:
    # Remove caracteres não numéricos
    cpf = re.sub(r'[^0-9]', '', cpf)

    # CPF deve ter 11 dígitos
    if len(cpf) != 11:
        return False

    # Elimina CPFs com todos os dígitos iguais
    if cpf == cpf[0] * 11:
        return False

    # Validação dos dígitos verificadores
    for i in range(9, 11):
        soma = sum(int(cpf[num]) * ((i + 1) - num) for num in range(0, i))
        digito = ((soma * 10) % 11) % 10
        if digito != int(cpf[i]):
            return False

    return True


@app.route(route="validar-cpf", auth_level=func.AuthLevel.ANONYMOUS)
def validar_cpf_http(req: func.HttpRequest) -> func.HttpResponse:
    try:
        body = req.get_json()
        cpf = body.get("cpf")

        if not cpf:
            return func.HttpResponse(
                json.dumps({"erro": "CPF não informado"}),
                status_code=400,
                mimetype="application/json"
            )

        valido = validar_cpf(cpf)

        return func.HttpResponse(
            json.dumps({
                "cpf": cpf,
                "valido": valido
            }),
            status_code=200,
            mimetype="application/json"
        )

    except ValueError:
        return func.HttpResponse(
            json.dumps({"erro": "JSON inválido"}),
            status_code=400,
            mimetype="application/json"
        )
