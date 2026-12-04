import certifi

CONFIG = {
 "host": "gateway01.sa-east-1.prod.aws.tidbcloud.com",

    "port": 4000,                      # no TiDB a porta é 4000, não 3306

    "user": "4Uwd7s31frEuxqW.root",   # o prefixo vem antes do ponto

    "password": "UGl7Eu1GcB2VEGvF",     # ← a senha que a professora passa

    "database": "almox_caua_a_velho",       # ← o SEU banco (ex.: almox_ana)

    # A nuvem só aceita conexão segura: o certifi entrega o certificado

    "ssl_ca": certifi.where(),

    "ssl_verify_cert": True,

    "ssl_verify_identity": True,

}