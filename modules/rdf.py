from rdflib import Graph, Literal, RDF, URIRef, Namespace
import os

EX = Namespace("http://example.org/")

def convert_to_rdf(exp_id, prompt, output, model, file_name):
    g = Graph()
    g.bind("ex", EX)

    exp_uri = URIRef(f"{EX}experiment/{exp_id}")

    g.add((exp_uri, RDF.type, EX.Experiment))
    g.add((exp_uri, EX.prompt, Literal(prompt)))
    g.add((exp_uri, EX.output, Literal(output)))
    g.add((exp_uri, EX.model, Literal(model)))

    os.makedirs("rdf_logs", exist_ok=True)
    path = f"rdf_logs/{file_name}.ttl"

    g.serialize(destination=path, format="turtle")

    return path