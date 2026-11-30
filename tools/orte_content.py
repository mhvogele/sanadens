"""
Ortsspezifische Inhalte für Punkt 1 und 2 (alle fünf Seiten):
- Schwerpunkt-Abschnitt (zwischen Leistungen und Bewertungen)
- FAQ „Wo befindet sich die Praxis?“ und „Wie ist die Verkehrsanbindung?“ aus Sicht des Ortes
- eine zusätzliche, themenbezogene FAQ-Frage pro Ort

Fakten zur Bahn (geprüft, bahnhof.de / DB-Aushangfahrpläne):
- RE 9 Ulm – Augsburg hält in Günzburg, Burgau (Schwab) und Jettingen
- RB 78 Mittelschwabenbahn: Krumbach (Schwab) – Ichenhausen – Günzburg
- Bahnhof Jettingen: ca. 10 Gehminuten zur Praxis (Angabe der Praxis)
"""

ARROW = '<svg class="icon" aria-hidden="true"><use href="../lp-assets/img/sprite.svg#i-arrow"/></svg>'
BF = '<a href="https://sanadens.de/barrierefreie-praxis/">barrierefrei erreichbar</a>'
GZ = "im 2. OG des neu erbauten Gesundheitszentrums auf dem ehemaligen Erdt-Areal, direkt neben dem EDEKA"
BUS = "Direkt vor dem Gesundheitszentrum halten außerdem der Linienbus und der Flexibus."

CONTENT = {
    "burgau": {
        "lage": f"Unsere Praxis liegt in Jettingen-Scheppach, der direkten Nachbargemeinde von Burgau, {GZ}. Die Praxisräume sind bequem per Aufzug und {BF}.",
        "verkehr": f"Mit dem Auto sind Sie aus Burgau über die Landstraße oder über die A8-Ausfahrt 69 „Burgau/Jettingen-Scheppach“ in wenigen Minuten bei uns. Mit der Bahn fahren Sie mit dem Regional-Express RE 9 von Burgau (Schwab) eine Station bis Jettingen, vom Bahnhof sind es etwa 10 Gehminuten zur Praxis. {BUS}",
        "extra_q": "Wie oft ist eine professionelle Zahnreinigung sinnvoll?",
        "extra_a": 'Für die meisten Erwachsenen sind ein bis zwei Termine pro Jahr sinnvoll. Wer zu Zahnfleischentzündungen neigt, eine Zahnspange oder Implantate trägt, profitiert oft von kürzeren Abständen. Welcher Rhythmus zu Ihnen passt, besprechen wir nach der Untersuchung. Auf Wunsch erinnern wir Sie mit unserem <a href="https://sanadens.de/recall-service/">Recall-Service</a> rechtzeitig an den nächsten Termin.',
        "focus_eyebrow": "Vorsorge",
        "focus_h2": "Professionelle Zahnreinigung für Burgau",
        "focus_p": [
            "Auch bei gründlicher Pflege zu Hause bleiben an manchen Stellen Beläge zurück, etwa in den Zahnzwischenräumen oder am Zahnfleischrand. Bei der professionellen Zahnreinigung entfernen wir diese Beläge und Verfärbungen, polieren die Zahnoberflächen und tragen bei Bedarf Fluorid auf.",
            "Dazu zeigen wir Ihnen, wie Sie schwer erreichbare Stellen im Alltag einfacher pflegen. Regelmäßig durchgeführt, ist die Zahnreinigung eine unkomplizierte Maßnahme, um Zähne und Zahnfleisch langfristig gesund zu erhalten. Für Patientinnen und Patienten aus Burgau liegt die Praxis direkt am Weg, gleich neben dem EDEKA in Jettingen-Scheppach.",
        ],
        "focus_link": ("https://sanadens.de/l-zahnreinigung/", "Mehr zur professionellen Zahnreinigung"),
    },
    "guenzburg": {
        "lage": f"SanaDens liegt in Jettingen-Scheppach, östlich von Günzburg an der A8 zwischen Ulm und Augsburg. Die Praxis befindet sich {GZ}. Die Praxisräume sind bequem per Aufzug und {BF}.",
        "verkehr": f"Mit dem Auto fahren Sie von Günzburg über die A8 in Richtung Augsburg bis zur Ausfahrt 69 „Burgau/Jettingen-Scheppach“, von dort sind es nur noch wenige Minuten. Mit der Bahn verbindet der Regional-Express RE 9 Günzburg direkt mit Jettingen, die Fahrt dauert rund eine Viertelstunde. Vom Bahnhof Jettingen sind es etwa 10 Gehminuten zur Praxis. {BUS}",
        "extra_q": "Übernimmt die Krankenkasse die Kosten für Zahnersatz?",
        "extra_a": 'Gesetzlich Versicherte erhalten für Zahnersatz einen Festzuschuss ihrer Krankenkasse, der sich an der sogenannten Regelversorgung orientiert. Wer sein Bonusheft regelmäßig hat abstempeln lassen, bekommt einen höheren Zuschuss. Bevor wir mit der Behandlung beginnen, erhalten Sie von uns einen Heil- und Kostenplan, den Sie bei Ihrer Krankenkasse einreichen. So wissen Sie vorab, welcher Eigenanteil auf Sie zukommt. Informationen zur Ratenzahlung finden Sie auf unserer Seite zur <a href="https://sanadens.de/finanzierung/">Finanzierung</a>.',
        "focus_eyebrow": "Zahnersatz",
        "focus_h2": "Zahnersatz in einer Sitzung für Günzburg",
        "focus_p": [
            "Eine Krone oder ein Inlay muss nicht immer mehrere Termine und ein Provisorium bedeuten. In geeigneten Fällen fertigen wir Zahnersatz direkt in unserer Praxis: Statt eines herkömmlichen Abdrucks erfassen wir den Zahn mit einem digitalen Scan, gestalten die Versorgung passgenau am Bildschirm und setzen sie noch im selben Termin ein.",
            "Für Patientinnen und Patienten aus Günzburg bedeutet das einen Weg weniger. Ob Ihr Zahn für dieses Verfahren infrage kommt, klären wir bei einer Untersuchung und besprechen mit Ihnen auch die Alternativen.",
        ],
        "focus_link": ("https://sanadens.de/zahnersatz-eine-sitzung/", "Mehr zu Zahnersatz in einer Sitzung"),
    },
    "ichenhausen": {
        "lage": f"Unsere Praxis liegt in Jettingen-Scheppach, östlich von Ichenhausen, {GZ}. Die Praxisräume sind bequem per Aufzug und {BF}, auch mit Kinderwagen.",
        "verkehr": f"Mit dem Auto erreichen Sie uns von Ichenhausen über die Landstraße. Mit der Bahn fahren Sie mit der Mittelschwabenbahn (RB 78) von Ichenhausen nach Günzburg und steigen dort in den Regional-Express RE 9 nach Jettingen um. Vom Bahnhof Jettingen sind es etwa 10 Gehminuten zur Praxis. {BUS}",
        "extra_q": "Ab wann sollte mein Kind zum Zahnarzt?",
        "extra_a": 'Am besten, sobald der erste Milchzahn da ist, meist um den sechsten Lebensmonat. Die gesetzlichen Krankenkassen übernehmen zahnärztliche Früherkennungsuntersuchungen ab dem sechsten Lebensmonat. So gewöhnt sich Ihr Kind früh an die Praxis, und wir beraten Sie zur Pflege der Milchzähne. Mehr dazu auf unserer Seite zur <a href="https://sanadens.de/kinderzahnheilkunde/">Kinderzahnheilkunde</a>.',
        "focus_eyebrow": "Kinderzahnheilkunde",
        "focus_h2": "Zahnarzt für Kinder und Familien aus Ichenhausen",
        "focus_p": [
            "Ein entspannter erster Zahnarztbesuch legt den Grundstein dafür, dass Kinder auch später gern zur Kontrolle kommen. Deshalb gehen wir bei den Kleinsten behutsam vor: Wir erklären in kindgerechten Worten, was wir tun, lassen Instrumente in Ruhe anschauen und nehmen uns Zeit.",
            "Neben der Kontrolle der Milchzähne gehören die Anleitung zum richtigen Zähneputzen und die Beratung der Eltern zu Ernährung und Pflege dazu. So werden Vorsorgetermine für Familien aus Ichenhausen zur Routine.",
        ],
        "focus_link": ("https://sanadens.de/kinderzahnheilkunde/", "Mehr zur Kinderzahnheilkunde"),
    },
    "krumbach": {
        "lage": f"SanaDens liegt in Jettingen-Scheppach, nördlich von Krumbach im Landkreis Günzburg. Die Praxis befindet sich {GZ}. Die Praxisräume sind bequem per Aufzug und {BF}.",
        "verkehr": f"Mit dem Auto fahren Sie von Krumbach über die Landstraße nach Norden. Mit der Bahn bringt Sie die Mittelschwabenbahn (RB 78) von Krumbach (Schwab) über Ichenhausen nach Günzburg, dort steigen Sie in den Regional-Express RE 9 nach Jettingen um. Vom Bahnhof Jettingen sind es etwa 10 Gehminuten zur Praxis. {BUS}",
        "extra_q": "Kann ich zuerst nur zu einem Beratungsgespräch kommen?",
        "extra_a": "Ja. Sie können einen Termin vereinbaren, bei dem wir uns zunächst kennenlernen, Ihre Fragen beantworten und Ihre Zähne untersuchen, ohne dass behandelt wird. Erst wenn Sie sich gut informiert fühlen, planen wir gemeinsam die nächsten Schritte. Sagen Sie uns bei der Terminvereinbarung einfach Bescheid, dann planen wir ausreichend Zeit ein.",
        "focus_eyebrow": "Behandlung in Ruhe",
        "focus_h2": "Zahnmedizin mit Zeit für Ihre Fragen",
        "focus_p": [
            "Wer länger nicht beim Zahnarzt war, möchte vor allem wissen, was auf ihn zukommt. Deshalb beginnt bei uns jede Behandlung mit einer gründlichen Untersuchung und einem Gespräch, in dem wir die Befunde verständlich erklären und die möglichen Behandlungsschritte gemeinsam planen.",
            "Sie entscheiden, in welcher Reihenfolge und in welchem Tempo wir vorgehen. So finden auch Patientinnen und Patienten aus Krumbach, die den Zahnarztbesuch länger aufgeschoben haben, einen Einstieg, der zu ihnen passt.",
        ],
        "focus_link": ("https://sanadens.de/behandlung-von-angstpatienten/", "Mehr zur Behandlung von Angstpatienten"),
    },
    "zusmarshausen": {
        "lage": f"Unsere Praxis liegt in Jettingen-Scheppach, westlich von Zusmarshausen an der A8 in Richtung Ulm. Sie befindet sich {GZ}. Die Praxisräume sind bequem per Aufzug und {BF}.",
        "verkehr": f"Am schnellsten erreichen Sie uns von Zusmarshausen mit dem Auto: Über die A8 in Richtung Ulm fahren Sie bis zur Ausfahrt 69 „Burgau/Jettingen-Scheppach“. Der Bahnhof Jettingen liegt an der Strecke Augsburg–Ulm und wird vom Regional-Express RE 9 angefahren, von dort sind es etwa 10 Gehminuten zur Praxis. {BUS}",
        "extra_q": "Wie lange dauert eine Implantatbehandlung?",
        "extra_a": 'Nach dem Einsetzen braucht ein Implantat in der Regel einige Monate, um fest mit dem Knochen zu verwachsen. Danach wird die endgültige Krone, Brücke oder Prothese befestigt. Wie lange es in Ihrem Fall dauert, hängt unter anderem vom vorhandenen Knochen ab. Das klären wir vorab mit digitalem Röntgen und besprechen den Ablauf ausführlich mit Ihnen. Mehr dazu auf unserer Seite zu <a href="https://sanadens.de/implantante/">Implantaten</a>.',
        "focus_eyebrow": "Implantate",
        "focus_h2": "Implantate für Zusmarshausen und Umgebung",
        "focus_p": [
            "Ein Implantat ersetzt die Zahnwurzel und trägt eine Krone, eine Brücke oder eine Prothese. Damit lässt sich eine Lücke schließen, ohne die Nachbarzähne beschleifen zu müssen, und herausnehmbarer Zahnersatz bekommt festen Halt.",
            "Vor der Behandlung prüfen wir mit digitalem Röntgen, ob ausreichend Knochen vorhanden ist, und besprechen mit Ihnen anhand von Modellen, welche Versorgung für Ihre Situation geeignet ist und welche Alternativen es gibt. Für Patientinnen und Patienten aus Zusmarshausen ist die Praxis über die A8 gut erreichbar, auch für die Nachsorgetermine.",
        ],
        "focus_link": ("https://sanadens.de/implantante/", "Mehr zu Implantaten"),
    },
}


def focus_section(c):
    ps = "\n".join(f"          <p>{p}</p>" for p in c["focus_p"])
    href, label = c["focus_link"]
    return f'''<section class="focus" aria-labelledby="focus-title">
      <div class="wrap focus-grid">
        <div class="focus-head">
          <p class="eyebrow">{c["focus_eyebrow"]}</p>
          <h2 id="focus-title">{c["focus_h2"]}</h2>
          <span class="focus-line" aria-hidden="true"></span>
        </div>
        <div class="focus-text">
{ps}
          <a class="btn btn-hl" href="{href}">{label} {ARROW}</a>
        </div>
      </div>
    </section>'''


def extra_faq(c):
    return f'''<details class="faq-item" name="faq" id="faq-ort">
          <summary><h3>{c["extra_q"]}</h3><span class="faq-icon" aria-hidden="true"></span></summary>
          <div class="faq-answer"><p>{c["extra_a"]}</p></div>
        </details>'''
