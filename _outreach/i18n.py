"""First-contact email templates in English, French and Russian.

build.py fills them from leads_multilingual.json. The structure follows the Hebrew
email: one-off, asks permission, no call requested, a removal line, and the
equivalent of "פרסומת" at the start of the subject (section 30A).
"""

LANGS = {
    "en": {
        "label": "אנגלית",
        "from_name": "Shay Hirsch | Birkat Hanasi",
        "subject": "Advertisement | A quick question about {topic}",
        "proof": {
            "קליניקות": "For example, I built ClinicPal: a session calendar and patient files for therapy clinics, with a session summary that writes itself.",
            "משרדים": "For example, I built Klaser: a system that keeps all the documents for each case in one place, shows what's still missing and reminds whoever needs to complete it. It already works in English, French, Russian and Hebrew.",
            "default": "For example, I built LeadPal, a system for a network of mobile-phone dealers and shops: all the leads, deals and settlements in one place, with no spreadsheets and no chasing messages.",
        },
        "listed": {"site": "on your business's website", "directory": "in the {dir} directory"},
        "body": """{greet}

My name is Shay Hirsch and I live in Kfar Yona. I build custom software for small and medium-sized businesses, to take away the manual work that comes back every day.

{obs}

{proof} You can see more of the systems I've built at {site}.

I don't send a proposal without permission. If this is relevant, just reply "yes" and I'll send you 4–5 short questions about how things work for you today. Based on your answers, I'll build a mock-up of a system made for {fit} that you can open on your phone and try, with no obligation.

Thank you,
Shay Hirsch
Birkat Hanasi (ברכת הנשיא) · custom software for businesses
+972-53-331-9072 | {site}
88 Ahavat Adam St., Kfar Yona, Israel

---
You're receiving this email because this address is published {listed}. This is a one-time message: if you don't reply, I won't write again. To be removed, reply "remove".
""",
    },
    "fr": {
        "label": "צרפתית",
        "from_name": "Shay Hirsch | Birkat Hanasi",
        "subject": "Publicité | Une petite question sur {topic}",
        "proof": {
            "קליניקות": "Par exemple, j'ai créé ClinicPal : un agenda de séances et des dossiers patients pour les cabinets de soins, avec un compte rendu de séance qui se rédige tout seul.",
            "משרדים": "Par exemple, j'ai créé Klaser : un système qui réunit tous les documents de chaque dossier au même endroit, montre ce qui manque encore et relance la personne qui doit le compléter. Il fonctionne déjà en français, en anglais, en russe et en hébreu.",
            "default": "Par exemple, j'ai créé LeadPal, un système pour un réseau de revendeurs et de boutiques de téléphonie : tous les prospects, les ventes et les règlements au même endroit, sans tableurs et sans courir après les messages.",
        },
        "listed": {"site": "sur le site de votre entreprise", "directory": "dans l'annuaire {dir}"},
        "body": """{greet}

Je m'appelle Shay Hirsch et j'habite à Kfar Yona. Je développe des logiciels sur mesure pour les petites et moyennes entreprises, pour leur éviter le travail manuel qui revient chaque jour.

{obs}

{proof} D'autres systèmes que j'ai réalisés sont visibles sur {site}.

Je n'envoie pas de proposition sans votre accord. Si le sujet vous parle, répondez simplement « oui » et je vous enverrai 4 ou 5 questions courtes sur votre façon de travailler aujourd'hui. À partir de vos réponses, je construirai une maquette de système pensée pour {fit}, que vous pourrez ouvrir sur votre téléphone et essayer, sans engagement.

Merci,
Shay Hirsch
Birkat Hanasi (ברכת הנשיא) · logiciels sur mesure pour les entreprises
+972 53-331-9072 | {site}
88 rue Ahavat Adam, Kfar Yona, Israël

---
Vous recevez ce message car cette adresse est publiée {listed}. C'est un envoi unique : sans réponse de votre part, je ne vous écrirai plus. Pour ne plus rien recevoir, répondez « STOP ».
""",
    },
    "ru": {
        "label": "רוסית",
        "from_name": "Шай Хирш | Birkat Hanasi",
        "subject": "Реклама | Короткий вопрос про {topic}",
        "proof": {
            "קליניקות": "Например, я сделал ClinicPal: журнал приёмов и карты пациентов для частных практик, где краткий отчёт о встрече пишется сам.",
            "משרדים": "Например, я сделал Klaser: систему, в которой все документы по каждому делу собраны в одном месте, видно, чего ещё не хватает, и она сама напоминает тому, кто должен их донести. Она уже работает на русском, английском, французском и иврите.",
            "default": "Например, я сделал LeadPal — систему для сети дилеров и магазинов мобильной связи: все заявки, сделки и взаиморасчёты в одном месте, без таблиц Excel и без погони за сообщениями.",
        },
        "listed": {"site": "на сайте вашей компании", "directory": "в каталоге {dir}"},
        "body": """{greet}

Меня зовут Шай Хирш, я живу в Кфар-Йоне. Я разрабатываю программы под заказ для малого и среднего бизнеса, чтобы избавить владельцев от ручной работы, которая повторяется каждый день.

{obs}

{proof} Другие системы, которые я сделал, можно посмотреть на {site}.

Я не присылаю предложений без разрешения. Если это актуально, просто ответьте «да», и я пришлю 4–5 коротких вопросов о том, как у вас всё устроено сейчас. По вашим ответам я соберу демо-версию системы для {fit}: её можно открыть на телефоне и попробовать, ни к чему не обязываясь.

Спасибо,
Шай Хирш
Birkat Hanasi (ברכת הנשיא) · программы под заказ для бизнеса
+972-53-331-9072 | {site}
ул. Ахават Адам, 88, Кфар-Йона, Израиль

---
Вы получили это письмо, потому что этот адрес опубликован {listed}. Письмо разовое: если вы не ответите, я больше не напишу. Чтобы больше не получать писем, ответьте «удалить».
""",
    },
}
