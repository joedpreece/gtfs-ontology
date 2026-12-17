from owlready2 import *
from rdflib import Namespace, Graph, XSD, URIRef, OWL, RDFS

from gtfs_ontology.ontologies.dl import gtfs, agency_id, shape_dist_traveled

from gtfs_ontology import gtfs_owl_iri, ONTOLOGY_PREFIX, ONTOLOGY_RL_FILE

# # Set the ontology version
# ONTOLOGY_VERSION = "0.1.0"
#
# # Set the creation date
# creation_date = datetime.date(2026, 6, 19)
#
# # Import the definitions and WIDOCO documentation
# FILE_DIR = Path(__file__).resolve()
# DEFINITIONS = FILE_DIR / ".." / ".." / "definitions.yaml"
# ABSTRACT = FILE_DIR / ".." / "abstract.md"
# INTRODUCTION = FILE_DIR / ".." / "intro.md"
# DESCRIPTION = FILE_DIR / ".." / "description.md"
#
# with open(DEFINITIONS.resolve(), "r") as f:
#     definitions = yaml.safe_load(f)
#
# # with open(INTRODUCTION.resolve(), "r", encoding="utf-8") as f:
# #     intro_text = f.read()
# #
# # with open(ABSTRACT.resolve(), "r", encoding="utf-8") as f:
# #     abstract_text = f.read()
# #
# # with open(DESCRIPTION.resolve(), "r", encoding="utf-8") as f:
# #     description_text = f.read()
#
# Create additional namespaces required for the ontology
GTFS = Namespace(f"{gtfs_owl_iri}#")
SCHEMA = Namespace("https://schema.org/")
BIBO = Namespace("http://purl.org/ontology/bibo/")
WIDOCO = Namespace("https://w3id.org/widoco/vocab#")

with gtfs:

    # Create a mapping of the custom datatypes.
    custom_datatypes = {
        gtfs["color"]: str,
        gtfs["currency_code"]: str,
        gtfs["currency_amount"]: str,
        gtfs["dateType"]: str,
        gtfs["email"]: str,
        gtfs["id"]: str,
        gtfs["language_code"]: str,
        gtfs["latitude"]: float,
        gtfs["longitude"]: float,
        gtfs["non_negative_float"]: float,
        gtfs["phone_number"]: str,
        gtfs["time"]: str,
        gtfs["local_time"]: str,
        gtfs["text"]: str,
        gtfs["timezone"]: str,
        gtfs["url"]: str,
    }

    # Iterate through each property in the ontology
    for prop in gtfs.properties():

        # Create an empty list for the new data ranges
        new_range = []

        # For each range in the property ranges
        for r in prop.range:

            if isinstance(r, OneOf):

                # Check whether all enumeration values are integers
                if all(isinstance(v, int) for v in r.instances):
                    new_range.append(int)
                else:
                    new_range.append(r)

            else:
                new_range.append(custom_datatypes.get(r, r))

            prop.range = new_range

    for prop in gtfs.properties():
        new_domain = []

        for d in prop.domain:
            if isinstance(d, Or):
                # new_domain.extend(d.Classes)
                pass
            else:
                new_domain.append(d)

        prop.domain = new_domain

    # Remove Thing when it's a superclass
    for cls in gtfs.classes():
        # Only remove Thing if there's either another parent class,
        # or leave it as an implicit owl:Class without an explicit SubClassOf owl:Thing axiom
        if Thing in cls.is_a:
            cls.is_a.remove(Thing)

        # cls.is_a = []
        cls.equivalent_to = []

    # Strip all cardinality restrictions
    for cls in gtfs.classes():
        cls.is_a = [
            x for x in cls.is_a
            if not (
                    isinstance(x, Restriction)
                    and x.type in {
                        EXACTLY,
                        MIN,
                        MAX
                    }
            )
        ]

    for key, _ in custom_datatypes.items():
        destroy_entity(key)


# region Ontology metadata
with gtfs:
    g = default_world.as_rdflib_graph()

    gtfs.metadata.label = [locstr(ONTOLOGY_PREFIX, "en")]

    shape_dist_traveled.range = None
    g.add((URIRef(shape_dist_traveled.iri), RDFS.range, XSD.double))

    # g.add((XSD.date, RDF.type, RDFS.Datatype))
    # g.add((XSD.time, RDF.type, RDFS.Datatype))

    # g.add((gtfs_uri_ref.date, RDF.type, RDFS.Datatype))

    # g.add((gtfs_uri_ref, OWL.versionIRI, URIRef(f"{gtfs_owl_iri}/{ONTOLOGY_VERSION}")))
    # g.add((gtfs_uri_ref, OWL.versionInfo, Literal(ONTOLOGY_VERSION)))
    # g.add((gtfs_uri_ref, DCTERMS.title, Literal("A GTFS Application Ontology")))
    # g.add((gtfs_uri_ref, DCTERMS.source,
    #        URIRef("https://gtfs.org/documentation/overview/")))
    # g.add((gtfs_uri_ref, DCTERMS.license,
    #        URIRef("https://creativecommons.org/licenses/by/4.0")))
    # g.add((gtfs_uri_ref, DCTERMS.created, Literal(creation_date, datatype=XSD.date)))
    # g.add((gtfs_uri_ref, VANN.preferredNamespaceUri, gtfs_uri_ref))
    # g.add((gtfs_uri_ref, VANN.preferredNamespacePrefix, Literal("gtfs")))
    # # g.add((bustimes_uri_ref, BIBO.doi, Literal("10.5281/zenodo.6940891"))) # TODO Change before release
    # # g.add((gtfs_uri_ref, WIDOCO.introduction, Literal(intro_text)))
    # # g.add((gtfs_uri_ref, DCTERMS.abstract, Literal(abstract_text)))
    # # g.add((gtfs_uri_ref, DCTERMS.description, Literal(description_text)))
    #
    # # Add the annotation properties to comply with DL profile.
    # g.add((DCTERMS.title, RDF.type, OWL.AnnotationProperty))
    # g.add((DCTERMS.source, RDF.type, OWL.AnnotationProperty))
    # g.add((DCTERMS.license, RDF.type, OWL.AnnotationProperty))
    # g.add((DCTERMS.created, RDF.type, OWL.AnnotationProperty))
    # g.add((VANN.preferredNamespaceUri, RDF.type, OWL.AnnotationProperty))
    # g.add((VANN.preferredNamespacePrefix, RDF.type, OWL.AnnotationProperty))

def build_rl_ontology():
    with tempfile.NamedTemporaryFile(suffix=".rdf", delete=True) as tmp:
        gtfs.save(file=tmp.name)

        g = Graph()
        g.parse(tmp.name, format="xml")

        g.bind("", GTFS)
        g.bind("widoco", WIDOCO)

        g.serialize(ONTOLOGY_RL_FILE.resolve(), format="ttl")

    return gtfs