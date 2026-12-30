---
layout: panoply-doc
lang: es
title: "Política de privacidad de Panoply"
description: "Panoply no recopila nada, no envía nada y no tiene servidores. A qué puede acceder la app en tu iPhone y por qué."
permalink: /panoply/es/privacy-policy/
---

# Política de privacidad de Panoply

**En vigor desde:** 1 de junio de 2026
**Última actualización:** 29 de diciembre de 2026

Esta política explica cómo trata Panoply tu información. Panoply («la app», «nosotros», «yo») la publica Marcos Barbero, un desarrollador independiente que trabaja solo. Es una aplicación para iOS que se distribuye en el App Store de Apple.

En resumen, Panoply no recopila nada, no transmite nada y no tiene servidores. A continuación va la versión completa, que es una traducción de la [política en inglés]({{ site.baseurl }}/panoply/privacy-policy/).

## 1. Información que se recopila

**Panoply no recopila, almacena, transmite ni comparte ningún dato que te identifique.**

En concreto, Panoply no recopila:

- tu nombre, correo electrónico, teléfono, dirección postal ni Apple ID
- tu ubicación, tus coordenadas GPS ni tu dirección IP
- tus contactos, eventos del calendario ni mensajes
- el identificador de tu dispositivo (IDFA / IDFV), un identificador de publicidad ni ningún otro que sirva entre apps
- qué botones tocas, qué funciones usas ni cuánto tiempo pasas en la app
- informes de fallos. Panoply no incluye ningún software de terceros para eso. Los informes propios de Apple los activas o desactivas tú en Ajustes → Privacidad y seguridad → Análisis y mejoras.

## 2. Acceso a tus datos

Panoply pide acceso a la fototeca de iOS:

- **Elegir fotos.** Cuando tocas «Elegir una foto» o una herramienta, iOS muestra su propio selector de fotos. Es el selector, y no Panoply, quien decide qué fotos se ven. Panoply solo recibe las que eliges expresamente. Si usas el acceso limitado, Panoply solo ve las fotos que has autorizado.
- **Guardar lo exportado (lectura y escritura).** Cuando tocas **Exportar carrusel**, **Guardar en el álbum de Panoply** o **Exportar vídeo**, Panoply guarda el resultado en un álbum propio llamado **«Panoply»** en tus Fotos. Para eso necesita leer y escribir, porque tiene que encontrar ese álbum en tu fototeca y volver a usarlo en lugar de crear uno nuevo cada vez. Panoply usa este acceso **solo** para encontrar su álbum y guardar en él. No abre, analiza, indexa ni transmite ninguna otra foto de tu fototeca. Si das acceso limitado, lo exportado se guarda igual, aunque quizá no quede dentro del álbum.

Puedes retirar este acceso cuando quieras en Ajustes → Panoply.

## 3. Lo que se guarda en el dispositivo

Panoply guarda estos datos solo en tu dispositivo:

- El formato de exportación que elegiste (JPEG o PNG), en `UserDefaults`, para recordarlo la próxima vez que abras la app. Está en el espacio privado de la app y se borra al desinstalarla.
- El identificador de tu álbum «Panoply», en `UserDefaults`, para que todo lo que exportas vaya al mismo álbum. Es una referencia que solo tiene sentido en tu dispositivo, también en el espacio privado de la app.
- Los archivos temporales de las piezas mientras se exportan, en la carpeta `tmp/` de la app. iOS los borra automáticamente y nunca salen del espacio de la app.

Panoply **no** mantiene ninguna base de datos, ningún historial ni ningún archivo de ajustes que se pueda exportar. Nada de lo que escribe Panoply sale de tu dispositivo.

## 4. Suscripciones

Panoply ofrece una suscripción **Premium** opcional, mensual o anual, a través del App Store de Apple. Las suscripciones funcionan por completo con StoreKit, el sistema de Apple:

- El pago es entre Apple y tú. Panoply nunca ve tu forma de pago, tu dirección de facturación ni el correo de tu Apple ID.
- StoreKit determina en tu dispositivo si tienes una suscripción. Panoply le pregunta «¿esta persona tiene Premium?» y StoreKit responde allí mismo. Panoply nunca consulta otro servidor para comprobarlo.
- **Restaurar compras**, en los ajustes, llama a `AppTransaction.refresh()` de Apple. La petición va de Apple a Apple.

La cancelación y los reembolsos se gestionan con tu Apple ID, no con Panoply. «Cómo cancelar la suscripción», en los ajustes, abre la página de suscripciones de Apple (`https://apps.apple.com/account/subscriptions`).

## 5. SDK de terceros

**Panoply no incluye ningún SDK de terceros.** La app solo usa:

- Frameworks de Apple: `SwiftUI`, `PhotosUI`, `Photos`, `ImageIO`, `CoreGraphics`, `StoreKit`, `Foundation`, `Observation`.
- El código fuente de la propia Panoply.

No hay ningún SDK de análisis, informes de fallos, publicidad, atribución, chat, soporte ni pruebas A/B.

## 6. Conexiones de red

Panoply no hace ninguna petición de red durante su uso normal. Todo el corte se hace en el dispositivo. La única actividad de red relacionada con la app es:

- Las peticiones al App Store y a StoreKit, que inicia el propio StoreKit de Apple cuando usas la página de Premium o tocas Restaurar compras. Panoply no las inicia, no las dirige ni las modifica.
- La actividad automática de iOS en segundo plano (avisos de actualización, comprobación de recibos de Apple, etc.). Panoply no la ve, y la gestiona solo el sistema operativo.

## 7. Menores

Panoply no recopila a sabiendas información de nadie, tampoco de menores. La app no pregunta la edad porque no recopila ni trata nada que lo requiera.

## 8. Cambios en esta política

Si Panoply incorpora alguna vez una función que cambie algo de lo que dice este documento, por ejemplo unos informes de fallos opcionales que tengas que aceptar expresamente, esta política se actualizará antes de que esa función salga, y cambiará la fecha de **Última actualización** al principio de la página.

Los cambios importantes se comunicarán también en las notas de la versión en el App Store.

## 9. Contacto

Puedes enviar tus preguntas sobre esta política a **panoply@marcosbarbero.com**.

La dirección pública de la política en inglés es <https://marcosbarbero.github.io/docs/panoply/privacy-policy/>.
