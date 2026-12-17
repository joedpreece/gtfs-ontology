import pandas as pd
import yaml
from rdflib.collection import Collection
from pathlib import Path

from owlready2 import *
from rdflib import Namespace, Graph, OWL, DCTERMS, VANN, URIRef, Literal, XSD, BNode, \
    RDF, RDFS, SKOS

from gtfs_ontology import gtfs_owl_iri, ONTOLOGY_FILE, ONTOLOGY_PREFIX

# Set the ontology version
ONTOLOGY_VERSION = "0.4.0"
PRIOR_VERSION = "0.3.0"

# Set the creation date
creation_date = datetime.date(2026, 12, 15)

# Import the definitions and WIDOCO documentation
FILE_DIR = Path(__file__).resolve()
DEFINITIONS = FILE_DIR / ".." / ".." / "definitions.yaml"
ABSTRACT = FILE_DIR / ".." / ".." / "abstract.md"
INTRODUCTION = FILE_DIR / ".." / "intro.md"
DESCRIPTION = FILE_DIR / ".." / "description.md"

def fetch_definitions(entity):
    name = entity.__name__
    g.add((URIRef(entity.iri), RDFS.label, Literal(definitions[name]["label"], "en")))
    g.add((URIRef(entity.iri), RDFS.comment, Literal(definitions[name]["comment"], "en")))
    return entity

with open(DEFINITIONS.resolve(), "r") as f:
    definitions = yaml.safe_load(f)

# with open(INTRODUCTION.resolve(), "r", encoding="utf-8") as f:
#     intro_text = f.read()
#
with open(ABSTRACT.resolve(), "r", encoding="utf-8") as f:
    abstract_text = f.read()
#
# with open(DESCRIPTION.resolve(), "r", encoding="utf-8") as f:
#     description_text = f.read()

# Create additional namespaces required for the ontology
GTFS = Namespace(f"{gtfs_owl_iri}#")
SCHEMA = Namespace("https://schema.org/")
BIBO = Namespace("http://purl.org/ontology/bibo/")
WIDOCO = Namespace("https://w3id.org/widoco/vocab#")
GTFS_LINKED = Namespace("http://vocab.org/transit/terms/")

gtfs = get_ontology(gtfs_owl_iri)
gtfs_uri_ref = URIRef(gtfs_owl_iri)

# region Ontology metadata
with gtfs:
    g = default_world.as_rdflib_graph()

    gtfs.metadata.label = [locstr(ONTOLOGY_PREFIX, "en")]

    g.add((gtfs_uri_ref, OWL.versionIRI, URIRef(f"{gtfs_owl_iri}/{ONTOLOGY_VERSION}")))
    g.add((gtfs_uri_ref, OWL.versionInfo, Literal(ONTOLOGY_VERSION)))
    g.add((gtfs_uri_ref, OWL.priorVersion, URIRef(f"{gtfs_owl_iri}/{PRIOR_VERSION}")))
    g.add((gtfs_uri_ref, DCTERMS.title, Literal("A GTFS Application Ontology")))
    g.add((gtfs_uri_ref, DCTERMS.source, URIRef("https://gtfs.org/documentation/overview/")))
    g.add((gtfs_uri_ref, DCTERMS.license, URIRef("https://creativecommons.org/licenses/by/4.0")))
    g.add((gtfs_uri_ref, DCTERMS.created, Literal(creation_date, datatype=XSD.date)))
    g.add((gtfs_uri_ref, VANN.preferredNamespaceUri, gtfs_uri_ref))
    g.add((gtfs_uri_ref, VANN.preferredNamespacePrefix, Literal("gtfs")))
    g.add((gtfs_uri_ref, SCHEMA.codeRepository, URIRef("https://github.com/joedpreece/gtfs-ontology")))


    # g.add((bustimes_uri_ref, BIBO.doi, Literal("10.5281/zenodo.6940891"))) # TODO Change before release
    # g.add((gtfs_uri_ref, WIDOCO.introduction, Literal(intro_text)))
    g.add((gtfs_uri_ref, DCTERMS.abstract, Literal(abstract_text)))
    # g.add((gtfs_uri_ref, DCTERMS.description, Literal(description_text)))

    joe_uri = URIRef("https://orcid.org/0000-0002-1854-3578")
    g.add((joe_uri, SCHEMA.affiliation, Literal("University of Glasgow", "en")))
    g.add((joe_uri, SCHEMA.name, Literal("Joseph D. Preece", "en")))
    g.add((joe_uri, SCHEMA.email, Literal("joseph.preece@glasgow.ac.uk")))
    g.add((gtfs_uri_ref, DCTERMS.creator, joe_uri))

    paul_uri = URIRef("https://orcid.org/0000-0003-1243-938X")
    g.add((paul_uri, SCHEMA.affiliation, Literal("University of Glasgow", "en")))
    g.add((paul_uri, SCHEMA.name, Literal("Paul Harvey", "en")))
    g.add((paul_uri, SCHEMA.email, Literal("paul.harvey@glasgow.ac.uk")))
    g.add((gtfs_uri_ref, DCTERMS.contributor, paul_uri))

    haoruo_uri = URIRef("https://orcid.org/0000-0003-1960-6515")
    g.add((haoruo_uri, SCHEMA.affiliation, Literal("University of Glasgow", "en")))
    g.add((haoruo_uri, SCHEMA.name, Literal("Haoruo Zhao", "en")))
    g.add((haoruo_uri, SCHEMA.email, Literal("haoruo.zhao@glasgow.ac.uk")))
    g.add((gtfs_uri_ref, DCTERMS.contributor, haoruo_uri))


    # Add University of Glasgow as an organisation
    uog_iri = URIRef("https://www.gla.ac.uk/")
    g.add((uog_iri, SCHEMA.name, Literal("University of Glasgow", "en")))
    g.add((gtfs_uri_ref, DCTERMS.publisher, uog_iri))

    # Add EPSRC as funder
    epsrc_uri = URIRef("https://www.ukri.org/councils/epsrc/")
    g.add((epsrc_uri, SCHEMA.name, Literal("Engineering and Physical Sciences Research Council (EPSRC)", "en")))

    # Add the funding grant
    transit_grant_uri = URIRef("https://gtr.ukri.org/projects?ref=EP%2FZ533221%2F1")
    g.add((transit_grant_uri, SCHEMA.name, Literal("TransiT – Digital Twinning Research Hub for Decarbonising Transport", "en")))
    g.add((gtfs_uri_ref, SCHEMA.funding, transit_grant_uri))
    g.add((gtfs_uri_ref, SCHEMA.funder, epsrc_uri))

    # Add Linked GTFS
    linked_gtfs_uri = URIRef("https://github.com/OpenTransport/linked-gtfs/blob/fc12d51feed4a29cb83384b360de5df8c5c5a7db/gtfs.ttl")
    g.add((transit_grant_uri, SCHEMA.name, Literal("linked-gtfs", "en")))
    g.add((gtfs_uri_ref, RDFS.seeAlso, linked_gtfs_uri))

    # Add GTFS-Madrid-Bench
    gtfs_madrid_bench_uri = URIRef("https://github.com/oeg-upm/gtfs-bench/blob/7fcdaa7456ef506d9eb2d7354550d35eb0209932/ontology/gtfs.ttl")
    g.add((transit_grant_uri, SCHEMA.name, Literal("gtfs-bench", "en")))
    g.add((gtfs_uri_ref, RDFS.seeAlso, gtfs_madrid_bench_uri))

    # Add the annotation properties to comply with DL profile.
    g.add((DCTERMS.title, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.source, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.license, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.created, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.creator, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.contributor, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.publisher, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.abstract, RDF.type, OWL.AnnotationProperty))
    g.add((SCHEMA.codeRepository, RDF.type, OWL.AnnotationProperty))
    g.add((SCHEMA.affiliation, RDF.type, OWL.AnnotationProperty))
    g.add((SCHEMA.name, RDF.type, OWL.AnnotationProperty))
    g.add((SCHEMA.email, RDF.type, OWL.AnnotationProperty))
    g.add((SCHEMA.funding, RDF.type, OWL.AnnotationProperty))
    g.add((SCHEMA.funder, RDF.type, OWL.AnnotationProperty))
    g.add((VANN.preferredNamespaceUri, RDF.type, OWL.AnnotationProperty))
    g.add((VANN.preferredNamespacePrefix, RDF.type, OWL.AnnotationProperty))
    g.add((SKOS.closeMatch, RDF.type, OWL.AnnotationProperty))
    g.add((SKOS.broadMatch, RDF.type, OWL.AnnotationProperty))
    g.add((SKOS.relatedMatch, RDF.type, OWL.AnnotationProperty))

# region Add the datatypes to comply with DL profile.

with gtfs:

    @fetch_definitions
    class color(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str, pattern=r"^[0-9A-F]{6}$")
        ]

    @fetch_definitions
    class currency_code(Datatype):
        dfs = pd.read_html("https://en.wikipedia.org/wiki/ISO_4217#Active_codes",
                           storage_options={'User-Agent': 'Mozilla/5.0'})
        equivalent_to = [OneOf(dfs[1]["Code"].tolist())]

    @fetch_definitions
    class currency_amount(Datatype):
        pass

    g.add((URIRef(currency_amount.iri), OWL.equivalentClass, XSD.string))

    @fetch_definitions
    class dateType(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str,
                                pattern=r"^\d{4}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])$")
        ]

    @fetch_definitions
    class email(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str,
                                pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
        ]

    @fetch_definitions
    class id(Datatype):
        pass

    g.add((URIRef(id.iri), OWL.equivalentClass, XSD.string))

    @fetch_definitions
    class language_code(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str,
                                pattern=r"^[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$")
        ]

    @fetch_definitions
    class latitude(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=float, min_inclusive=-90,
                                max_inclusive=90)
        ]

    @fetch_definitions
    class longitude(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=float, min_inclusive=-180,
                                max_inclusive=180)
        ]

    @fetch_definitions
    class non_negative_float(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=float, min_inclusive=0)
        ]

    @fetch_definitions
    class phone_number(Datatype):
        pass

    g.add((URIRef(phone_number.iri), OWL.equivalentClass, XSD.string))

    @fetch_definitions
    class time(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str, pattern=r"^\d+:[0-5]\d:[0-5]\d$")
        ]

    @fetch_definitions
    class local_time(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str, pattern=r"^\d+:[0-5]\d:[0-5]\d$")
        ]

    @fetch_definitions
    class text(Datatype):
        pass

    g.add((URIRef(text.iri), OWL.equivalentClass, XSD.string))

    @fetch_definitions
    class timezone(Datatype):
        dfs = pd.read_html(
            "https://en.wikipedia.org/wiki/List_of_tz_database_time_zones",
            storage_options={'User-Agent': 'Mozilla/5.0'})
        equivalent_to = [OneOf(dfs[0][('TZ identifier', 'TZ identifier')].tolist())]

    @fetch_definitions
    class url(Datatype):
        pass

    g.add((URIRef(url.iri), OWL.equivalentClass, XSD.anyURI))

# region Define the classes
with gtfs:

    @fetch_definitions
    class Agency(Thing):
        pass

    @fetch_definitions
    class StopLocation(Thing):
        pass

    @fetch_definitions
    class Route(Thing):
        pass



    @fetch_definitions
    class Trip(Thing):
        pass


    @fetch_definitions
    class StopTime(Thing):
        pass



    @fetch_definitions
    class Service(Thing):
        pass


    @fetch_definitions
    class CalendarService(Service):
        pass


    @fetch_definitions
    class CalendarDateService(Service):
        pass


    @fetch_definitions
    class Level(Thing):
        pass


    @fetch_definitions
    class Shape(Thing):
        pass


    @fetch_definitions
    class LocationGroup(Thing):
        pass


    @fetch_definitions
    class Location(Thing):
        pass


    @fetch_definitions
    class BookingRule(Thing):
        pass


    AllDisjoint(
        [Agency, StopLocation, Route, Trip, StopTime, Service, Level, Shape, LocationGroup,
         Location, BookingRule])

    AllDisjoint(
        [CalendarService, CalendarDateService])

# region Agency
with gtfs:

    @fetch_definitions
    class agency_id(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [id]

    # fetch_definitions(agency_id, agency_id.__name__)


    # Add the agency_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(agency_id.iri)])
    g.add((URIRef(Agency.iri), OWL.hasKey, list_node))

    @fetch_definitions
    class agency_name(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [text]


    @fetch_definitions
    class agency_url(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [url]


    @fetch_definitions
    class agency_timezone(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [timezone]


    @fetch_definitions
    class agency_lang(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [language_code]


    @fetch_definitions
    class agency_phone(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [phone_number]


    @fetch_definitions
    class agency_fare_url(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [url]


    @fetch_definitions
    class agency_email(DataProperty, FunctionalProperty):
        domain = [Agency]
        range = [email]


    @fetch_definitions
    class cemv_support(DataProperty, FunctionalProperty):
        domain = [Or([Agency, Route])]
        range = [OneOf([0, 1, 2])]

    # region Agency DL Rules

    # Agency requirements
    Agency.is_a.extend([
        agency_id.max(1),
        agency_name.exactly(1),
        agency_url.exactly(1),
        agency_timezone.exactly(1),
        agency_lang.max(1),
        agency_phone.max(1),
        agency_fare_url.max(1),
        agency_email.max(1),
        cemv_support.max(1)
    ])


    @fetch_definitions
    class RecordWithCEMVSupport(Thing):
        pass


    @fetch_definitions
    class RecordWithoutCEMVSupport(Thing):
        pass

    AllDisjoint([
        RecordWithCEMVSupport,
        RecordWithoutCEMVSupport,
    ])


    @fetch_definitions
    class AgencyWithCEMVSupport(Agency, RecordWithCEMVSupport):
        equivalent_to = [
            And([
                Agency,
                cemv_support.value(1)
            ])
        ]


    @fetch_definitions
    class AgencyWithoutCEMVSupport(Agency, RecordWithoutCEMVSupport):
        equivalent_to = [
            And([
                Agency,
                cemv_support.value(2)
            ])
        ]

    # AllDisjoint([AgencyWithCEMVSupport, AgencyWithoutCEMVSupport])

# region Stops

with gtfs:

    @fetch_definitions
    class stop_id(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [id]

    # Add the stop_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(stop_id.iri)])
    g.add((URIRef(StopLocation.iri), OWL.hasKey, list_node))


    @fetch_definitions
    class stop_code(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    @fetch_definitions
    class stop_name(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    @fetch_definitions
    class tts_stop_name(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    @fetch_definitions
    class stop_desc(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    @fetch_definitions
    class stop_lat(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [latitude]


    @fetch_definitions
    class stop_lon(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [longitude]


    @fetch_definitions
    class zone_id(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [id]


    @fetch_definitions
    class stop_url(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [url]


    @fetch_definitions
    class location_type(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [OneOf([0, 1, 2, 3, 4])]


    @fetch_definitions
    class hasParentStation(ObjectProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [StopLocation]


    @fetch_definitions
    class isParentStationOf(ObjectProperty):
        domain = [StopLocation]
        range = [StopLocation]
        inverse_property = hasParentStation


    @fetch_definitions
    class stop_timezone(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [timezone]


    @fetch_definitions
    class wheelchair_boarding(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [OneOf([0, 1, 2])]


    @fetch_definitions
    class hasLevel(ObjectProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [Level]


    @fetch_definitions
    class isLevelOf(ObjectProperty):
        inverse_property = hasLevel


    @fetch_definitions
    class platform_code(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    @fetch_definitions
    class stop_access(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [OneOf([0, 1])]


    # region Stop DL

    # Requirements
    StopLocation.is_a.extend([
        stop_id.exactly(1),
        stop_code.max(1),
        stop_name.max(1),
        tts_stop_name.max(1),
        stop_desc.max(1),
        stop_lat.max(1),
        stop_lon.max(1),
        zone_id.max(1),
        stop_url.max(1),
        location_type.max(1),
        hasParentStation.max(1),
        stop_timezone.max(1),
        wheelchair_boarding.max(1),
        hasLevel.max(1),
        platform_code.max(1),
        stop_access.max(1)
    ])


    @fetch_definitions
    class ParentlessStopLocation(StopLocation):
        pass


    @fetch_definitions
    class ChildStopLocation(StopLocation):
        pass


    @fetch_definitions
    class ParentStopLocation(StopLocation):
        pass


    @fetch_definitions
    class StopOrPlatform(StopLocation):
        pass


    @fetch_definitions
    class Stop(StopOrPlatform):
        pass


    @fetch_definitions
    class Platform(StopOrPlatform):
        pass


    @fetch_definitions
    class Station(StopLocation):
        pass


    @fetch_definitions
    class EntranceOrExit(StopLocation):
        pass


    @fetch_definitions
    class GenericNode(StopLocation):
        pass


    @fetch_definitions
    class BoardingArea(StopLocation):
        pass

    # Define child and parentless stations.

    # ParentStopLocation.equivalent_to = [
    #     Station
    # ]

    ParentlessStopLocation.equivalent_to = [
        And([
            StopLocation,
            hasParentStation.exactly(0),
        ])
    ]

    ChildStopLocation.equivalent_to = [
        And([
            StopLocation,
            hasParentStation.exactly(1),
        ])
    ]

    AllDisjoint([ParentlessStopLocation, ChildStopLocation])

    # Stops or platforms
    StopOrPlatform.is_a = [
        stop_name.exactly(1),
        stop_lat.exactly(1),
        stop_lon.exactly(1),
    ]
    StopOrPlatform.equivalent_to = [
        And([
            StopLocation,
            Or([
                location_type.value(0),
                location_type.exactly(0)
            ])
        ])
    ]

    Stop.equivalent_to = [
        And([
            StopOrPlatform,
            ParentlessStopLocation
        ])
    ]

    Platform.equivalent_to = [
        And([
            StopOrPlatform,
            ChildStopLocation,
            hasParentStation.only(Station),
        ])
    ]

    # Stations
    Station.is_a = [
        stop_name.exactly(1),
        stop_lat.exactly(1),
        stop_lon.exactly(1),
    ]
    Station.equivalent_to = [
        And([
            ParentlessStopLocation,
            location_type.value(1)
        ])
    ]

    # Entrances or exits
    EntranceOrExit.is_a = [
        stop_name.exactly(1),
        stop_lat.exactly(1),
        stop_lon.exactly(1),
    ]
    EntranceOrExit.equivalent_to = [
        And([
            ChildStopLocation,
            location_type.value(2),
            hasParentStation.only(Station),
        ])
    ]


    # Generic nodes
    GenericNode.equivalent_to = [
        And([
            ChildStopLocation,
            location_type.value(3),
            hasParentStation.only(Station),
        ])
    ]

    # Boarding areas
    BoardingArea.equivalent_to = [
        And([
            ChildStopLocation,
            location_type.value(4),
            hasParentStation.only(Platform),
        ])
    ]

    AllDisjoint([Stop, Platform, Station, EntranceOrExit, GenericNode, BoardingArea])


    # Wheelchair accessibility
    @fetch_definitions
    class RecordWithAccessibilityInformation(Thing):
        pass


    @fetch_definitions
    class WheelchairAccessibleStopLocation(StopLocation):
        pass


    @fetch_definitions
    class WheelchairInaccessibleStopLocation(StopLocation):
        pass

    AllDisjoint([
        WheelchairAccessibleStopLocation,
        WheelchairInaccessibleStopLocation,
    ])


    @fetch_definitions
    class WheelchairAccessibleParentlessStop(WheelchairAccessibleStopLocation):
        equivalent_to = [
            And([
                ParentlessStopLocation,
                wheelchair_boarding.value(1)
            ])
        ]


    @fetch_definitions
    class WheelchairInaccessibleParentlessStop(WheelchairInaccessibleStopLocation):
        equivalent_to = [
            And([
                ParentlessStopLocation,
                wheelchair_boarding.value(2),
            ])
        ]

    AllDisjoint([
        WheelchairAccessibleParentlessStop,
        WheelchairInaccessibleParentlessStop,
    ])


    @fetch_definitions
    class WheelchairAccessiblePlatform(WheelchairAccessibleStopLocation):
        equivalent_to = [
            And([
                Platform,
                wheelchair_boarding.value(1)
            ])
        ]


    @fetch_definitions
    class WheelchairInaccessiblePlatform(WheelchairInaccessibleStopLocation):
        equivalent_to = [
            And([
                Platform,
                wheelchair_boarding.value(2)
            ])
        ]

    AllDisjoint([
        WheelchairAccessiblePlatform,
        WheelchairInaccessiblePlatform,
    ])


    @fetch_definitions
    class WheelchairAccessibleEntranceOrExit(WheelchairAccessibleStopLocation):
        equivalent_to = [
            And([
                EntranceOrExit,
                wheelchair_boarding.value(1)
            ])
        ]


    @fetch_definitions
    class WheelchairInaccessibleEntranceOrExit(WheelchairInaccessibleStopLocation):
        equivalent_to = [
            And([
                EntranceOrExit,
                wheelchair_boarding.value(2)
            ])
        ]

    AllDisjoint([
        WheelchairAccessibleEntranceOrExit,
        WheelchairInaccessibleEntranceOrExit,
    ])


    @fetch_definitions
    class StationAccessPlatform(Platform):
        equivalent_to = [
            And([
                Platform,
                stop_access.value(0)
            ])
        ]


    @fetch_definitions
    class StreetAccessiblePlatform(Platform):
        equivalent_to = [
            And([
                Platform,
                stop_access.value(1)
            ])
        ]

    AllDisjoint([
        StationAccessPlatform,
        StreetAccessiblePlatform,
    ])

# region Routes

with gtfs:

    @fetch_definitions
    class route_id(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [id]


    # Add the route_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(route_id.iri)])
    g.add((URIRef(Route.iri), OWL.hasKey, list_node))


    @fetch_definitions
    class operatedBy(ObjectProperty, FunctionalProperty):
        domain = [Route]
        range = [Agency]


    @fetch_definitions
    class operatesRoute(ObjectProperty):
        inverse_property = operatedBy


    @fetch_definitions
    class route_short_name(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [text]


    @fetch_definitions
    class route_long_name(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [text]


    @fetch_definitions
    class route_desc(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [text]


    @fetch_definitions
    class route_type(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [OneOf([0, 1, 2, 3, 4, 5, 6, 7, 11, 12])]




    @fetch_definitions
    class route_url(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [url]


    @fetch_definitions
    class route_color(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [color]


    @fetch_definitions
    class route_text_color(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [color]


    @fetch_definitions
    class route_sort_order(DataProperty, FunctionalProperty):
        domain = [Route]

    g.add((URIRef(route_sort_order.iri), RDFS.range, XSD.nonNegativeInteger))


    @fetch_definitions
    class continuous_pickup(DataProperty, FunctionalProperty):
        domain = [Or([Route, StopTime])]
        range = [OneOf([0, 1, 2, 3])]


    @fetch_definitions
    class continuous_drop_off(DataProperty, FunctionalProperty):
        domain = [Or([Route, StopTime])]
        range = [OneOf([0, 1, 2, 3])]


    @fetch_definitions
    class network_id(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [id]


    # region Routes DL

    Route.is_a.extend([
        route_id.exactly(1),
        agency_id.max(1),
        route_short_name.max(1),
        route_long_name.max(1),
        route_desc.max(1),
        route_type.exactly(1),
        route_url.max(1),
        route_color.max(1),
        route_text_color.max(1),
        route_sort_order.max(1),
        continuous_pickup.max(1),
        continuous_drop_off.max(1),
        network_id.max(1),
        cemv_support.max(1)
    ])


    @fetch_definitions
    class TramRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(0),
            ])
        ]




    @fetch_definitions
    class SubwayRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(1),
            ])
        ]




    @fetch_definitions
    class RailRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(2),
            ])
        ]




    @fetch_definitions
    class BusRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(3),
            ])
        ]



    @fetch_definitions
    class FerryRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(4),
            ])
        ]




    @fetch_definitions
    class CableTramRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(5),
            ])
        ]




    @fetch_definitions
    class AerialLiftRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(6),
            ])
        ]




    @fetch_definitions
    class FunicularRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(7),
            ])
        ]




    @fetch_definitions
    class TrolleybusRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(11),
            ])
        ]

    @fetch_definitions
    class MonorailRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(12),
            ])
        ]

    AllDisjoint([
        TramRoute,
        SubwayRoute,
        RailRoute,
        BusRoute,
        FerryRoute,
        CableTramRoute,
        AerialLiftRoute,
        FunicularRoute,
        TrolleybusRoute,
        MonorailRoute,
    ])


    # Pickup and dropoff
    @fetch_definitions
    class RecordWithPickupInformation(Thing):
        pass


    @fetch_definitions
    class ContinuousPickupAvailable(RecordWithPickupInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(0)
            ])
        ]


    @fetch_definitions
    class ContinuousPickupUnavailable(RecordWithPickupInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                Or([
                    continuous_pickup.value(1),
                    continuous_pickup.exactly(0)
                ])
            ])
        ]


    @fetch_definitions
    class AgencyCoordinationRequiredForPickup(
        RecordWithPickupInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(2)
            ])
        ]


    @fetch_definitions
    class DriverCoordinationRequiredForPickup(
        RecordWithPickupInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(3)
            ])
        ]


    AllDisjoint([
        ContinuousPickupAvailable,
        ContinuousPickupUnavailable,
        AgencyCoordinationRequiredForPickup,
        DriverCoordinationRequiredForPickup,
    ])


    @fetch_definitions
    class RecordWithDropOffInformation(Thing):
        pass


    @fetch_definitions
    class ContinuousDropOffAvailable(RecordWithDropOffInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(0)
            ])
        ]


    @fetch_definitions
    class ContinuousDropOffUnavailable(RecordWithDropOffInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                Or([
                    continuous_pickup.value(1),
                    continuous_pickup.exactly(0)
                ])
            ])
        ]


    @fetch_definitions
    class AgencyCoordinationRequiredForDropOff(
        RecordWithDropOffInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(2)
            ])
        ]


    @fetch_definitions
    class requiresCoordinationWithAgency(ObjectProperty):
        domain = [
            Or([
                Route,
                StopTime
            ])
        ]
        range = [Agency]

    AgencyCoordinationRequiredForPickup.is_a.extend([
        requiresCoordinationWithAgency.exactly(1)
    ])

    AgencyCoordinationRequiredForDropOff.is_a.extend([
        requiresCoordinationWithAgency.exactly(1)
    ])


    @fetch_definitions
    class DriverCoordinationRequiredForDropOff(RecordWithDropOffInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(3)
            ])
        ]


    AllDisjoint([
        ContinuousDropOffAvailable,
        ContinuousDropOffUnavailable,
        AgencyCoordinationRequiredForDropOff,
        DriverCoordinationRequiredForDropOff,
    ])


    @fetch_definitions
    class RouteWithCEMVSupport(Route, RecordWithCEMVSupport):
        equivalent_to = [
            Route &
            cemv_support.value(1)
        ]


    @fetch_definitions
    class RouteWithoutCEMVSupport(Route, RecordWithoutCEMVSupport):
        equivalent_to = [
            Route &
            cemv_support.value(2)
        ]


    AllDisjoint([
        RouteWithCEMVSupport,
        RouteWithoutCEMVSupport,
    ])

# region Trips

with gtfs:

    @fetch_definitions
    class hasRoute(ObjectProperty, FunctionalProperty):
        domain = [Trip]
        range = [Route]


    @fetch_definitions
    class isRouteOf(ObjectProperty):
        inverse_property = hasRoute


    @fetch_definitions
    class hasService(ObjectProperty, FunctionalProperty):
        domain = [Trip]
        range = [Service]


    @fetch_definitions
    class isServiceOf(ObjectProperty):
        inverse_property = hasService


    @fetch_definitions
    class trip_id(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [id]


    # Add the trip_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(trip_id.iri)])
    g.add((URIRef(Trip.iri), OWL.hasKey, list_node))


    @fetch_definitions
    class trip_headsign(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [text]


    @fetch_definitions
    class trip_short_name(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [text]


    @fetch_definitions
    class direction_id(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class block_id(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [id]


    @fetch_definitions
    class hasShape(ObjectProperty, FunctionalProperty):
        domain = [Trip]
        range = [Shape]


    @fetch_definitions
    class isShapeOf(ObjectProperty):
        inverse_property = hasShape


    @fetch_definitions
    class wheelchair_accessible(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1, 2])]


    @fetch_definitions
    class bikes_allowed(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1, 2])]




    @fetch_definitions
    class cars_allowed(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1, 2])]


    @fetch_definitions
    class safe_duration_factor(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [float]


    @fetch_definitions
    class safe_duration_offset(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [float]


    # region Trips DL

    Trip.is_a.extend([
        hasRoute.exactly(1),
        hasService.exactly(1),
        trip_id.exactly(1),
        trip_headsign.max(1),
        trip_short_name.max(1),
        direction_id.max(1),
        block_id.max(1),
        hasShape.max(1),
        wheelchair_accessible.max(1),
        bikes_allowed.max(1),
        cars_allowed.max(1)
    ])


    @fetch_definitions
    class TripInDirectionA(Trip):
        equivalent_to = [
            Trip &
            direction_id.value(0)
        ]


    @fetch_definitions
    class TripInDirectionB(Trip):
        equivalent_to = [
            Trip &
            direction_id.value(1)
        ]


    AllDisjoint([
        TripInDirectionA,
        TripInDirectionB,
    ])


    @fetch_definitions
    class WheelchairAccessibleTrip(RecordWithAccessibilityInformation):
        equivalent_to = [
            Trip &
            wheelchair_accessible.value(1)
        ]


    @fetch_definitions
    class WheelchairInaccessibleTrip(RecordWithAccessibilityInformation):
        equivalent_to = [
            Trip &
            wheelchair_accessible.value(2)
        ]


    AllDisjoint([
        WheelchairAccessibleTrip,
        WheelchairInaccessibleTrip
    ])


    # bikes_allowed

    @fetch_definitions
    class BicycleAccessibleTrip(Trip):
        equivalent_to = [
            Trip &
            bikes_allowed.value(1)
        ]


    @fetch_definitions
    class BicycleInaccessibleTrip(Trip):
        equivalent_to = [
            Trip &
            bikes_allowed.value(2)
        ]


    AllDisjoint([
        BicycleAccessibleTrip,
        BicycleInaccessibleTrip
    ])


    # cars_allowed
    @fetch_definitions
    class CarAccessibleTrip(Trip):
        equivalent_to = [
            Trip &
            cars_allowed.value(1)
        ]


    @fetch_definitions
    class CarInaccessibleTrip(Trip):
        equivalent_to = [
            Trip &
            cars_allowed.value(2)
        ]


    AllDisjoint([
        CarAccessibleTrip,
        CarInaccessibleTrip
    ])

# region Stop Times

with gtfs:

    @fetch_definitions
    class hasTrip(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [Trip]


    @fetch_definitions
    class isTripOf(ObjectProperty, FunctionalProperty):
        inverse_property = hasTrip


    @fetch_definitions
    class arrival_time(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]



    @fetch_definitions
    class departure_time(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]



    @fetch_definitions
    class hasStopLocation(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [StopLocation]


    @fetch_definitions
    class isStopLocationOf(ObjectProperty):
        inverse_property = hasStopLocation


    @fetch_definitions
    class hasLocationGroup(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [LocationGroup]


    @fetch_definitions
    class isLocationGroupOf(ObjectProperty):
        inverse_property = hasLocationGroup


    @fetch_definitions
    class hasLocation(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [Location]


    @fetch_definitions
    class isLocationOf(ObjectProperty):
        inverse_property = hasLocation


    @fetch_definitions
    class stop_sequence(DataProperty, FunctionalProperty):
        domain = [StopTime]

    g.add((URIRef(stop_sequence.iri), RDFS.range, XSD.nonNegativeInteger))

    # Add the trip_id and stop_sequence as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(stop_sequence.iri), URIRef(hasTrip.iri)])
    g.add((URIRef(StopTime.iri), OWL.hasKey, list_node))


    @fetch_definitions
    class stop_headsign(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [text]



    @fetch_definitions
    class start_pickup_drop_off_window(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]


    @fetch_definitions
    class end_pickup_drop_off_window(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]


    @fetch_definitions
    class pickup_type(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [OneOf([0, 1, 2, 3])]


    @fetch_definitions
    class drop_off_type(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [OneOf([0, 1, 2, 3])]


    @fetch_definitions
    class shape_dist_traveled(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [non_negative_float]



    @fetch_definitions
    class timepoint(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [OneOf([0, 1])]


    @fetch_definitions
    class pickup_booking_rule_id(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [BookingRule]


    @fetch_definitions
    class drop_off_booking_rule_id(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [BookingRule]

# region Stop Times DL

    StopTime.is_a.extend([
        hasTrip.max(1),
        arrival_time.max(1),
        departure_time.max(1),
        hasStopLocation.max(1),
        hasLocationGroup.max(1),
        hasLocation.max(1),
        stop_sequence.exactly(1),
        stop_headsign.max(1),
        start_pickup_drop_off_window.max(1),
        end_pickup_drop_off_window.max(1),
        pickup_type.max(1),
        drop_off_type.max(1),
        continuous_pickup.max(1),
        continuous_drop_off.max(1),
        shape_dist_traveled.max(1),
        timepoint.max(1),
        pickup_booking_rule_id.max(1),
        drop_off_booking_rule_id.max(1)
    ])


    @fetch_definitions
    class ExactStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                timepoint.value(1)
            ])
        ]


    @fetch_definitions
    class ApproximateStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                timepoint.value(0)
            ])
        ]

    AllDisjoint([
        ExactStopTime,
        ApproximateStopTime,
    ])


    @fetch_definitions
    class RegularPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(0)
            ])
        ]


    @fetch_definitions
    class NoPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(1)
            ])
        ]


    @fetch_definitions
    class AgencyCoordinatedPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(2)
            ])
        ]


    @fetch_definitions
    class DriverCoordinatedPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(3)
            ])
        ]

    AllDisjoint([
        RegularPickupStopTime,
        NoPickupStopTime,
        AgencyCoordinatedPickupStopTime,
        DriverCoordinatedPickupStopTime,
    ])


    @fetch_definitions
    class RegularDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(0)
            ])
        ]


    @fetch_definitions
    class NoDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(1)
            ])
        ]


    @fetch_definitions
    class AgencyCoordinatedDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(2)
            ])
        ]


    @fetch_definitions
    class DriverCoordinatedDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(3)
            ])
        ]


    AllDisjoint([
        RegularDropOffStopTime,
        NoDropOffStopTime,
        AgencyCoordinatedDropOffStopTime,
        DriverCoordinatedDropOffStopTime,
    ])


# region Services

with gtfs:
    @fetch_definitions
    class service_id(DataProperty, FunctionalProperty):
        domain = [Service]
        range = [id]


    # Add the trip_id and stop_sequence as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(service_id.iri)])
    g.add((URIRef(CalendarService.iri), OWL.hasKey, list_node))


    @fetch_definitions
    class monday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class tuesday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class wednesday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class thursday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]



    @fetch_definitions
    class friday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class saturday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class sunday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]




    @fetch_definitions
    class start_date(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [dateType]


    @fetch_definitions
    class end_date(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [dateType]


    @fetch_definitions
    class date(DataProperty, FunctionalProperty):
        domain = [CalendarDateService]
        range = [dateType]


    # Add the trip_id and stop_sequence as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(service_id.iri), URIRef(date.iri)])
    g.add((URIRef(CalendarDateService.iri), OWL.hasKey, list_node))


    @fetch_definitions
    class exception_type(DataProperty, FunctionalProperty):
        domain = [CalendarDateService]
        range = [OneOf([1, 2])]


    # region Service DL

    CalendarService.equivalent_to = [
        And([
            Service,
            start_date.exactly(1),
            end_date.exactly(1)
        ])
    ]

    CalendarDateService.equivalent_to = [
        And([
            Service,
            date.exactly(1),
            exception_type.exactly(1)
        ])
    ]

    Service.is_a.extend([
        service_id.exactly(1),
    ])

    CalendarService.is_a.extend([
        monday.exactly(1),
        tuesday.exactly(1),
        wednesday.exactly(1),
        thursday.exactly(1),
        friday.exactly(1),
        saturday.exactly(1),
        sunday.exactly(1),
        start_date.exactly(1),
        end_date.exactly(1),
    ])


    @fetch_definitions
    class MondayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                monday.value(1)
            ])
        ]


    @fetch_definitions
    class TuesdayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                tuesday.value(1)
            ])
        ]


    @fetch_definitions
    class WednesdayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                wednesday.value(1)
            ])
        ]


    @fetch_definitions
    class ThursdayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                thursday.value(1)
            ])
        ]


    @fetch_definitions
    class FridayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                friday.value(1)
            ])
        ]


    @fetch_definitions
    class SaturdayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                saturday.value(1)
            ])
        ]


    @fetch_definitions
    class SundayService(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                sunday.value(1)
            ])
        ]

    CalendarDateService.is_a.extend([
        date.exactly(1),
        exception_type.exactly(1),
    ])


    @fetch_definitions
    class AddedService(CalendarDateService):
        equivalent_to = [
            And([
                CalendarDateService,
                exception_type.value(1)
            ])
        ]


    @fetch_definitions
    class RemovedService(CalendarDateService):
        equivalent_to = [
            And([
                CalendarDateService,
                exception_type.value(2)
            ])
        ]


    AllDisjoint([
        AddedService,
        RemovedService,
    ])


# SKOS mappings to GTFS-bench
with gtfs:
    # Close matches
    g.add((URIRef(Agency.iri), SKOS.closeMatch, GTFS_LINKED.Agency))
    g.add((URIRef(Route.iri), SKOS.closeMatch, GTFS_LINKED.Route))
    g.add((URIRef(Trip.iri), SKOS.closeMatch, GTFS_LINKED.Trip))
    g.add((URIRef(StopTime.iri), SKOS.closeMatch, GTFS_LINKED.StopTime))
    g.add((URIRef(Service.iri), SKOS.closeMatch, GTFS_LINKED.Service))
    g.add((URIRef(Shape.iri), SKOS.closeMatch, GTFS_LINKED.Shape))
    g.add((URIRef(Level.iri), SKOS.closeMatch, GTFS_LINKED.Level))
    g.add((URIRef(Station.iri), SKOS.closeMatch, GTFS_LINKED.Station))
    g.add((URIRef(Platform.iri), SKOS.closeMatch, GTFS_LINKED.Platform))
    g.add((URIRef(BoardingArea.iri), SKOS.closeMatch, GTFS_LINKED.BoardingArea))
    g.add((URIRef(GenericNode.iri), SKOS.closeMatch, GTFS_LINKED.GenericNode))
    g.add((URIRef(EntranceOrExit.iri), SKOS.closeMatch, GTFS_LINKED.StationEntrance))
    g.add((URIRef(Stop.iri), SKOS.closeMatch, GTFS_LINKED.Stop))

    # Broad matches
    g.add((URIRef(StopOrPlatform.iri), SKOS.broadMatch, GTFS_LINKED.Location))
    g.add((URIRef(ParentlessStopLocation.iri), SKOS.broadMatch, GTFS_LINKED.Location))
    g.add((URIRef(ChildStopLocation.iri), SKOS.broadMatch, GTFS_LINKED.Location))
    g.add((URIRef(ParentStopLocation.iri), SKOS.broadMatch, GTFS_LINKED.Location))

    # Related matches
    g.add((URIRef(Location.iri), SKOS.relatedMatch, GTFS_LINKED.Location))
    g.add((URIRef(CalendarService.iri), SKOS.relatedMatch, GTFS_LINKED.CalendarRule))
    g.add((URIRef(CalendarDateService.iri), SKOS.relatedMatch, GTFS_LINKED.CalendarDateRule))
    g.add((URIRef(LocationGroup.iri), SKOS.relatedMatch, GTFS_LINKED.Location))
    g.add((URIRef(BookingRule.iri), SKOS.relatedMatch, GTFS_LINKED.ServiceRule))

    g.add((URIRef(StopLocation.iri), SKOS.relatedMatch, GTFS_LINKED.Location))
    g.add((URIRef(StopLocation.iri), SKOS.relatedMatch, GTFS_LINKED.Stop))


    g.add((URIRef(TramRoute.iri), SKOS.relatedMatch, GTFS_LINKED.LightRail))
    g.add((URIRef(SubwayRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Subway))
    g.add((URIRef(RailRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Rail))
    g.add((URIRef(BusRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Bus))
    g.add((URIRef(FerryRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Ferry))
    g.add((URIRef(CableTramRoute.iri), SKOS.relatedMatch, GTFS_LINKED.CableTram))
    g.add((URIRef(AerialLiftRoute.iri), SKOS.relatedMatch, GTFS_LINKED.CableCar))
    g.add((URIRef(FunicularRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Funicular))
    g.add((URIRef(TrolleybusRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Trolleybus))
    g.add((URIRef(MonorailRoute.iri), SKOS.relatedMatch, GTFS_LINKED.Monorail))


    # Wheelchair accessibility
    g.add((URIRef(WheelchairAccessibleTrip.iri), SKOS.relatedMatch, GTFS_LINKED.WheelchairAccessible))
    g.add((URIRef(WheelchairInaccessibleTrip.iri), SKOS.relatedMatch, GTFS_LINKED.NotWheelchairAccessible))

    g.add((URIRef(WheelchairAccessibleStopLocation.iri), SKOS.relatedMatch, GTFS_LINKED.WheelchairAccessible))
    g.add((URIRef(WheelchairInaccessibleStopLocation.iri), SKOS.relatedMatch, GTFS_LINKED.NotWheelchairAccessible))

    g.add((URIRef(WheelchairAccessiblePlatform.iri), SKOS.relatedMatch, GTFS_LINKED.WheelchairAccessible))
    g.add((URIRef(WheelchairInaccessiblePlatform.iri), SKOS.relatedMatch, GTFS_LINKED.NotWheelchairAccessible))

    g.add((URIRef(WheelchairAccessibleEntranceOrExit.iri), SKOS.relatedMatch, GTFS_LINKED.WheelchairAccessible))
    g.add((URIRef(WheelchairInaccessibleEntranceOrExit.iri), SKOS.relatedMatch, GTFS_LINKED.NotWheelchairAccessible))

    g.add((URIRef(WheelchairAccessibleParentlessStop.iri), SKOS.relatedMatch, GTFS_LINKED.WheelchairAccessible))
    g.add((URIRef(WheelchairInaccessibleParentlessStop.iri), SKOS.relatedMatch, GTFS_LINKED.NotWheelchairAccessible))

    # Bicycle accessibility
    g.add((URIRef(BicycleAccessibleTrip.iri), SKOS.relatedMatch, GTFS_LINKED.bikesAllowed))
    g.add((URIRef(BicycleInaccessibleTrip.iri), SKOS.relatedMatch, GTFS_LINKED.bikesAllowed))

    # Regular pickup/drop-off
    g.add((URIRef(RegularPickupStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.Regular))
    g.add((URIRef(RegularDropOffStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.Regular))

    # Unavailable pickup/drop-off
    g.add((URIRef(NoPickupStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.NotAvailable))
    g.add((URIRef(NoDropOffStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.NotAvailable))

    # Agency coordination
    g.add((URIRef(AgencyCoordinatedPickupStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.MustPhone))
    g.add((URIRef(AgencyCoordinatedDropOffStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.MustPhone))

    # Driver coordination
    g.add((URIRef(DriverCoordinatedPickupStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.MustCoordinateWithDriver))
    g.add((URIRef(DriverCoordinatedDropOffStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.MustCoordinateWithDriver))

    # Continuous pickup
    g.add((URIRef(ContinuousPickupAvailable.iri), SKOS.relatedMatch, GTFS_LINKED.ContinuousAvailable))
    g.add((URIRef(ContinuousPickupUnavailable.iri), SKOS.relatedMatch, GTFS_LINKED.ContinuousNotAvailable))
    g.add((URIRef(AgencyCoordinationRequiredForPickup.iri), SKOS.relatedMatch, GTFS_LINKED.MustPhoneForContinuous))
    g.add((URIRef(DriverCoordinationRequiredForPickup.iri), SKOS.relatedMatch, GTFS_LINKED.MustCoordinateWithDriverForContinuous))

    # Continuous drop-off
    g.add((URIRef(ContinuousDropOffAvailable.iri), SKOS.relatedMatch, GTFS_LINKED.ContinuousAvailable))
    g.add((URIRef(ContinuousDropOffUnavailable.iri), SKOS.relatedMatch, GTFS_LINKED.ContinuousNotAvailable))
    g.add((URIRef(AgencyCoordinationRequiredForDropOff.iri), SKOS.relatedMatch, GTFS_LINKED.MustPhoneForContinuous))
    g.add((URIRef(DriverCoordinationRequiredForDropOff.iri), SKOS.relatedMatch, GTFS_LINKED.MustCoordinateWithDriverForContinuous))

    # Stop-time precision
    g.add((URIRef(ExactStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.timepoint))
    g.add((URIRef(ApproximateStopTime.iri), SKOS.relatedMatch, GTFS_LINKED.timepoint))

    # Service exceptions
    g.add((URIRef(AddedService.iri), SKOS.relatedMatch, GTFS_LINKED.exceptionType))
    g.add((URIRef(RemovedService.iri), SKOS.relatedMatch, GTFS_LINKED.exceptionType))

    # Trip direction
    g.add((URIRef(TripInDirectionA.iri), SKOS.relatedMatch, GTFS_LINKED.direction))
    g.add((URIRef(TripInDirectionB.iri), SKOS.relatedMatch, GTFS_LINKED.direction))

    # Agency properties
    g.add((URIRef(agency_id.iri), SKOS.closeMatch, GTFS_LINKED.id))
    g.add((URIRef(agency_name.iri), SKOS.closeMatch, GTFS_LINKED.name))
    g.add((URIRef(agency_url.iri), SKOS.closeMatch, GTFS_LINKED.url))
    g.add((URIRef(agency_timezone.iri), SKOS.closeMatch, GTFS_LINKED.timezone))
    g.add((URIRef(agency_lang.iri), SKOS.closeMatch, GTFS_LINKED.language))
    g.add((URIRef(agency_phone.iri), SKOS.closeMatch, GTFS_LINKED.phoneNumber))
    g.add((URIRef(agency_fare_url.iri), SKOS.closeMatch, GTFS_LINKED.fareUrl))

    # Route properties
    g.add((URIRef(route_id.iri), SKOS.closeMatch, GTFS_LINKED.id))
    g.add((URIRef(route_long_name.iri), SKOS.closeMatch, GTFS_LINKED.longName))
    g.add((URIRef(route_short_name.iri), SKOS.closeMatch, GTFS_LINKED.shortName))
    g.add((URIRef(route_desc.iri), SKOS.closeMatch, GTFS_LINKED.desc))
    g.add((URIRef(route_color.iri), SKOS.closeMatch, GTFS_LINKED.color))
    g.add((URIRef(route_text_color.iri), SKOS.closeMatch, GTFS_LINKED.textColor))
    g.add((URIRef(route_sort_order.iri), SKOS.closeMatch, GTFS_LINKED.sortOrder))
    g.add((URIRef(route_url.iri), SKOS.closeMatch, GTFS_LINKED.url))

    # Trip properties
    g.add((URIRef(trip_id.iri), SKOS.closeMatch, GTFS_LINKED.id))
    g.add((URIRef(trip_headsign.iri), SKOS.closeMatch, GTFS_LINKED.headsign))
    g.add((URIRef(trip_short_name.iri), SKOS.closeMatch, GTFS_LINKED.shortName))

    # Stop properties
    g.add((URIRef(stop_id.iri), SKOS.closeMatch, GTFS_LINKED.id))
    g.add((URIRef(stop_name.iri), SKOS.closeMatch, GTFS_LINKED.name))
    g.add((URIRef(stop_code.iri), SKOS.closeMatch, GTFS_LINKED.code))
    g.add((URIRef(stop_desc.iri), SKOS.closeMatch, GTFS_LINKED.desc))
    g.add((URIRef(stop_url.iri), SKOS.closeMatch, GTFS_LINKED.url))
    g.add((URIRef(stop_timezone.iri), SKOS.closeMatch, GTFS_LINKED.timezone))
    g.add((URIRef(stop_lat.iri), SKOS.closeMatch, GTFS_LINKED.latitude))
    g.add((URIRef(stop_lon.iri), SKOS.closeMatch, GTFS_LINKED.longitude))
    g.add((URIRef(platform_code.iri), SKOS.closeMatch, GTFS_LINKED.platformCode))

    # Stop-time properties
    g.add((URIRef(arrival_time.iri), SKOS.closeMatch, GTFS_LINKED.arrivalTime))
    g.add((URIRef(departure_time.iri), SKOS.closeMatch, GTFS_LINKED.departureTime))
    g.add((URIRef(stop_sequence.iri), SKOS.closeMatch, GTFS_LINKED.stopSequence))
    g.add((URIRef(stop_headsign.iri), SKOS.closeMatch, GTFS_LINKED.headsign))
    g.add((URIRef(shape_dist_traveled.iri), SKOS.closeMatch, GTFS_LINKED.distanceTraveled))

    # Calendar properties
    g.add((URIRef(start_date.iri), SKOS.closeMatch, GTFS_LINKED.startDate))
    g.add((URIRef(end_date.iri), SKOS.closeMatch, GTFS_LINKED.endDate))
    g.add((URIRef(date.iri), SKOS.closeMatch, GTFS_LINKED.date))

    # Object properties
    g.add((URIRef(operatedBy.iri), SKOS.closeMatch, GTFS_LINKED.agency))
    g.add((URIRef(hasRoute.iri), SKOS.closeMatch, GTFS_LINKED.route))
    g.add((URIRef(hasService.iri), SKOS.closeMatch, GTFS_LINKED.service))
    g.add((URIRef(hasShape.iri), SKOS.closeMatch, GTFS_LINKED.shape))
    g.add((URIRef(hasTrip.iri), SKOS.closeMatch, GTFS_LINKED.trip))
    g.add((URIRef(hasStopLocation.iri), SKOS.closeMatch, GTFS_LINKED.stop))
    g.add((URIRef(hasParentStation.iri), SKOS.closeMatch, GTFS_LINKED.parentStation))
    g.add((URIRef(hasLevel.iri), SKOS.closeMatch, GTFS_LINKED.level))

    # Properties with different representations
    g.add((URIRef(route_type.iri), SKOS.relatedMatch, GTFS_LINKED.routeType))
    g.add((URIRef(location_type.iri), SKOS.relatedMatch, GTFS_LINKED.locationType))
    g.add((URIRef(wheelchair_accessible.iri), SKOS.relatedMatch, GTFS_LINKED.wheelchairAccessible))
    g.add((URIRef(wheelchair_boarding.iri), SKOS.relatedMatch, GTFS_LINKED.wheelchairAccessible))
    g.add((URIRef(bikes_allowed.iri), SKOS.relatedMatch, GTFS_LINKED.bikesAllowed))
    g.add((URIRef(direction_id.iri), SKOS.relatedMatch, GTFS_LINKED.direction))
    g.add((URIRef(pickup_type.iri), SKOS.relatedMatch, GTFS_LINKED.pickupType))
    g.add((URIRef(drop_off_type.iri), SKOS.relatedMatch, GTFS_LINKED.dropOffType))
    g.add((URIRef(continuous_pickup.iri), SKOS.relatedMatch, GTFS_LINKED.continuousPickup))
    g.add((URIRef(continuous_drop_off.iri), SKOS.relatedMatch, GTFS_LINKED.continuousDropOff))
    g.add((URIRef(exception_type.iri), SKOS.relatedMatch, GTFS_LINKED.exceptionType))
    g.add((URIRef(timepoint.iri), SKOS.relatedMatch, GTFS_LINKED.timepoint))

def build_dl_ontology():
    with tempfile.NamedTemporaryFile(suffix=".rdf", delete=True) as tmp:
        gtfs.save(file=tmp.name)

        g = Graph()
        g.parse(tmp.name, format="xml")

        g.bind("", GTFS)
        g.bind("widoco", WIDOCO)

        g.serialize(ONTOLOGY_FILE.resolve(), format="ttl")

    return gtfs