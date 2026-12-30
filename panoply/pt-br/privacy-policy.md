---
layout: panoply-doc
lang: pt-BR
title: "Política de privacidade do Panoply"
description: "O Panoply não coleta nada, não envia nada e não tem servidores. O que o app pode acessar no seu iPhone, e por quê."
permalink: /panoply/pt-br/privacy-policy/
---

# Política de privacidade do Panoply

**Em vigor desde:** 1º de junho de 2026
**Última atualização:** 29 de dezembro de 2026

Esta política explica como o Panoply trata as suas informações. O Panoply (“o app”, “nós”, “eu”) é publicado por Marcos Barbero, um desenvolvedor independente que trabalha sozinho. É um aplicativo para iOS distribuído na App Store da Apple.

Em resumo, o Panoply não coleta nada, não transmite nada e não tem servidores. A versão completa vem a seguir. Ela é uma tradução da [política em inglês]({{ site.baseurl }}/panoply/privacy-policy/).

## 1. Informações coletadas

**O Panoply não coleta, armazena, transmite nem compartilha nenhuma informação que identifique você.**

Mais especificamente, o Panoply não coleta:

- seu nome, e-mail, telefone, endereço ou ID Apple
- sua localização, suas coordenadas de GPS ou seu endereço IP
- seus contatos, eventos do calendário ou mensagens
- o identificador do seu aparelho (IDFA / IDFV), um identificador de publicidade ou qualquer outro que funcione entre apps
- em quais botões você toca, quais funções usa ou quanto tempo passa no app
- relatórios de falhas. O Panoply não inclui nenhum software de terceiros para isso. Os relatórios da própria Apple você liga ou desliga no aparelho, em Ajustes → Privacidade e Segurança → Análise e Melhorias.

## 2. Acesso aos seus dados

O Panoply pede acesso à fototeca do iOS:

- **Escolher fotos.** Quando você toca em “Escolher uma foto” ou em uma ferramenta, o iOS mostra o próprio seletor de fotos. É o seletor, e não o Panoply, que decide quais fotos aparecem. O Panoply só recebe as que você escolhe. Com o acesso limitado, o Panoply só vê as fotos que você autorizou.
- **Salvar o que você exporta (leitura e gravação).** Quando você toca em **Exportar carrossel**, **Salvar no álbum Panoply** ou **Exportar vídeo**, o Panoply salva o resultado em um álbum próprio chamado **“Panoply”** no Fotos. Para isso ele precisa ler e gravar, porque tem de encontrar esse álbum na sua fototeca e usá-lo de novo, em vez de criar outro a cada vez. O Panoply usa esse acesso **somente** para encontrar o próprio álbum e gravar nele. Ele não abre, analisa, indexa nem transmite nenhuma outra foto da sua fototeca. Se você der acesso limitado, tudo é salvo do mesmo jeito, mas pode não ficar dentro do álbum.

Você pode retirar esse acesso quando quiser em Ajustes → Panoply.

## 3. O que fica no aparelho

O Panoply guarda estes dados somente no seu aparelho:

- O formato de exportação que você escolheu (JPEG ou PNG), em `UserDefaults`, para o app lembrar na próxima vez. Fica no espaço privado do app e é apagado quando você o desinstala.
- O identificador do seu álbum “Panoply”, em `UserDefaults`, para que tudo o que você exporta vá para o mesmo álbum. É uma referência que só faz sentido no aparelho, também no espaço privado do app.
- Arquivos temporários dos quadros durante a exportação, na pasta `tmp/` do app. O iOS apaga esses arquivos automaticamente, e eles nunca saem do espaço do app.

O Panoply **não** mantém banco de dados, histórico nem arquivo de ajustes que possa ser exportado. Nada do que o Panoply grava sai do seu aparelho.

## 4. Assinaturas

O Panoply oferece uma assinatura **Premium** opcional, mensal ou anual, pela App Store da Apple. As assinaturas funcionam inteiramente pelo StoreKit, da Apple:

- O pagamento é entre você e a Apple. O Panoply nunca vê a sua forma de pagamento, o seu endereço de cobrança nem o e-mail do seu ID Apple.
- O StoreKit define no seu aparelho se você tem uma assinatura. O Panoply pergunta “esta pessoa tem o Premium?” e o StoreKit responde ali mesmo. O Panoply nunca consulta outro servidor para verificar.
- **Restaurar compras**, nos ajustes, chama `AppTransaction.refresh()`, da Apple. O pedido vai da Apple para a Apple.

O cancelamento e os reembolsos são feitos com o seu ID Apple, não pelo Panoply. “Como cancelar a assinatura”, nos ajustes, abre a página de assinaturas da Apple (`https://apps.apple.com/account/subscriptions`).

## 5. SDKs de terceiros

**O Panoply não inclui nenhum SDK de terceiros.** O app usa somente:

- Frameworks da Apple: `SwiftUI`, `PhotosUI`, `Photos`, `ImageIO`, `CoreGraphics`, `StoreKit`, `Foundation`, `Observation`.
- O código-fonte do próprio Panoply.

Não há SDK de análise, relatório de falhas, publicidade, atribuição, chat, suporte nem teste A/B.

## 6. Rede

O Panoply não faz nenhum pedido de rede no uso normal. Todo o corte acontece no aparelho. A única atividade de rede ligada ao app é:

- Pedidos à App Store e ao StoreKit, iniciados pelo StoreKit da Apple quando você usa a página do Premium ou toca em Restaurar compras. O Panoply não inicia, não encaminha e não altera esses pedidos.
- A atividade automática do iOS em segundo plano (avisos de atualização, verificação de recibos pela Apple etc.). O Panoply não a vê, e só o sistema operacional cuida dela.

## 7. Crianças

O Panoply não coleta conscientemente informações de ninguém, nem de crianças. O app não pergunta a idade porque não coleta nem trata nada que exija isso.

## 8. Mudanças nesta política

Se um dia o Panoply ganhar uma função que mude alguma afirmação deste documento, por exemplo relatórios de falhas opcionais que você tenha de aceitar expressamente, esta política será atualizada antes de a função sair, e a data de **Última atualização** no alto da página vai mudar.

Mudanças importantes também serão avisadas nas notas da versão na App Store.

## 9. Contato

Envie perguntas sobre esta política para **panoply@marcosbarbero.com**.

O endereço público da política em inglês é <https://marcosbarbero.github.io/docs/panoply/privacy-policy/>.
