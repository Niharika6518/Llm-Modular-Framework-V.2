from rdflib import Graph, Literal, RDF, URIRef, Namespace
from datetime import datetime
import os

PROV = Namespace("http://www.w3.org/ns/prov#")
EX = Namespace("http://example.org/")

def create_provenance(exp_id, prompt, output, model):
    """
    Create provenance graph showing relationships
    """

    g = Graph()
    g.bind("prov", PROV)
    g.bind("ex", EX)

    experiment = URIRef(f"{EX}experiment/{exp_id}")
    model_uri = URIRef(f"{EX}model/{model}")
    prompt_uri = URIRef(f"{EX}prompt/{exp_id}")
    output_uri = URIRef(f"{EX}output/{exp_id}")

    g.add((model_uri, RDF.type, PROV.Agent))

    g.add((experiment, RDF.type, PROV.Activity))
    g.add((experiment, PROV.used, prompt_uri))
    g.add((experiment, PROV.wasAssociatedWith, model_uri))

    g.add((prompt_uri, RDF.type, PROV.Entity))
    g.add((prompt_uri, EX.text, Literal(prompt)))

    g.add((output_uri, RDF.type, PROV.Entity))
    g.add((output_uri, EX.text, Literal(output)))
    g.add((output_uri, PROV.wasGeneratedBy, experiment))

  
    g.add((experiment, PROV.startedAtTime, Literal(datetime.now().isoformat())))

    os.makedirs("prov_logs", exist_ok=True)
    file_path = f"prov_logs/prov_{exp_id}.ttl"

    g.serialize(destination=file_path, format="turtle")

    return file_path