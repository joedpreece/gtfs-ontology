import pandas as pd
import yaml
from rdflib.collection import Collection
from pathlib import Path

from owlready2 import *
from rdflib import Namespace, Graph, OWL, DCTERMS, VANN, URIRef, Literal, XSD, BNode, \
    RDF, RDFS

from gtfs_ontology import gtfs_owl_iri, ONTOLOGY_FILE, ONTOLOGY_PREFIX

# Set the ontology version
ONTOLOGY_VERSION = "0.4.0"

# Set the creation date
creation_date = datetime.date(2026, 11, 4)

# Import the definitions and WIDOCO documentation
FILE_DIR = Path(__file__).resolve()
DEFINITIONS = FILE_DIR / ".." / ".." / "definitions.yaml"
ABSTRACT = FILE_DIR / ".." / "abstract.md"
INTRODUCTION = FILE_DIR / ".." / "intro.md"
DESCRIPTION = FILE_DIR / ".." / "description.md"

with open(DEFINITIONS.resolve(), "r") as f:
    definitions = yaml.safe_load(f)

# with open(INTRODUCTION.resolve(), "r", encoding="utf-8") as f:
#     intro_text = f.read()
#
# with open(ABSTRACT.resolve(), "r", encoding="utf-8") as f:
#     abstract_text = f.read()
#
# with open(DESCRIPTION.resolve(), "r", encoding="utf-8") as f:
#     description_text = f.read()

# Create additional namespaces required for the ontology
GTFS = Namespace(f"{gtfs_owl_iri}#")
SCHEMA = Namespace("https://schema.org/")
BIBO = Namespace("http://purl.org/ontology/bibo/")
WIDOCO = Namespace("https://w3id.org/widoco/vocab#")

gtfs = get_ontology(gtfs_owl_iri)
gtfs_uri_ref = URIRef(gtfs_owl_iri)

# region Ontology metadata
with gtfs:
    g = default_world.as_rdflib_graph()

    gtfs.metadata.label = [locstr(ONTOLOGY_PREFIX, "en")]

    g.add((gtfs_uri_ref, OWL.versionIRI, URIRef(f"{gtfs_owl_iri}/{ONTOLOGY_VERSION}")))
    g.add((gtfs_uri_ref, OWL.versionInfo, Literal(ONTOLOGY_VERSION)))
    g.add((gtfs_uri_ref, DCTERMS.title, Literal("A GTFS Application Ontology")))
    g.add((gtfs_uri_ref, DCTERMS.source,
           URIRef("https://gtfs.org/documentation/overview/")))
    g.add((gtfs_uri_ref, DCTERMS.license,
           URIRef("https://creativecommons.org/licenses/by/4.0")))
    g.add((gtfs_uri_ref, DCTERMS.created, Literal(creation_date, datatype=XSD.date)))
    g.add((gtfs_uri_ref, VANN.preferredNamespaceUri, gtfs_uri_ref))
    g.add((gtfs_uri_ref, VANN.preferredNamespacePrefix, Literal("gtfs")))
    # g.add((bustimes_uri_ref, BIBO.doi, Literal("10.5281/zenodo.6940891"))) # TODO Change before release
    # g.add((gtfs_uri_ref, WIDOCO.introduction, Literal(intro_text)))
    # g.add((gtfs_uri_ref, DCTERMS.abstract, Literal(abstract_text)))
    # g.add((gtfs_uri_ref, DCTERMS.description, Literal(description_text)))

    # Add the annotation properties to comply with DL profile.
    g.add((DCTERMS.title, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.source, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.license, RDF.type, OWL.AnnotationProperty))
    g.add((DCTERMS.created, RDF.type, OWL.AnnotationProperty))
    g.add((VANN.preferredNamespaceUri, RDF.type, OWL.AnnotationProperty))
    g.add((VANN.preferredNamespacePrefix, RDF.type, OWL.AnnotationProperty))

# region Add the datatypes to comply with DL profile.

with gtfs:

    class color(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str, pattern=r"^[0-9A-F]{6}$")
        ]


    g.add((URIRef(color.iri), RDFS.label, Literal("color", "en")))
    g.add((URIRef(color.iri), RDFS.comment, Literal(definitions["color"], "en")))


    class currency_code(Datatype):
        dfs = pd.read_html("https://en.wikipedia.org/wiki/ISO_4217#Active_codes",
                           storage_options={'User-Agent': 'Mozilla/5.0'})
        equivalent_to = [OneOf(dfs[1]["Code"].tolist())]


    g.add((URIRef(currency_code.iri), RDFS.label, Literal("currency code", "en")))
    g.add((URIRef(currency_code.iri), RDFS.comment, Literal(definitions["currency_code"], "en")))


    class currency_amount(Datatype):
        pass

    g.add((URIRef(currency_amount.iri), RDFS.label, Literal("currency amount", "en")))
    g.add((URIRef(currency_amount.iri), OWL.equivalentClass, XSD.string))
    g.add((URIRef(currency_amount.iri), RDFS.comment, Literal(definitions["currency_amount"], "en")))

    class dateType(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str,
                                pattern=r"^\d{4}(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])$")
        ]

    g.add((URIRef(dateType.iri), RDFS.label, Literal("date", "en")))
    g.add((URIRef(dateType.iri), RDFS.comment, Literal(definitions["date"], "en")))


    class email(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str,
                                pattern=r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")
        ]


    g.add((URIRef(email.iri), RDFS.label, Literal("email", "en")))
    g.add((URIRef(email.iri), RDFS.comment,
           Literal(definitions["email"], "en")))

    class id(Datatype):
        pass


    g.add((URIRef(id.iri), RDFS.label, Literal("id", "en")))
    g.add((URIRef(id.iri), OWL.equivalentClass, XSD.string))
    g.add((URIRef(id.iri), RDFS.comment,
           Literal(definitions["id"], "en")))

    class language_code(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str,
                                pattern=r"^[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})*$")
        ]


    g.add((URIRef(language_code.iri), RDFS.label, Literal("language code", "en")))
    g.add((URIRef(language_code.iri), RDFS.comment,
           Literal(definitions["language_code"], "en")))

    class latitude(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=float, min_inclusive=-90,
                                max_inclusive=90)
        ]


    g.add((URIRef(latitude.iri), RDFS.label, Literal("latitude", "en")))
    g.add((URIRef(latitude.iri), RDFS.comment,
           Literal(definitions["latitude"], "en")))

    class longitude(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=float, min_inclusive=-180,
                                max_inclusive=180)
        ]


    g.add((URIRef(longitude.iri), RDFS.label, Literal("longitude", "en")))
    g.add((URIRef(longitude.iri), RDFS.comment,
           Literal(definitions["longitude"], "en")))

    class nonNegativeFloat(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=float, min_inclusive=0)
        ]


    g.add(
        (URIRef(nonNegativeFloat.iri), RDFS.label, Literal("non-negative float", "en")))


    class phone_number(Datatype):
        pass

    g.add((URIRef(phone_number.iri), RDFS.label, Literal("phone number", "en")))
    g.add((URIRef(phone_number.iri), OWL.equivalentClass, XSD.string))
    g.add((URIRef(phone_number.iri), RDFS.comment,
           Literal(definitions["phone_number"], "en")))

    class time(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str, pattern=r"^\d+:[0-5]\d:[0-5]\d$")
        ]


    g.add((URIRef(time.iri), RDFS.label, Literal("time", "en")))
    g.add((URIRef(time.iri), RDFS.comment,
           Literal(definitions["time"], "en")))

    class local_time(Datatype):
        equivalent_to = [
            ConstrainedDatatype(base_datatype=str, pattern=r"^\d+:[0-5]\d:[0-5]\d$")
        ]


    g.add((URIRef(local_time.iri), RDFS.label, Literal("local time", "en")))
    g.add((URIRef(local_time.iri), RDFS.comment,
           Literal(definitions["local_time"], "en")))

    class text(Datatype):
        pass

    g.add((URIRef(text.iri), RDFS.label, Literal("text", "en")))
    g.add((URIRef(text.iri), OWL.equivalentClass, XSD.string))
    g.add((URIRef(text.iri), RDFS.comment,
           Literal(definitions["text"], "en")))


    class timezone(Datatype):
        dfs = pd.read_html(
            "https://en.wikipedia.org/wiki/List_of_tz_database_time_zones",
            storage_options={'User-Agent': 'Mozilla/5.0'})
        equivalent_to = [OneOf(dfs[0][('TZ identifier', 'TZ identifier')].tolist())]


    g.add((URIRef(timezone.iri), RDFS.label, Literal("timezone", "en")))
    g.add((URIRef(timezone.iri), RDFS.comment, Literal("timezone", "en")))


    class url(Datatype):
        pass

    g.add((URIRef(url.iri), RDFS.label, Literal("url", "en")))
    g.add((URIRef(url.iri), OWL.equivalentClass, XSD.anyURI))
    g.add((URIRef(url.iri), RDFS.comment, Literal("url", "en")))

# region Define the classes
with gtfs:
    class Agency(Thing):
        comment = [locstr(definitions["Agency"], "en")]
        label = [locstr("Agency", "en")]


    class StopLocation(Thing):
        comment = [locstr(definitions["Stop"], "en")]
        label = [locstr("Stop Location", "en")]


    class Route(Thing):
        comment = [locstr(definitions["Route"], "en")]
        label = [locstr("Route", "en")]


    class Trip(Thing):
        comment = [locstr(definitions["Trip"], "en")]
        label = [locstr("Trip", "en")]


    class StopTime(Thing):
        comment = [locstr(definitions["StopTime"], "en")]
        label = [locstr("Stop Time", "en")]


    class Service(Thing):
        comment = [locstr(definitions["Service"], "en")]
        label = [locstr("Service", "en")]


    class CalendarService(Service):
        comment = [locstr(definitions["CalendarService"], "en")]
        label = [locstr("Calendar Service", "en")]


    class CalendarDateService(Service):
        comment = [locstr(definitions["CalendarDateService"], "en")]
        label = [locstr("Calendar Date Service", "en")]


    class Level(Thing):
        comment = [locstr(definitions["Level"], "en")]
        label = [locstr("Level", "en")]


    class Shape(Thing):
        comment = [locstr(definitions["Shape"], "en")]
        label = [locstr("Shape", "en")]


    class LocationGroup(Thing):
        comment = [locstr(definitions["LocationGroup"], "en")]
        label = [locstr("LocationGroup", "en")]


    class Location(Thing):
        comment = [locstr(definitions["Location"], "en")]
        label = [locstr("Location", "en")]


    class BookingRule(Thing):
        comment = [locstr(definitions["BookingRule"], "en")]
        label = [locstr("BookingRule", "en")]


    class RecordWithCEMVInformation(Thing):
        pass
        # comment = [locstr(definitions["RecordWithCEMVInformation"], "en")]
        # label = [locstr("RecordWithCEMVInformation", "en")]


    AllDisjoint(
        [Agency, StopLocation, Route, Trip, StopTime, Service, Level, Shape, LocationGroup,
         Location, BookingRule])

    AllDisjoint(
        [CalendarService, CalendarDateService])

# region Agency
with gtfs:
    class agency_id(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_id"], "en")]
        label = [locstr("agency ID", "en")]
        domain = [Agency]
        range = [id]


    # Add the agency_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(agency_id.iri)])
    g.add((URIRef(Agency.iri), OWL.hasKey, list_node))


    class agency_name(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_name"], "en")]
        label = [locstr("agency name", "en")]
        domain = [Agency]
        range = [text]


    class agency_url(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_url"], "en")]
        label = [locstr("agency URL", "en")]
        domain = [Agency]
        range = [url]


    class agency_timezone(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_timezone"], "en")]
        label = [locstr("agency timezone", "en")]
        domain = [Agency]
        range = [timezone]


    class agency_lang(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_lang"], "en")]
        label = [locstr("agency language", "en")]
        domain = [Agency]
        range = [language_code]


    class agency_phone(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_phone"], "en")]
        label = [locstr("agency phone number", "en")]
        domain = [Agency]
        range = [phone_number]


    class agency_fare_url(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_fare_url"], "en")]
        label = [locstr("agency fare URL", "en")]
        domain = [Agency]
        range = [url]


    class agency_email(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["agency_email"], "en")]
        label = [locstr("agency email address", "en")]
        domain = [Agency]
        range = [email]

    class cemv_support(DataProperty, FunctionalProperty):
        comment = [locstr(definitions["cemv_support"], "en")]
        label = [locstr("CEMV support", "en")]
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


    # class AgencyWithNoCEMVInformation(RecordWithCEMVInformation):
    #     label = [locstr("agency with no CEMV information", "en")]
    #     equivalent_to = [
    #         And([
    #             Agency,
    #             Or([
    #                 cemv_support.value(0),
    #                 cemv_support.exactly(0)
    #             ])
    #         ])
    #     ]


    class AgencyWithCEMVSupport(Agency):
        label = [locstr("agency with CEMV support", "en")]
        equivalent_to = [
            And([
                Agency,
                cemv_support.value(1)
            ])
        ]


    class AgencyWithoutCEMVSupport(Agency):
        label = [locstr("agency without CEMV support", "en")]
        equivalent_to = [
            And([
                Agency,
                cemv_support.value(2)
            ])
        ]

    AllDisjoint([AgencyWithCEMVSupport, AgencyWithoutCEMVSupport])

# region Stops

with gtfs:
    class stop_id(DataProperty, FunctionalProperty):
        # comment = [locstr(definitions["stop_id"], "en")]
        domain = [StopLocation]
        range = [id]


    # Add the stop_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(stop_id.iri)])
    g.add((URIRef(StopLocation.iri), OWL.hasKey, list_node))


    class stop_code(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    class stop_name(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    class tts_stop_name(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    class stop_desc(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


    class stop_lat(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [latitude]


    class stop_lon(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [longitude]


    class zone_id(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [id]


    class stop_url(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [url]


    class location_type(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [OneOf([0, 1, 2, 3, 4])]


    class hasParentStation(ObjectProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [StopLocation]


    class isParentStationOf(ObjectProperty):
        domain = [StopLocation]
        range = [StopLocation]
        inverse_property = hasParentStation


    class stop_timezone(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [timezone]


    class wheelchair_boarding(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [OneOf([0, 1, 2])]


    class hasLevel(ObjectProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [Level]


    class isLevelOf(ObjectProperty):
        inverse_property = hasLevel

    class platform_code(DataProperty, FunctionalProperty):
        domain = [StopLocation]
        range = [text]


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

    class ParentlessStopLocation(StopLocation):
        pass

    class ChildStopLocation(StopLocation):
        pass

    class ParentStopLocation(StopLocation):
        pass

    class StopOrPlatform(StopLocation):
        pass

    class Stop(StopOrPlatform):
        pass

    class Platform(StopOrPlatform):
        pass

    class Station(StopLocation):
        pass

    class EntranceOrExit(StopLocation):
        pass

    class GenericNode(StopLocation):
        pass

    class BoardingArea(StopLocation):
        pass

    # Define child and parentless stations.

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
    class RecordWithAccessibilityInformation(Thing):
        pass

    class WheelchairAccessibleStopLocation(StopLocation):
        pass

    class WheelchairInaccessibleStopLocation(StopLocation):
        pass

    # class StopWithNoAccessibilityInformation(RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             ParentlessStopLocation,
    #             Or([
    #                 wheelchair_boarding.value(0),
    #                 wheelchair_boarding.exactly(0)
    #             ])
    #         ])
    #     ]

    class WheelchairAccessibleParentlessStop(WheelchairAccessibleStopLocation):
        equivalent_to = [
            And([
                ParentlessStopLocation,
                wheelchair_boarding.value(1)
            ])
        ]

    class WheelchairInaccessibleParentlessStop(WheelchairInaccessibleStopLocation):
        equivalent_to = [
            And([
                ParentlessStopLocation,
                wheelchair_boarding.value(2),
            ])
        ]

    AllDisjoint([
        # StopWithNoAccessibilityInformation,
        WheelchairAccessibleParentlessStop,
        WheelchairInaccessibleParentlessStop,
    ])

    # class PlatformInheritsAccessibilityInformation(RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             Platform,
    #             Or([
    #                 wheelchair_boarding.value(0),
    #                 wheelchair_boarding.exactly(0)
    #             ])
    #         ])
    #     ]

    class WheelchairAccessiblePlatform(WheelchairAccessibleStopLocation):
        equivalent_to = [
            And([
                Platform,
                wheelchair_boarding.value(1)
            ])
        ]

    class WheelchairInaccessiblePlatform(WheelchairInaccessibleStopLocation):
        equivalent_to = [
            And([
                Platform,
                wheelchair_boarding.value(2)
            ])
        ]

    AllDisjoint([
        # PlatformInheritsAccessibilityInformation,
        WheelchairAccessiblePlatform,
        WheelchairInaccessiblePlatform,
    ])

    class WheelchairAccessibleEntranceOrExit(WheelchairAccessibleStopLocation):
        equivalent_to = [
            And([
                EntranceOrExit,
                wheelchair_boarding.value(1)
            ])
        ]

    class WheelchairInaccessibleEntranceOrExit(WheelchairAccessibleStopLocation):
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


    # class ParentlessStopWithPartialWheelchairAccessibility(
    #     RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             OrphanStop,
    #             wheelchair_boarding.value(1)
    #         ])
    #     ]
    #
    #
    # class ParentlessStopWithNoWheelchairAccessibility(
    #     RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             OrphanStop,
    #             wheelchair_boarding.value(2)
    #         ])
    #     ]
    #
    #
    # class ChildStopInheritingAccessibilityFromParent(
    #     RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             ChildStop,
    #             Or([
    #                 wheelchair_boarding.value(0),
    #                 wheelchair_boarding.exactly(0)
    #             ])
    #         ])
    #     ]
    #
    #
    # class ChildStopWithAccessiblePathFromOutsideStation(
    #     RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             ChildStop,
    #             wheelchair_boarding.value(1)
    #         ])
    #     ]
    #
    #
    # class ChildStopWithNoAccessiblePathFromOutsideStation(
    #     RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         And([
    #             ChildStop,
    #             wheelchair_boarding.value(2)
    #         ])
    #     ]
    #
    #
    # class EntranceInheritingAccessibilityFromStation(
    #     RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         EntranceOrExit &
    #         (
    #                 wheelchair_boarding.value(0) |
    #                 wheelchair_boarding.exactly(0)
    #         )
    #     ]
    #
    #
    # class EntranceWithWheelchairAccessibility(RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         EntranceOrExit &
    #         wheelchair_boarding.value(1)
    #     ]
    #
    #
    # class EntranceWithNoAccessiblePathToPlatforms(RecordWithAccessibilityInformation):
    #     equivalent_to = [
    #         EntranceOrExit &
    #         wheelchair_boarding.value(2)
    #     ]

    # AllDisjoint([
    #     ChildStopInheritingAccessibilityFromParent,
    #     ChildStopWithNoAccessiblePathFromOutsideStation,
    #     ChildStopWithAccessiblePathFromOutsideStation,
    # ])
    #
    # AllDisjoint([
    #     EntranceInheritingAccessibilityFromStation,
    #     EntranceWithWheelchairAccessibility,
    #     EntranceWithNoAccessiblePathToPlatforms,
    # ])


    # # stop_access
    # class StopWithStopAccessInformation(StopLocation):
    #     pass
    #
    # class accessibleVia(ObjectProperty):
    #     domain = [Platform]
    #     range = [
    #         Or([
    #             Station,
    #             EntranceOrExit,
    #         ])
    #     ]

    class StopAccessibleViaStationOnly(StopLocation):
        equivalent_to = [
            And([
                Platform,
                stop_access.value(0)
            ])
        ]


    class StopDirectlyAccessibleFromStreet(StopLocation):
        equivalent_to = [
            And([
                Platform,
                stop_access.value(1)
            ])
        ]

# region Routes

with gtfs:
    class route_id(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [id]


    # Add the route_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(route_id.iri)])
    g.add((URIRef(Route.iri), OWL.hasKey, list_node))


    class operatedBy(ObjectProperty, FunctionalProperty):
        domain = [Route]
        range = [Agency]


    class operatesRoute(ObjectProperty):
        inverse_property = operatedBy


    class route_short_name(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [text]


    class route_long_name(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [text]


    class route_desc(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [text]


    class route_type(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [OneOf([0, 1, 2, 3, 4, 5, 6, 7, 11, 12])]


    class route_url(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [url]


    class route_color(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [color]


    class route_text_color(DataProperty, FunctionalProperty):
        domain = [Route]
        range = [color]


    class route_sort_order(DataProperty, FunctionalProperty):
        domain = [Route]


    g.add((URIRef(route_sort_order.iri), RDFS.range, XSD.nonNegativeInteger))


    class continuous_pickup(DataProperty, FunctionalProperty):
        domain = [Or([Route, StopTime])]
        range = [OneOf([0, 1, 2, 3])]


    class continuous_drop_off(DataProperty, FunctionalProperty):
        domain = [Or([Route, StopTime])]
        range = [OneOf([0, 1, 2, 3])]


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


    class TramRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(0),
            ])
        ]


    class SubwayRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(1),
            ])
        ]


    class RailRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(2),
            ])
        ]


    class BusRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(3),
            ])
        ]


    class FerryRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(4),
            ])
        ]


    class CableTramRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(5),
            ])
        ]


    class AerialLiftRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(6),
            ])
        ]


    class FunicularRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(7),
            ])
        ]


    class TrolleybusRoute(Route):
        equivalent_to = [
            And([
                Route,
                route_type.value(11),
            ])
        ]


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

    class RecordWithPickupInformation(Thing):
        pass


    class ContinuousStoppingPickup(RecordWithPickupInformation):
        equivalent_to = [
            And([
                Or([
                    Route,
                    StopTime
                ]),
                continuous_pickup.value(0)
            ])
        ]


    class NoContinuousStoppingPickup(RecordWithPickupInformation):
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


    class AgencyCoordinationRequiredForContinuousStoppingPickup(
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


    class DriverCoordinationRequiredForContinuousStoppingPickup(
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
        ContinuousStoppingPickup,
        NoContinuousStoppingPickup,
        AgencyCoordinationRequiredForContinuousStoppingPickup,
        DriverCoordinationRequiredForContinuousStoppingPickup,
    ])


    # CEMV informations
    # class RouteWithNoCEMVInformation(RecordWithCEMVInformation):
    #     equivalent_to = [
    #         Route &
    #         cemv_support.value(0)
    #     ]


    class RouteWithCEMVSupport(RecordWithCEMVInformation):
        equivalent_to = [
            Route &
            cemv_support.value(1)
        ]


    class RouteWithNoCEMVSupport(RecordWithCEMVInformation):
        equivalent_to = [
            Route &
            cemv_support.value(2)
        ]


    AllDisjoint([
        # RouteWithNoCEMVInformation,
        RouteWithCEMVSupport,
        RouteWithNoCEMVSupport,
    ])

# region Trips

with gtfs:

    class hasRoute(ObjectProperty, FunctionalProperty):
        domain = [Trip]
        range = [Route]

    class isRouteOf(ObjectProperty):
        inverse_property = hasRoute

    class hasService(ObjectProperty, FunctionalProperty):
        domain = [Trip]
        range = [Service]

    class isServiceOf(ObjectProperty):
        inverse_property = hasService

    class trip_id(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [id]


    # Add the trip_id as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(trip_id.iri)])
    g.add((URIRef(Trip.iri), OWL.hasKey, list_node))


    class trip_headsign(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [text]


    class trip_short_name(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [text]


    class direction_id(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1])]


    class block_id(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [id]


    class hasShape(ObjectProperty, FunctionalProperty):
        domain = [Trip]
        range = [Shape]

    class isShapeOf(ObjectProperty):
        inverse_property = hasShape


    class wheelchair_accessible(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1, 2])]


    class bikes_allowed(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1, 2])]


    class cars_allowed(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [OneOf([0, 1, 2])]


    class safe_duration_factor(DataProperty, FunctionalProperty):
        domain = [Trip]
        range = [float]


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


    class TripInDirectionA(Trip):
        equivalent_to = [
            Trip &
            direction_id.value(0)
        ]


    class TripInDirectionB(Trip):
        equivalent_to = [
            Trip &
            direction_id.value(1)
        ]


    AllDisjoint([
        TripInDirectionA,
        TripInDirectionB,
    ])


    class TripWithNoWheelchairAccessibilityInformation(
        RecordWithAccessibilityInformation):
        equivalent_to = [
            Trip &
            (
                    wheelchair_accessible.value(0) |
                    wheelchair_accessible.exactly(0)
            )
        ]


    class TripWithAtLeastOneWheelchairSpace(RecordWithAccessibilityInformation):
        equivalent_to = [
            Trip &
            wheelchair_accessible.value(1)
        ]


    class TripWithNoWheelchairAccessibility(RecordWithAccessibilityInformation):
        equivalent_to = [
            Trip &
            wheelchair_accessible.value(2)
        ]


    AllDisjoint([
        TripWithNoWheelchairAccessibilityInformation,
        TripWithAtLeastOneWheelchairSpace,
        TripWithNoWheelchairAccessibility
    ])


    # bikes_allowed

    class TripWithNoBikesAllowedInformation(Trip):
        equivalent_to = [
            Trip &
            (
                    bikes_allowed.value(0) |
                    bikes_allowed.exactly(0)
            )
        ]


    class TripWithAtLeastOneBicycleSpace(Trip):
        equivalent_to = [
            Trip &
            bikes_allowed.value(1)
        ]


    class TripWithNoBicycleSpaces(Trip):
        equivalent_to = [
            Trip &
            bikes_allowed.value(2)
        ]


    AllDisjoint([
        TripWithNoBikesAllowedInformation,
        TripWithAtLeastOneBicycleSpace,
        TripWithNoBicycleSpaces
    ])


    # cars_allowed

    class TripWithNoCarsAllowedInformation(Trip):
        equivalent_to = [
            Trip &
            (
                    cars_allowed.value(0) |
                    cars_allowed.exactly(0)
            )
        ]


    class TripWithAtLeastOneCarSpace(Trip):
        equivalent_to = [
            Trip &
            cars_allowed.value(1)
        ]


    class TripWithNoCarSpaces(Trip):
        equivalent_to = [
            Trip &
            cars_allowed.value(2)
        ]


    AllDisjoint([
        TripWithNoCarsAllowedInformation,
        TripWithAtLeastOneCarSpace,
        TripWithNoCarSpaces
    ])

# region Stop Times

with gtfs:

    class belongsToTrip(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [Trip]

    class hasStopTime(ObjectProperty, FunctionalProperty):
        inverse_property = belongsToTrip

    class arrival_time(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]


    class departure_time(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]


    class hasStopLocation(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [StopLocation]

    class isStopLocationOf(ObjectProperty):
        inverse_property = hasStopLocation


    class hasLocationGroup(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [LocationGroup]

    class isLocationGroupOf(ObjectProperty):
        inverse_property = hasLocationGroup


    class hasLocation(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [Location]

    class isLocationOf(ObjectProperty):
        inverse_property = hasLocation

    class stop_sequence(DataProperty, FunctionalProperty):
        domain = [StopTime]


    g.add((URIRef(stop_sequence.iri), RDFS.range, XSD.nonNegativeInteger))

    # Add the trip_id and stop_sequence as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(stop_sequence.iri), URIRef(belongsToTrip.iri)])
    g.add((URIRef(StopTime.iri), OWL.hasKey, list_node))


    class stop_headsign(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [text]


    class start_pickup_drop_off_window(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]


    class end_pickup_drop_off_window(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [time]


    class pickup_type(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [OneOf([0, 1, 2, 3])]


    class drop_off_type(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [OneOf([0, 1, 2, 3])]


    class shape_dist_traveled(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [nonNegativeFloat]


    class timepoint(DataProperty, FunctionalProperty):
        domain = [StopTime]
        range = [OneOf([0, 1])]


    class pickup_booking_rule_id(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [BookingRule]


    class drop_off_booking_rule_id(ObjectProperty, FunctionalProperty):
        domain = [StopTime]
        range = [BookingRule]

# region Stop Times DL

    StopTime.is_a.extend([
        trip_id.exactly(1),
        arrival_time.max(1),
        departure_time.max(1),
        stop_id.max(1),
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

    class StopTimeAtStop(StopTime):
        equivalent_to = [
            And([
                StopTime,
                hasStopLocation.exactly(1)
            ])
        ]


    class StopTimeAtLocationGroup(StopTime):
        equivalent_to = [
            And([
                StopTime,
                hasLocationGroup.exactly(1)
            ])
        ]


    class StopTimeAtLocation(StopTime):
        equivalent_to = [
            And([
                StopTime,
                hasLocation.exactly(1)
            ])
        ]


    AllDisjoint([
        StopTimeAtStop,
        StopTimeAtLocationGroup,
        StopTimeAtLocation,
    ])

    class ScheduledStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                arrival_time.exactly(1),
                departure_time.exactly(1),
            ])
        ]


    class OnDemandStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                start_pickup_drop_off_window.exactly(1),
                end_pickup_drop_off_window.exactly(1),
            ])
        ]


    class ExactStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                timepoint.value(1)
            ])
        ]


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


    class RegularPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(0)
            ])
        ]


    class NoPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(1)
            ])
        ]


    class AgencyCoordinationPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(2)
            ])
        ]


    class DriverCoordinationPickupStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                pickup_type.value(3)
            ])
        ]

    AllDisjoint([
        RegularPickupStopTime,
        NoPickupStopTime,
        AgencyCoordinationPickupStopTime,
        DriverCoordinationPickupStopTime,
    ])


    class RegularDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(0)
            ])
        ]


    class NoDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(1)
            ])
        ]


    class AgencyCoordinationDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(2)
            ])
        ]


    class DriverCoordinationDropOffStopTime(StopTime):
        equivalent_to = [
            And([
                StopTime,
                drop_off_type.value(3)
            ])
        ]


    AllDisjoint([
        RegularDropOffStopTime,
        NoDropOffStopTime,
        AgencyCoordinationDropOffStopTime,
        DriverCoordinationDropOffStopTime,
    ])


# region Services

with gtfs:
    class service_id(DataProperty, FunctionalProperty):
        domain = [Service]
        range = [id]


    # Add the trip_id and stop_sequence as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(service_id.iri)])
    g.add((URIRef(CalendarService.iri), OWL.hasKey, list_node))


    class monday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class tuesday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class wednesday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class thursday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class friday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class saturday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class sunday(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [OneOf([0, 1])]


    class start_date(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [dateType]


    class end_date(DataProperty, FunctionalProperty):
        domain = [CalendarService]
        range = [dateType]


    class date(DataProperty, FunctionalProperty):
        domain = [CalendarDateService]
        range = [dateType]


    # Add the trip_id and stop_sequence as the primary key
    list_node = BNode()
    Collection(g, list_node, [URIRef(service_id.iri), URIRef(date.iri)])
    g.add((URIRef(CalendarDateService.iri), OWL.hasKey, list_node))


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


    class ServiceAvailableMonday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                monday.value(1)
            ])
        ]


    class ServiceNotAvailableMonday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                monday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableMonday,
        ServiceNotAvailableMonday,
    ])


    class ServiceAvailableTuesday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                tuesday.value(1)
            ])
        ]


    class ServiceNotAvailableTuesday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                tuesday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableTuesday,
        ServiceNotAvailableTuesday,
    ])


    class ServiceAvailableWednesday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                wednesday.value(1)
            ])
        ]


    class ServiceNotAvailableWednesday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                wednesday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableWednesday,
        ServiceNotAvailableWednesday,
    ])


    class ServiceAvailableThursday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                thursday.value(1)
            ])
        ]


    class ServiceNotAvailableThursday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                thursday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableThursday,
        ServiceNotAvailableThursday,
    ])


    class ServiceAvailableFriday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                friday.value(1)
            ])
        ]


    class ServiceNotAvailableFriday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                friday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableFriday,
        ServiceNotAvailableFriday,
    ])


    class ServiceAvailableSaturday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                saturday.value(1)
            ])
        ]


    class ServiceNotAvailableSaturday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                saturday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableSaturday,
        ServiceNotAvailableSaturday,
    ])


    class ServiceAvailableSunday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                sunday.value(1)
            ])
        ]


    class ServiceNotAvailableSunday(CalendarService):
        equivalent_to = [
            And([
                CalendarService,
                sunday.value(0)
            ])
        ]


    AllDisjoint([
        ServiceAvailableSunday,
        ServiceNotAvailableSunday,
    ])

    CalendarDateService.is_a.extend([
        date.exactly(1),
        exception_type.exactly(1),
    ])


    class ServicedAdded(CalendarDateService):
        equivalent_to = [
            And([
                CalendarDateService,
                exception_type.value(1)
            ])
        ]


    class ServicedRemoved(CalendarDateService):
        equivalent_to = [
            And([
                CalendarDateService,
                exception_type.value(2)
            ])
        ]


    AllDisjoint([
        ServicedAdded,
        ServicedRemoved,
    ])

    class DailyService(CalendarService):
        equivalent_to = [
            And([
                ServiceAvailableMonday,
                ServiceAvailableTuesday,
                ServiceAvailableWednesday,
                ServiceAvailableThursday,
                ServiceAvailableFriday,
                ServiceAvailableSaturday,
                ServiceAvailableSunday,
            ])
        ]

    class WeekdayService(CalendarService):
        equivalent_to = [
            And([
                ServiceAvailableMonday,
                ServiceAvailableTuesday,
                ServiceAvailableWednesday,
                ServiceAvailableThursday,
                ServiceAvailableFriday,
            ])
        ]

    class WeekendService(CalendarService):
        equivalent_to = [
            And([
                ServiceAvailableSaturday,
                ServiceAvailableSunday,
            ])
        ]


def build_dl_ontology():
    with tempfile.NamedTemporaryFile(suffix=".rdf", delete=True) as tmp:
        gtfs.save(file=tmp.name)

        g = Graph()
        g.parse(tmp.name, format="xml")

        g.bind("", GTFS)
        g.bind("widoco", WIDOCO)

        g.serialize(ONTOLOGY_FILE.resolve(), format="ttl")

    return gtfs