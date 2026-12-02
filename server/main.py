"""REST-API für die Lernsituation LS10.3 — Bestellprozess vdv.NRW.

Stellt den Dokumentkatalog, die Mitgliedsdaten und die Bestellung bereit. Verbindlich
für Endpunkte, Feldnamen und Statuscodes ist `docs/api_spezifikation.md`; die
Swagger-Oberfläche (siehe unten) zeigt dieselben Endpunkte zum Ausprobieren.

Start:  uvicorn main:app --reload
Doku:   http://127.0.0.1:8000/docs
"""

from datetime import date
from typing import Literal, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(
    title="vdv.NRW — Service-API",
    description=(
        "Schnittstelle für den Bestellprozess von Informationsmaterial: "
        "Dokumentkatalog lesen, Mitgliedsdaten abrufen, Bestellung aufgeben."
    ),
    version="2.2.0",
)

# Das Frontend läuft auf einem anderen Origin (lokaler Webserver der Gruppen), deshalb
# ist CORS serverseitig freigegeben — aber nur für localhost und 127.0.0.1 mit
# beliebigem Port. Eine per Doppelklick geöffnete Datei meldet den Origin "null" und
# wird bewusst nicht freigegeben: Die Gruppen arbeiten mit einem lokalen Webserver, und
# der CORS-Fehler ist im Network-Tab als Lerngegenstand sichtbar. Credentials braucht
# die API nicht.
app.add_middleware(
    CORSMiddleware,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1)(:\d+)?",
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["*"],
)


# --- Modelle ---------------------------------------------------------------------

class Document(BaseModel):
    """Ein bestellbares Informationsdokument des vdv.NRW."""

    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    category: str = Field(min_length=1)
    description: str = Field(min_length=1)
    pages: int = Field(gt=0)
    download_url: str = Field(min_length=1)


class Member(BaseModel):
    """Stammdaten eines Vereinsmitglieds."""

    id: int = Field(gt=0, lt=99999)
    first_name: str = Field(min_length=1)
    last_name: str = Field(min_length=1)
    birthdate: Optional[date] = Field(default=None)
    street_address: str = Field(min_length=1, max_length=100)
    postal_code: str = Field(min_length=1)
    city: str = Field(min_length=1)


class Subscriber(BaseModel):
    """Eine Bestellung von Informationsmaterial.

    Pflicht sind nur die Auswahl (`document_ids`) und die Bereitstellungsart
    (`delivery`). Name und Anschrift werden **nur für den Postversand** benötigt;
    beim Download fehlen sie im Body. `birthdate` und `noticed` sind **freiwillige**
    Angaben und gehören nur dann in den Body, wenn dafür eingewilligt wurde.
    Ob die Anschrift zur Bereitstellungsart passt, prüft der Endpunkt.
    """

    document_ids: list[int] = Field(min_length=1)
    delivery: Literal["download", "mail"]
    member_id: Optional[int] = Field(default=None, gt=0, lt=99999)
    first_name: Optional[str] = Field(default=None, min_length=1)
    last_name: Optional[str] = Field(default=None, min_length=1)
    street_address: Optional[str] = Field(default=None, min_length=1, max_length=100)
    postal_code: Optional[str] = Field(default=None, min_length=1)
    city: Optional[str] = Field(default=None, min_length=1)
    birthdate: Optional[date] = Field(default=None)
    noticed: Optional[str] = Field(default=None, min_length=10)

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "document_ids": [1, 4],
                "delivery": "mail",
                "first_name": "Martha",
                "last_name": "Muster",
                "street_address": "Musterstraße 1",
                "postal_code": "99999",
                "city": "Musterhausen",
                "noticed": "Ich bin über eine Internetrecherche auf Sie aufmerksam geworden.",
            }
        }
    )


MAIL_FIELDS = ("first_name", "last_name", "street_address", "postal_code", "city")


class OrderConfirmation(BaseModel):
    """Bestätigung einer aufgegebenen Bestellung."""

    order_number: str
    delivery: Literal["download", "mail"]
    created_at: date
    documents: list[Document]


class StoredOrder(BaseModel):
    """Eine gespeicherte Bestellung — nur zu Prüfzwecken im Unterricht."""

    order_number: str
    created_at: date
    subscriber: Subscriber


DOCUMENTS: list[Document] = []
MEMBERS: list[Member] = []
SUBSCRIBERS: list[StoredOrder] = []


# --- Endpunkte -------------------------------------------------------------------

@app.get("/")
async def basic_information():
    """Verweis auf die Swagger-Dokumentation."""
    return {"info": "Die API-Dokumentation finden Sie unter URL/docs"}


@app.get("/documents/", response_model=list[Document])
async def read_all_documents():
    """Den vollständigen Katalog der bestellbaren Dokumente lesen."""
    return DOCUMENTS


@app.get("/documents/{document_id}", response_model=Document)
async def read_a_specific_document(document_id: int):
    """Ein einzelnes Dokument anhand seiner ID lesen."""
    document = find_document(document_id)
    if document is None:
        raise document_not_found_exception()
    return document


@app.get("/members/", response_model=list[Member])
async def read_all_members():
    """Die Liste der Mitglieder lesen."""
    return MEMBERS


@app.get("/members/{member_id}", response_model=Member)
async def read_a_specific_member(member_id: int):
    """Die Stammdaten eines Mitglieds anhand seiner Mitgliedsnummer lesen."""
    for current in MEMBERS:
        if current.id == member_id:
            return current
    raise member_not_found_exception()


@app.get("/subscribers/", response_model=list[StoredOrder])
async def read_all_subscribers():
    """Die eingegangenen Bestellungen lesen — **nur zu Prüfzwecken im Unterricht**.

    In einer echten Anwendung gäbe es diesen Endpunkt so nicht: Er gibt die Daten
    aller Bestellenden heraus.
    """
    return SUBSCRIBERS


@app.post("/subscribers/", response_model=OrderConfirmation, status_code=201)
async def create_new_subscriber(subscriber: Subscriber):
    """Eine Bestellung aufgeben.

    Antwortet mit **201** und der Bestellbestätigung. Unbekannte Dokument-IDs, beim
    Postversand fehlende Adressangaben oder beim Download mitgeschickte Adressangaben
    führen zu **422** — in derselben Form wie alle übrigen Prüffehler: `detail` ist
    eine Liste, `loc` nennt das betroffene Feld.
    """
    errors = []
    unknown = [doc_id for doc_id in subscriber.document_ids if find_document(doc_id) is None]
    if unknown:
        errors.append({
            "type": "unknown_document",
            "loc": ["body", "document_ids"],
            "msg": f"Unbekannte Dokument-ID(s): {unknown}",
            "input": unknown,
        })
    # Datenminimierung in beide Richtungen: Die Anschrift ist beim Postversand Pflicht
    # und beim Download verboten. Deshalb prüft sie nicht das Modell, sondern der
    # Endpunkt — mit einem Eintrag je Feld, damit das Frontend jeden Fehler am richtigen
    # Feld anzeigen kann. Die Ablehnung beim Download ist eine didaktische Entscheidung:
    # Viele echte Schnittstellen verwerfen überflüssige Felder still; hier soll der
    # Fehler sichtbar werden (typisch: Adresse nach "Zurück" noch im State).
    if subscriber.delivery == "mail":
        for name in MAIL_FIELDS:
            if getattr(subscriber, name) is None:
                errors.append({
                    "type": "missing",
                    "loc": ["body", name],
                    "msg": "Für den Postversand erforderlich",
                })
    if subscriber.delivery == "download":
        for name in MAIL_FIELDS:
            if getattr(subscriber, name) is not None:
                errors.append({
                    "type": "not_needed",
                    "loc": ["body", name],
                    "msg": "Beim Download nicht benötigt",
                })
    if errors:
        raise HTTPException(status_code=422, detail=errors)

    order_number = f"B-{date.today().year}-{len(SUBSCRIBERS) + 1:04d}"
    SUBSCRIBERS.append(
        StoredOrder(
            order_number=order_number,
            created_at=date.today(),
            subscriber=subscriber,
        )
    )
    ordered = [find_document(doc_id) for doc_id in subscriber.document_ids]
    return OrderConfirmation(
        order_number=order_number,
        delivery=subscriber.delivery,
        created_at=date.today(),
        documents=ordered,
    )


# --- Hilfsfunktionen und Beispieldaten -------------------------------------------

def find_document(document_id: int) -> Optional[Document]:
    """Ein Dokument anhand seiner ID suchen; None, wenn es keins gibt."""
    for current in DOCUMENTS:
        if current.id == document_id:
            return current
    return None


def document_not_found_exception() -> HTTPException:
    """Fehler 404 für ein nicht vorhandenes Dokument."""
    return HTTPException(
        status_code=404,
        detail="Document not found",
        headers={"X-Header_Error": "Unter dieser Dokument-ID gibt es nichts"},
    )


def member_not_found_exception() -> HTTPException:
    """Fehler 404 für ein nicht vorhandenes Mitglied."""
    return HTTPException(
        status_code=404,
        detail="Member not found",
        headers={"X-Header_Error": "Unter dieser Mitgliedsnummer gibt es nichts"},
    )


def create_documents_no_api() -> None:
    """Den Dokumentkatalog außerhalb der API anlegen.

    Die Auswahl ist bewusst gemischt: Ein Teil der Dokumente lässt Rückschlüsse auf
    die Lebenslage zu (Pflege, Berufsunfähigkeit) — das ist die Grundlage der
    Experten-Frage zur Nähe zu Art. 9 DSGVO.
    """
    DOCUMENTS.extend([
        Document(
            id=1,
            title="Pflegeversicherung — Leistungen im Überblick",
            category="Broschüre",
            description="Welche Leistungen die Pflegeversicherung in welchem Pflegegrad übernimmt.",
            pages=24,
            download_url="https://www.vdv-nrw.example/dokumente/pflegeversicherung-leistungen.pdf",
        ),
        Document(
            id=2,
            title="Berufsunfähigkeit absichern",
            category="Broschüre",
            description="Worauf es beim Abschluss einer Berufsunfähigkeitsversicherung ankommt.",
            pages=18,
            download_url="https://www.vdv-nrw.example/dokumente/berufsunfaehigkeit-absichern.pdf",
        ),
        Document(
            id=3,
            title="Private Altersvorsorge — Grundlagen",
            category="Broschüre",
            description="Überblick über die Formen der privaten Altersvorsorge und ihre Förderung.",
            pages=32,
            download_url="https://www.vdv-nrw.example/dokumente/altersvorsorge-grundlagen.pdf",
        ),
        Document(
            id=4,
            title="Beitritt zum vdv.NRW",
            category="Antragsformular",
            description="Antrag auf Aufnahme in den Verein der Versicherten in NRW e. V.",
            pages=2,
            download_url="https://www.vdv-nrw.example/dokumente/antrag-beitritt.pdf",
        ),
        Document(
            id=5,
            title="Änderung der Mitgliedsdaten",
            category="Antragsformular",
            description="Formular zur Meldung geänderter Anschrift oder Bankverbindung.",
            pages=1,
            download_url="https://www.vdv-nrw.example/dokumente/antrag-datenaenderung.pdf",
        ),
        Document(
            id=6,
            title="Hausratversicherung — was ist versichert?",
            category="Merkblatt",
            description="Versicherte Gefahren, typische Lücken und die Frage der Unterversicherung.",
            pages=4,
            download_url="https://www.vdv-nrw.example/dokumente/merkblatt-hausrat.pdf",
        ),
        Document(
            id=7,
            title="Rechtsschutz bei Streit mit der Versicherung",
            category="Merkblatt",
            description="Wann der Rechtsschutz greift und welche Fristen zu beachten sind.",
            pages=8,
            download_url="https://www.vdv-nrw.example/dokumente/merkblatt-rechtsschutz.pdf",
        ),
        Document(
            id=8,
            title="Widerspruch gegen eine Leistungsablehnung",
            category="Hinweisblatt",
            description="Schritt für Schritt: Fristen, Form und Aufbau eines Widerspruchs.",
            pages=6,
            download_url="https://www.vdv-nrw.example/dokumente/hinweise-widerspruch.pdf",
        ),
    ])


def create_members_no_api() -> None:
    """Die Mitglieder-Stammdaten außerhalb der API anlegen."""
    MEMBERS.extend([
        Member(
            id=11112,
            first_name="Vanessa",
            last_name="Wienert",
            birthdate="1991-12-20",
            street_address="Erich-Kaestner-Str. 22",
            postal_code="51105",
            city="Koeln",
        ),
        Member(
            id=11113,
            first_name="Emre",
            last_name="Serdim",
            birthdate="1984-02-04",
            street_address="Mausweg 3",
            postal_code="51165",
            city="Koeln",
        ),
        Member(
            id=11114,
            first_name="Ernesto",
            last_name="Qerido",
            birthdate="1979-09-24",
            street_address="Trankgasse 39",
            postal_code="51105",
            city="Koeln",
        ),
    ])


# Beispieldaten beim Start anlegen — nicht erst beim ersten Listenaufruf, sonst liefe
# ein direkter Aufruf von /members/{id} oder /documents/{id} ins Leere.
create_documents_no_api()
create_members_no_api()
