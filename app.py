from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def evaluate_compliance(data):
    score = 0
    explanations = []
    max_points = 100
    if not data.get('company_name'):
        explanations.append('Falta el nombre de la empresa.')
    else:
        score += 5

    country = data.get('country')
    provider = data.get('provider')
    server_location = data.get('server_location')
    data_types = data.get('data_types', '')

    gdpr_applicable = country in ('Germany', 'France', 'Spain', 'Colombia') and country != 'United States' or data.get('processes_eu_data') == 'on' or server_location == 'EU'

    if server_location == 'EU' or country in ('Germany', 'France', 'Spain'):
        explanations.append('GDPR probablemente aplicable (datos o servidores en la UE).')
        if data.get('scc_or_transfer_mechanism') == 'on' or data.get('dpa_signed') == 'on':
            score += 20
        else:
            explanations.append('No se indicó mecanismo legal de transferencia internacional (SCC o DPA).')

    ley1581_applicable = country == 'Colombia' or 'Colomb' in data_types
    if ley1581_applicable:
        explanations.append('La Ley 1581 puede ser aplicable (empresa o datos colombianos).')
        if data.get('dpa_signed') == 'on' and data.get('breach_policy') == 'on':
            score += 20
        else:
            explanations.append('Falta DPA firmado y/o política de notificación de incidentes.')

    if data.get('iso27001') == 'on':
        score += 20
    else:
        explanations.append('No hay certificación ISO 27001 declarada.')

    if data.get('encryption_at_rest') == 'on' and data.get('encryption_in_transit') == 'on':
        score += 15
    else:
        explanations.append('Falta cifrado en tránsito y/o en reposo.')

    if data.get('backups_encrypted') == 'on' and data.get('backup_policy') == 'regular':
        score += 10
    else:
        explanations.append('Política de backup insuficiente (rewrite: se recomiendan backups regulares y cifrados).')

    if provider in ('AWS', 'Azure', 'GCP'):
        score += 5
    else:
        explanations.append('Proveedor no reconocido entre los principales (menos controles automáticos).')

    sensitive = any(k in data_types.lower() for k in ('health','salud','especial','sensit','credit','tarjeta','financ'))
    if sensitive:
        explanations.append('Se detectan tipos de datos sensibles; requiere medidas adicionales y posible limitación de transferencias.')
        score -= 5

    if server_location == 'US' and gdpr_applicable:
        explanations.append('Servidores en EE. UU. pueden requerir mecanismos adicionales para cumplir GDPR.')
        score -= 5

    score = max(0, min(100, score))

    if score >= 80:
        category = 'Cumple'
    elif score >= 50:
        category = 'Parcial'
    else:
        category = 'No cumple'

    explanations.insert(0, f'Puntuación: {score}/100 — Estado: {category}')

    return {
        'score': score,
        'category': category,
        'explanations': explanations
    }


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/evaluate', methods=['POST'])
def evaluate():
    data = request.json or request.form.to_dict()
    result = evaluate_compliance(data)
    return jsonify(result)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
