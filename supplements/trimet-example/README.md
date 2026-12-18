# TriMET Example

1. Download the trimet GTFS data using [download_trimet_gtfs.py](dataset/download_trimet_gtfs.py)
2. Process the file by running [process_gtfs_zip_file.py](dataset/process_gtfs_zip_file.py)
3. Build the .nt graph by running [build-graph.sh](dataset/build-graph.sh) (note we exclude stop times in [config.ini](dataset/config.ini) for quicker processing)
4. Run the GTFS data in RDFox by running [run_trimet_example.py](run_trimet_example.py)

# TriMET Example

This example demonstrates how to transform real-world TriMET GTFS Schedule data into RDF using the developed RML mappings, before loading the resulting graph into RDFox for querying and reasoning.

## Workflow

1. **Download the GTFS dataset:** Run [download_trimet_gtfs.py](dataset/download_trimet_gtfs.py) to download the TriMET GTFS Schedule dataset.
2. **Preprocess the dataset:** Run [process_gtfs_zip_file.py](dataset/process_gtfs_zip_file.py) to extract and prepare the downloaded GTFS files for conversion.
3. **Generate the RDF graph:** Run [build-graph.sh](dataset/build-graph.sh) to execute the RML mappings and generate an N-Triples (`.nt`) graph. Note that stop times are excluded through config.ini to reduce processing time.
4. **Run the RDFox example:** Run [run_trimet_example.py](run_trimet_example.py) to load and process the generated RDF graph using RDFox.