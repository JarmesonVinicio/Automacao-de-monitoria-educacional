import numpy as np
from flask import Flask, request, jsonify
import pandas as pd
import requests

app = Flask(__name__)

# Insira aqui o caminho real do seu arquivo original do World Bank
ARQUIVO_GRANDE_WB = "WB_EDSTATS_WIDEF.csv"
# Caminho fixo onde o n8n vai ler o resultado
ARQUIVO_FINAL_CSV = "C:/Users/ursod/.n8n-files/resultado_filtrado_educacao.csv"

@app.route('/filtrar', methods=['POST'])
def filtrar_dados():
    try:
        dados_recebidos = request.json
        pais_escolhido = dados_recebidos.get('pais')
        ano_escolhido = str(dados_recebidos.get('ano'))
        
        print(f"A processar filtragem otimizada para o Ano={ano_escolhido}...")
        
        # 1. Definimos os indicadores cruciais do desafio para isolar na memória
        # Isso impede que o Pandas tente processar milhões de linhas inúteis
        indicadores_chave = [
            "UIS: Total public expenditure on education as a percentage of GDP",
            "UIS: Youth literacy rate, population 15-24 years, both sexes (%)",
            "UIS: Net enrolment rate, primary education, both sexes (%)",
            "UIS: Adjusted gender parity index (GPIA), primary education enrolment"
        ]
        
        # 2. Carregamos o CSV usando chunks (pedaços) ou filtramos os indicadores principais
        # Lemos apenas as colunas necessárias para economizar ainda mais RAM
        colunas_texto = ['FREQ_LABEL', 'REF_AREA_LABEL', 'INDICATOR_LABEL', 'SEX_LABEL', 'AGE_LABEL', 'URBANISATION_LABEL', 'UNIT_MEASURE_LABEL']
        colunas_finais = colunas_texto + [ano_escolhido]
        
        # Carrega a tabela grande filtrando os indicadores para não estourar a RAM
        chunks = []
        for chunk in pd.read_csv(ARQUIVO_GRANDE_WB, usecols=colunas_finais, chunksize=50000, low_memory=False):
            # Filtra o chunk apenas pelos nossos indicadores alvo ou pelo país escolhido
            filtro = chunk['INDICATOR_LABEL'].isin(indicadores_chave) | (chunk['REF_AREA_LABEL'] == pais_escolhido)
            chunks.append(chunk[filtro])
            
        # Junta os pedaços leves processados
        df_filtrado = pd.concat(chunks, ignore_index=True)
        
        # 3. Salva o arquivo menor estável na pasta do n8n
        df_filtrado.to_csv(ARQUIVO_FINAL_CSV, index=False)
        print(f"Arquivo comparativo (otimizado) gerado com sucesso!")
        
        return jsonify({"status": "sucesso", "mensagem": "Dados comparativos processados."}), 200

    except Exception as e:
        print(f"Erro durante o processamento: {str(e)}")
        return jsonify({"status": "erro", "mensagem": str(e)}), 500

if __name__ == '__main__':
    print("Servidor Python Ativo! Aguardando chamados do n8n na porta 5000...")
    app.run(port=5000)
