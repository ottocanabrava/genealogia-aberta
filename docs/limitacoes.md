# Limitações

- **O catálogo não está completo.** Muitas fontes estão como "não verificada": o endereço abriu, mas ninguém testou a pesquisa. Os cartórios estão todos na lista oficial, mas só alguns têm site conferido.
- **A checagem é por programa.** Site que recusa programa pode funcionar bem para você.
- **O programa não entende a história.** `validar` acha data impossível e prova faltando. Não sabe se você leu o nome certo.
- **Homônimo é sugestão.** `ga.py homonimos` compara nome, data e lugar. Quem decide é gente.
- **Privacidade tem limite.** `ga.py privacidade` acha nome completo, número e documento conhecido, mesmo com outro nome, se a cópia for idêntica. Foto fora de `docs/` só passa se for das inventadas do exemplo. Também acusa coincidência, como rua com o nome de um parente na lista de cartórios. Apelido solto ou foto com nome neutro pode escapar. Leia antes de publicar.
- **O Atlas não reconhece apelido.** Ele corta pessoa viva pela ficha e pelo nome completo. "O neto da Rita" passa. Rosto em foto também: olhe cada imagem antes de liberar.
- **O mapa é simples.** Mostra litoral e fronteira de hoje, não a divisão da época nem ruas.
- **O Atlas não tem senha.** Quem recebe o arquivo pode repassar.
- **A automação não passa por todo site.** Ela para em CAPTCHA, senha e pagamento, de propósito. Site que muda de desenho quebra o roteiro, e isso vira `falhou`, nunca "não existe".
- **Nada aqui vale como certidão ou parecer jurídico.**
