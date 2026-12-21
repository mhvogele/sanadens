"""
Eigenständige Texte pro Ort (Hero, Leistungen, FAQ, Kontakt), damit sich die fünf Ortsseiten
nicht nur im Ortsnamen unterscheiden. Prüfen mit: python3 tools/pruefe-aehnlichkeit.py

Fakten (Anfahrt, Bahn, Parkplätze, Aufzug) sind auf allen Seiten gleich, nur die Formulierung ist eigenständig.
Schwerpunkt-Abschnitt und Zusatzfrage pro Ort stehen in orte_content.py.
"""
import re

_BOOK = "https://termin.teemer.de/calendar/E52763053EAFC8A92F50293CA57422AA"
_MAPS = "https://www.google.com/maps/search/?api=1&amp;query=SanaDens+Hauptstra%C3%9Fe+106+89343+Jettingen-Scheppach"
TEL = '<a href="tel:+4982253093633"><strong>08225/3093633</strong></a>'
BF = "https://sanadens.de/barrierefreie-praxis/"
ANGST = "https://sanadens.de/behandlung-von-angstpatienten/"
NEU = "https://sanadens.de/neupatienten/"


def book(label):
    return f'<a href="{_BOOK}" target="_blank" rel="noopener"><strong>{label}</strong></a>'


def link(href, label):
    return f'<a href="{href}">{label}</a>'


ADRESSE = (f'<p>Unsere Adresse:<br><a href="{_MAPS}" target="_blank" rel="noopener"><strong>SanaDens – Praxis für Zahnmedizin'
           "<br>Hauptstraße 106<br>89343 Jettingen-Scheppach</strong></a></p>")

# faq: (Frage, Antwort) in dieser Reihenfolge; "ORT" = Zusatzfrage aus orte_content.py
TEXTE = {
    "burgau": {
        "hero": "Für Patientinnen und Patienten aus Burgau liegt unsere Praxis gleich nebenan, in der Nachbargemeinde Jettingen-Scheppach. Neupatienten nehmen wir gerne auf, auch aus Unterknöringen, Oberknöringen, Limbach, Großanhausen und Kleinanhausen. Direkt am Gesundheitszentrum stehen 185 kostenlose Parkplätze.",
        "services": "Von der professionellen Zahnreinigung bis zum Zahnersatz in einer Sitzung: In unserer Praxis in Jettingen-Scheppach finden Patientinnen und Patienten aus Burgau ein breites Spektrum moderner Zahnmedizin unter einem Dach.",
        "faq_intro": "Das möchten Patientinnen und Patienten aus Burgau vor dem ersten Besuch am häufigsten wissen.",
        "faq": [
            ("Nehmt ihr Neupatienten auf?",
             f"Ja, wir nehmen {link(NEU, 'Neupatientinnen und Neupatienten')} aus Burgau und Umgebung auf. Für Ihren ersten Termin genügt ein kurzer Anruf unter {TEL} oder eine Buchung über unsere {book('Online-Terminbuchung')}. Beim ersten Besuch untersuchen wir Sie gründlich und besprechen in Ruhe, welche Behandlung für Sie sinnvoll ist."),
            ("In welchem Einzugsgebiet behandelt ihr Patienten?",
             "Burgau grenzt direkt an Jettingen-Scheppach, deshalb kommen viele unserer Patientinnen und Patienten von dort und aus den Ortsteilen Unterknöringen, Oberknöringen, Limbach, Großanhausen und Kleinanhausen. Auch aus Günzburg, Ichenhausen, Krumbach und Zusmarshausen sowie aus dem weiteren Raum zwischen Ulm und Augsburg sind Sie herzlich willkommen."),
            ("Wie bekommt man bei Ihnen einen Termin?",
             f"Am bequemsten über die {book('Online-Terminbuchungsfunktion')}. Lieber persönlich? Dann rufen Sie uns unter {TEL} an. Sie können uns auch per E-Mail oder über das Kontaktformular schreiben, wir melden uns umgehend bei Ihnen."),
            ("Wo befindet sich die Praxis?",
             f"Unsere Praxis liegt in Jettingen-Scheppach, der direkten Nachbargemeinde von Burgau, im 2. OG des neu erbauten Gesundheitszentrums auf dem ehemaligen Erdt-Areal, direkt neben dem EDEKA. Die Praxisräume sind bequem per Aufzug und {link(BF, 'barrierefrei erreichbar')}.</p>{ADRESSE[:-4]}"),
            ("Gibt es ausreichend Parkmöglichkeiten?",
             "Ja. Rund um das Gebäude stehen Ihnen 185 kostenlose Parkplätze zur Verfügung."),
            ("Wie ist die Verkehrsanbindung?",
             "Mit dem Auto fahren Sie von Burgau über die Landstraße oder nehmen die A8-Ausfahrt 69 „Burgau/Jettingen-Scheppach“. Mit der Bahn ist es im Regional-Express RE 9 ab Burgau (Schwab) nur eine Station bis Jettingen, vom Bahnhof laufen Sie etwa 10 Minuten. Linienbus und Flexibus halten direkt vor dem Gesundheitszentrum."),
            ("Was muss ich zum Termin mitbringen?",
             "Bitte bringen Sie Ihre elektronische Gesundheitskarte (eGK) zum Termin mit. Wenn Sie regelmäßig Medikamente einnehmen, benötigen wir den hausärztlich verordneten Medikamentenplan (falls vorhanden). Gute Laune und ein Lächeln sehen wir auch sehr gerne."),
            "ORT",
            ("Ich habe Angst vor dem Zahnarzt. Bin ich bei euch richtig?",
             f"Ja. Viele Menschen gehen mit einem mulmigen Gefühl zum Zahnarzt, und das ist völlig in Ordnung. Wir nehmen uns Zeit für ein erstes Gespräch, ohne dass gleich behandelt wird. Vor jedem Schritt erklären wir Ihnen, was wir vorhaben, und Sie bestimmen das Tempo. Mit einem vereinbarten Handzeichen können Sie die Behandlung jederzeit unterbrechen. Mehr dazu lesen Sie auf unserer Seite zur {link(ANGST, 'Behandlung von Angstpatienten')}."),
        ],
        "kontakt": [
            f"Ob Sie einen ersten Termin vereinbaren möchten, eine Frage zu einer Behandlung haben oder wissen möchten, welche Leistung zu Ihnen passt: Wir sind gerne für Sie da. Rufen Sie uns an, schreiben Sie uns eine E-Mail oder {book('buchen Sie Ihren Termin online')}.",
            "Von Burgau aus erreichen Sie unsere Praxis in rund 15 Minuten, über die Landstraße oder die A8-Ausfahrt 69 Burgau/Jettingen-Scheppach.",
        ],
    },
    "guenzburg": {
        "hero": "Sie kommen aus Günzburg und suchen eine neue Zahnarztpraxis? Über die A8 bis zur Ausfahrt 69 Burgau/Jettingen-Scheppach sind Sie schnell bei uns und parken kostenlos am Haus. Wir behandeln Neupatientinnen und Neupatienten aus der ganzen Stadt, von Deffingen, Denzingen und Leinheim über Nornheim und Reisensburg bis Riedhausen und Wasserburg.",
        "services": "Zahnersatz planen wir digital und setzen ihn in geeigneten Fällen noch im selben Termin ein. Dazu kommt für unsere Günzburger Patientinnen und Patienten alles, was eine moderne Zahnarztpraxis ausmacht, von der Vorsorge bis zum Implantat.",
        "faq_intro": "Kurze Antworten für alle, die aus Günzburg zu uns kommen.",
        "faq": [
            ("Nehmt ihr Neupatienten auf?",
             f"Gerne sogar. Wenn Sie in Günzburg wohnen oder arbeiten, können Sie sich jederzeit als {link(NEU, 'neue Patientin oder neuer Patient')} anmelden: im Internet über den {book('Online-Kalender')} oder telefonisch, Nummer {TEL}. Der erste Termin beginnt mit einer Untersuchung. Danach wissen Sie, ob etwas zu tun ist und welche Möglichkeiten es gibt."),
            ("In welchem Einzugsgebiet behandelt ihr Patienten?",
             "Aus Günzburg selbst und allen Stadtteilen: Deffingen, Denzingen, Leinheim, Nornheim, Reisensburg, Riedhausen und Wasserburg. Durch die Lage an der A8 erreichen uns außerdem Patientinnen und Patienten aus dem übrigen Landkreis und aus Richtung Ulm oder Augsburg ohne Umwege."),
            ("Wie bekommt man bei Ihnen einen Termin?",
             f"Freie Zeiten sehen Sie rund um die Uhr in unserem {book('Buchungskalender')} und wählen dort gleich den passenden aus. Wer lieber spricht, erreicht das Praxisteam während der Öffnungszeiten unter {TEL}. Für Fragen vorab reicht auch eine kurze E-Mail."),
            ("Wo befindet sich die Praxis?",
             f"Östlich von Günzburg, in Jettingen-Scheppach. Dort finden Sie SanaDens im Gesundheitszentrum neben dem EDEKA, das auf dem früheren Erdt-Areal neu gebaut wurde. Wir sind im zweiten Obergeschoss, ein Aufzug bringt Sie {link(BF, 'barrierefrei')} hinauf.</p>{ADRESSE[:-4]}"),
            ("Gibt es ausreichend Parkmöglichkeiten?",
             "Einen Parkplatz müssen Sie nicht lange suchen: Am Gesundheitszentrum gibt es 185 Stellplätze, und das Parken kostet nichts."),
            ("Wie ist die Verkehrsanbindung?",
             "Fahren Sie in Günzburg auf die A8 Richtung Augsburg und verlassen Sie die Autobahn an der Ausfahrt 69 „Burgau/Jettingen-Scheppach“. Ohne Auto geht es ebenso einfach: Der RE 9 bringt Sie in rund einer Viertelstunde ohne Umstieg nach Jettingen. Für den Weg vom Bahnhof planen Sie zehn Minuten zu Fuß ein, alternativ halten Linienbus und Flexibus vor dem Haus."),
            ("Was muss ich zum Termin mitbringen?",
             "Unverzichtbar ist die Versichertenkarte. Nehmen Sie dauerhaft Medikamente ein, hilft uns der Plan Ihrer Hausarztpraxis. Geht es um Zahnersatz, packen Sie am besten auch Ihr Bonusheft ein, denn davon hängt die Höhe des Kassenzuschusses ab."),
            "ORT",
            ("Ich habe Angst vor dem Zahnarzt. Bin ich bei euch richtig?",
             f"Auf jeden Fall, und Sie sind damit nicht allein. Sagen Sie uns am besten schon bei der Anmeldung Bescheid, dann planen wir mehr Zeit ein. Auf Wunsch lernen wir uns zunächst nur kennen. Während einer Behandlung reicht ein verabredetes Zeichen mit der Hand, und wir machen Pause. Wie wir dabei vorgehen, steht ausführlich auf der Seite {link(ANGST, 'für Angstpatienten')}."),
        ],
        "kontakt": [
            f"Noch unsicher, ob Zahnersatz in einer Sitzung für Sie infrage kommt, oder einfach Zeit für die nächste Kontrolle? Melden Sie sich bei uns, telefonisch, per E-Mail oder {book('direkt über den Online-Kalender')}.",
            "Ihr Weg aus Günzburg: A8 Richtung Augsburg, Ausfahrt 69 Burgau/Jettingen-Scheppach. Oder Sie nehmen den RE 9 bis Jettingen.",
        ],
    },
    "ichenhausen": {
        "hero": "Eine Praxis für die ganze Familie: Bei uns sind Kinder, Eltern und Großeltern aus Ichenhausen, Autenried, Deubach, Hochwang, Oxenbronn und Rieden an der Kötz gut aufgehoben. Wir haben Platz für neue Patienten. Sie finden uns östlich von Ichenhausen in Jettingen-Scheppach, der Parkplatz am Haus ist kostenlos.",
        "services": "Für Familien aus Ichenhausen bieten wir alles an einem Ort: die Kontrolle der Milchzähne für die Kleinen, Zahnreinigung, Füllungen und Zahnersatz für die Großen.",
        "faq_intro": "Was Familien aus Ichenhausen und den Stadtteilen uns oft fragen.",
        "faq": [
            ("Nehmt ihr Neupatienten auf?",
             f"Ja, einzelne Personen genauso wie ganze Familien. Rufen Sie uns an ({TEL}) oder nutzen Sie die {book('Terminbuchung im Internet')}. Möchten Sie mehrere Familienmitglieder anmelden, sagen Sie es uns am besten gleich am Telefon. Was beim ersten Besuch passiert, lesen Sie auf der Seite {link(NEU, 'für Neupatienten')}."),
            ("In welchem Einzugsgebiet behandelt ihr Patienten?",
             "Zu uns kommen Menschen aus Ichenhausen mit Autenried, Deubach, Hochwang, Oxenbronn und Rieden an der Kötz, ebenso aus den Städten und Gemeinden ringsum. Eine feste Grenze gibt es nicht: Entscheidend ist, dass der Weg für Sie und Ihre Kinder gut machbar ist."),
            ("Wie bekommt man bei Ihnen einen Termin?",
             f"Das geht abends auf dem Sofa, wenn die Kinder schlafen: Die {book('Buchung per Internet')} ist immer geöffnet. Tagsüber hilft Ihnen unser Team unter {TEL} weiter und findet eine Uhrzeit, die zu Kindergarten, Schule und Arbeit passt."),
            ("Wo befindet sich die Praxis?",
             f"In Jettingen-Scheppach, Hauptstraße 106. Orientieren Sie sich am EDEKA: Gleich daneben steht das neue Gesundheitszentrum auf dem ehemaligen Erdt-Areal, unsere Räume sind im 2. Stock. Mit dem Aufzug kommen Sie auch mit Kinderwagen {link(BF, 'barrierefrei nach oben')}.</p>{ADRESSE[:-4]}"),
            ("Gibt es ausreichend Parkmöglichkeiten?",
             "Ja, 185 Plätze, alle gebührenfrei und direkt am Gebäude. So ist der Weg auch mit kleinen Kindern kurz."),
            ("Wie ist die Verkehrsanbindung?",
             "Von Ichenhausen führt die Landstraße nach Jettingen-Scheppach, das ist mit dem Auto die einfachste Strecke. Mit dem Zug nehmen Sie die Mittelschwabenbahn (RB 78) bis Günzburg und wechseln dort in den RE 9 nach Jettingen. Zwischen Bahnhof und Praxis liegen ungefähr 10 Gehminuten. Eine Haltestelle für Linienbus und Flexibus gibt es unmittelbar am Gesundheitszentrum."),
            ("Was muss ich zum Termin mitbringen?",
             "Für jedes Familienmitglied die eigene Gesundheitskarte. Bei Kindern ist es schön, wenn das Lieblingskuscheltier mitkommen darf. Erwachsene, die regelmäßig Arzneimittel nehmen, bringen bitte ihren Medikamentenplan mit, sofern es einen gibt."),
            "ORT",
            ("Ich habe Angst vor dem Zahnarzt. Bin ich bei euch richtig?",
             f"Ja, das gilt für Kinder wie für Erwachsene. Wir drängen niemanden, zeigen vorher, was als Nächstes kommt, und hören auf, sobald Sie oder Ihr Kind die Hand heben. Manchmal ist ein erster Besuch nur zum Umschauen genau der richtige Anfang. Weitere Informationen haben wir zum Thema {link(ANGST, 'Zahnarztangst')} zusammengestellt."),
        ],
        "kontakt": [
            f"Steht bei Ihrem Kind der erste Zahnarztbesuch an oder möchten Sie die ganze Familie anmelden? Wir beraten Sie gern am Telefon oder per E-Mail. Termine können Sie auch {book('selbst online auswählen')}.",
            "Aus Ichenhausen fahren Sie über die Landstraße zu uns und stellen Ihr Auto kostenlos am Gesundheitszentrum ab.",
        ],
    },
    "krumbach": {
        "hero": "In Ruhe ankommen, Fragen stellen, gemeinsam entscheiden: So verstehen wir Zahnmedizin. Neue Patientinnen und Patienten aus Krumbach mit Attenhausen, Billenhausen, Edenhausen, Hohenraunau und Niederraunau sind uns ebenso willkommen wie aus Thannhausen, Neuburg an der Kammel und Ursberg. Unsere Praxis liegt nördlich von Krumbach in Jettingen-Scheppach.",
        "services": "Jede Behandlung beginnt bei uns mit einem Gespräch. Erst wenn klar ist, was Sie sich wünschen und was zahnmedizinisch sinnvoll ist, geht es weiter. Diese Leistungen stehen Patientinnen und Patienten aus Krumbach dabei offen:",
        "faq_intro": "Gut informiert zum Termin: Antworten für Patientinnen und Patienten aus Krumbach und den Nachbarorten.",
        "faq": [
            ("Nehmt ihr Neupatienten auf?",
             f"Ja. Auch wenn Ihr letzter Zahnarztbesuch schon eine Weile her ist, sind Sie bei uns richtig. Schildern Sie uns am Telefon kurz Ihr Anliegen, Sie erreichen uns unter {TEL}. Wenn Sie nicht telefonieren möchten, tragen Sie sich {book('online für einen Termin')} ein. Den Ablauf haben wir auf der {link(NEU, 'Neupatienten-Seite')} Schritt für Schritt beschrieben."),
            ("In welchem Einzugsgebiet behandelt ihr Patienten?",
             "Aus dem Süden des Landkreises Günzburg kommen Patientinnen und Patienten aus Krumbach und den Stadtteilen Attenhausen, Billenhausen, Edenhausen, Hohenraunau und Niederraunau zu uns. Dazu gehören auch die Nachbarorte Thannhausen, Neuburg an der Kammel und Ursberg. Wohnen Sie weiter entfernt, fragen Sie einfach nach."),
            ("Wie bekommt man bei Ihnen einen Termin?",
             f"Rufen Sie an ({TEL}), schreiben Sie eine E-Mail oder reservieren Sie {book('mit wenigen Klicks im Internet')}. Wenn Sie zuerst nur reden möchten, vermerken Sie das bitte, damit wir genug Zeit einplanen."),
            ("Wo befindet sich die Praxis?",
             f"SanaDens hat seine Räume in Jettingen-Scheppach, im Norden des Landkreises. Das Gesundheitszentrum ist ein Neubau auf dem ehemaligen Erdt-Areal, nebenan ist ein EDEKA. Mit dem Lift fahren Sie in die zweite Etage, die Praxis ist {link(BF, 'barrierefrei zugänglich')}.</p>{ADRESSE[:-4]}"),
            ("Gibt es ausreichend Parkmöglichkeiten?",
             "Davon gibt es reichlich. Sie können zwischen 185 kostenfreien Parkplätzen am Gesundheitszentrum wählen und entspannt ankommen."),
            ("Wie ist die Verkehrsanbindung?",
             "Mit dem Auto geht es von Krumbach auf der Landstraße Richtung Norden. Wer die Bahn bevorzugt, steigt in Krumbach (Schwab) in die RB 78, fährt über Ichenhausen bis Günzburg und von dort mit dem RE 9 weiter nach Jettingen. Danach folgt ein Fußweg von etwa zehn Minuten. Auch mit Linienbus oder Flexibus kommen Sie bis vor das Gebäude."),
            ("Was muss ich zum Termin mitbringen?",
             "Ihre elektronische Gesundheitskarte und, wenn vorhanden, eine Übersicht Ihrer Medikamente. Schreiben Sie sich außerdem ruhig auf, was Sie fragen möchten. Haben Sie Röntgenbilder oder Befunde einer früheren Praxis, können diese beim Einstieg helfen."),
            "ORT",
            ("Ich habe Angst vor dem Zahnarzt. Bin ich bei euch richtig?",
             f"Ja, dafür nehmen wir uns besonders viel Zeit. Sie erzählen uns, was Ihnen unangenehm ist, und wir richten uns danach. Nichts geschieht, ohne dass Sie es vorher wissen und einverstanden sind. Heben Sie die Hand, unterbrechen wir sofort. Unser Vorgehen erklären wir auf der Seite {link(ANGST, 'Behandlung von Angstpatienten')}."),
        ],
        "kontakt": [
            f"Erzählen Sie uns, worum es geht, wir hören zu. Für ein erstes Kennenlernen genügt ein Anruf oder eine Nachricht. Einen Termin finden Sie auch {book('in unserer Online-Buchung')}, ganz ohne Telefonat.",
            "Von Krumbach nehmen Sie die Landstraße nach Norden bis Jettingen-Scheppach. Parken können Sie dort ohne Gebühr.",
        ],
    },
    "zusmarshausen": {
        "hero": "Aus dem westlichen Landkreis Augsburg auf die A8, an der Ausfahrt 69 Burgau/Jettingen-Scheppach wieder herunter: So unkompliziert kommen Sie aus Zusmarshausen, Gabelbach, Steinekirch, Streitheim, Wollbach und Wörleschwang in unsere Praxis. Neupatientinnen und Neupatienten sind herzlich willkommen.",
        "services": "Implantate und Zahnersatz verlangen eine sorgfältige Planung. Patientinnen und Patienten aus Zusmarshausen bekommen beides in unserer Praxis, ebenso wie Vorsorge, Füllungen und die Behandlung von Kindern.",
        "faq_intro": "Von der Anfahrt bis zum Implantat: häufige Fragen aus Zusmarshausen, kurz beantwortet.",
        "faq": [
            ("Nehmt ihr Neupatienten auf?",
             f"Ja, auch wenn Sie außerhalb des Landkreises Günzburg wohnen. Den ersten Termin sichern Sie sich {book('über unser Buchungsportal')} oder unter der Rufnummer {TEL}. Wir verschaffen uns dann ein genaues Bild vom Zustand Ihrer Zähne und erläutern Ihnen das Ergebnis. Alles Wichtige zur Vorbereitung finden Sie {link(NEU, 'hier für neue Patienten')}."),
            ("In welchem Einzugsgebiet behandelt ihr Patienten?",
             "Unsere Praxis liegt zwischen Augsburg und Ulm. Entsprechend behandeln wir viele Menschen aus dem Augsburger Westen, etwa aus Zusmarshausen, Gabelbach, Steinekirch, Streitheim, Wollbach und Wörleschwang, und natürlich aus dem benachbarten Landkreis Günzburg."),
            ("Wie bekommt man bei Ihnen einen Termin?",
             f"Entweder Sie buchen {book('selbst im Internet')} oder Sie rufen in der Praxis an, Telefon {TEL}. Wenn Sie vorab etwas zu Implantaten oder Zahnersatz wissen möchten, ist der Anruf der direkte Weg."),
            ("Wo befindet sich die Praxis?",
             f"Westlich von Zusmarshausen in der Marktgemeinde Jettingen-Scheppach. Das neue Gesundheitszentrum steht an der Hauptstraße auf dem früheren Erdt-Gelände, Tür an Tür mit dem EDEKA. SanaDens belegt Räume im 2. Obergeschoss, die Sie per Aufzug und {link(BF, 'ohne Barrieren')} erreichen.</p>{ADRESSE[:-4]}"),
            ("Gibt es ausreichend Parkmöglichkeiten?",
             "Ja, das Gesundheitszentrum verfügt über 185 Parkplätze. Sie stehen dort kostenlos, auch wenn die Behandlung einmal länger dauert."),
            ("Wie ist die Verkehrsanbindung?",
             "Das Auto ist aus Zusmarshausen die schnellste Wahl: auf der A8 Richtung Ulm bis zur Ausfahrt 69 „Burgau/Jettingen-Scheppach“. Reisen Sie mit der Bahn an, steigen Sie auf der Strecke Augsburg–Ulm am Bahnhof Jettingen aus, dort hält der RE 9. Der Fußweg dauert rund zehn Minuten. Vor dem Eingang halten zudem Linienbus und Flexibus."),
            ("Was muss ich zum Termin mitbringen?",
             "Die Gesundheitskarte brauchen wir in jedem Fall. Tragen Sie bereits Implantate, ist Ihr Implantatpass hilfreich. Vor einer geplanten Behandlung müssen wir zudem wissen, welche Medikamente Sie nehmen, am einfachsten geht das mit dem Medikamentenplan Ihres Hausarztes."),
            "ORT",
            ("Ich habe Angst vor dem Zahnarzt. Bin ich bei euch richtig?",
             f"Selbstverständlich. Gerade vor größeren Eingriffen ist Respekt normal. Deshalb gehen wir den Ablauf vorab mit Ihnen durch, gern auch anhand von Modellen, und beantworten jede Frage. Sie geben die Geschwindigkeit vor und können mit einem Handzeichen stoppen. Lesen Sie dazu auch, wie wir {link(ANGST, 'Angstpatienten begleiten')}."),
        ],
        "kontakt": [
            f"Sie überlegen, ob ein Implantat für Sie das Richtige ist, oder möchten Ihren Zahnersatz erneuern lassen? Sprechen Sie uns an, am Telefon, per E-Mail oder bei einem {book('online gebuchten Termin')}.",
            "Anfahrt aus Zusmarshausen: A8 Richtung Ulm, Ausfahrt 69 Burgau/Jettingen-Scheppach. Am Gesundheitszentrum parken Sie kostenlos.",
        ],
    },
}


def faq_list(slug, ort_item):
    out = []
    for i, it in enumerate(TEXTE[slug]["faq"]):
        if it == "ORT":
            out.append("        " + ort_item)
            continue
        q, a = it
        out.append(f'''        <details class="faq-item" name="faq"{' open' if i == 0 else ''}>
          <summary><h3>{q}</h3><span class="faq-icon" aria-hidden="true"></span></summary>
          <div class="faq-answer"><p>{a}</p></div>
        </details>''')
    return "\n".join(out)


def apply_texte(p, slug, ort_item):
    """Ersetzt Hero-Text, Leistungstext, FAQ-Liste und Kontakttext; bricht ab, wenn ein Abschnitt fehlt."""
    t = TEXTE[slug]

    def sub1(pat, repl):
        nonlocal p
        p, n = re.subn(pat, lambda m: m.group(1) + repl + m.group(2), p, flags=re.S)
        if n != 1:
            raise SystemExit(f"{slug}: Muster nicht genau einmal gefunden: {pat[:60]}")

    sub1(r'(<p class="hero-text">).*?(</p>)', t["hero"])
    sub1(r'(<p class="services-intro">).*?(</p>)', t["services"])
    sub1(r'(<p class="faq-intro">).*?(</p>)', t["faq_intro"])
    sub1(r'(<div class="faq-list">\n).*?(\n\s*</div>\s*</div>\s*</section>)', faq_list(slug, ort_item))
    sub1(r'(<div class="contact-text">).*?(\n\s*</div>)', "".join(f"\n            <p>{x}</p>" for x in t["kontakt"]))
    return p
