
package transit.ac.uk.ESWC2027;

import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import java.util.stream.Collectors;

import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.model.*;
import org.semanticweb.owlapi.model.parameters.Imports;

import uk.ac.manchester.cs.atomicdecomposition.Atom;
import uk.ac.manchester.cs.atomicdecomposition.AtomicDecomposition;
import uk.ac.manchester.cs.atomicdecomposition.AtomicDecompositionImpl;
import uk.ac.manchester.cs.owlapi.modularity.ModuleType;

/**
 * Haoruo Zhao
 * Visualise bottom atomic decompositions of GTFS ontologies.
 *
 * Terminology matching:
 *   Local name + OWL entity type
 *
 * Compared entity types:
 *   OWL Class
 *   Object Property
 *   Data Property
 *
 * Full ontology IRIs are ignored during matching.
 *
 * Comparison colours:
 *   BLUE   = NONE
 *   ORANGE = COMPLETE
 *   RED    = PARTIAL
 *   GREY   = NO_TERMS
 *
 * Standalone AD:
 *   GREY = NOT_APPLICABLE
 *
 * Outputs:
 *   GML
 *   GraphML (yEd)
 *   CSV
 *
 * OWL API: 5.1.10
 */
public class GTFSAtomicDecompositionVisualizer {

    /*
     * =====================================================
     * Configuration
     * =====================================================
     */

    private static final Path INPUT_DIR =
        Paths.get("gtfs");

    private static final Path OUTPUT_DIR =
        Paths.get("graphs");

    private static final Imports IMPORTS =
        Imports.EXCLUDED;

    private static final boolean EXCLUDE_BUILT_INS = true;

    private static final boolean DIRECT_DEPENDENCIES_ONLY = true;

    private static final boolean SHOW_LABELS = false;

    /*
     * Colours
     */
    private static final String BLUE = "#2878D0";
    private static final String ORANGE = "#FFA500";
    private static final String RED = "#E53935";
    private static final String GREY = "#26A69A"; //we change it to TEAL

    private enum Overlap {
        NONE,
        PARTIAL,
        COMPLETE,
        NO_TERMS,
        NOT_APPLICABLE
    }

    /*
     * =====================================================
     * Ontology representation
     * =====================================================
     */

    private static class OntologyData {

        final String name;
        final Set<OWLAxiom> axioms;
        final Set<String> terms;
        final AtomicDecomposition ad;
        final List<Atom> atoms;

        OntologyData(
                String name,
                Set<OWLAxiom> axioms) {

            this.name = name;
            this.axioms = axioms;

            /*
             * Extract local names of classes
             * and properties.
             */
            this.terms = getTerms(axioms);

            /*
             * Bottom atomic decomposition.
             */
            this.ad = new AtomicDecompositionImpl(
                new ArrayList<>(axioms),
                ModuleType.BOT
            );

            this.atoms = new ArrayList<>(ad.getAtoms());

            /*
             * Stable ordering of atoms.
             */
            this.atoms.sort(
                Comparator.comparing(
                    atom -> atom.getAxioms()
                        .stream()
                        .map(Object::toString)
                        .sorted()
                        .collect(Collectors.joining("\n"))
                )
            );
        }
    }

    /*
     * =====================================================
     * Node representation
     * =====================================================
     */

    private static class Node {

        final int id;
        final Atom atom;
        final String color;
        final Overlap overlap;
        final Set<String> atomTerms;
        final Set<String> sharedTerms;

        Node(
                int id,
                Atom atom,
                String color,
                Overlap overlap,
                Set<String> atomTerms,
                Set<String> sharedTerms) {

            this.id = id;
            this.atom = atom;
            this.color = color;
            this.overlap = overlap;
            this.atomTerms = atomTerms;
            this.sharedTerms = sharedTerms;
        }

        /*
         * Percentage of terms shared with
         * the reference ontology.
         */
        double getTermOverlapPercentage() {

            if (overlap == Overlap.NOT_APPLICABLE
                    || atomTerms.isEmpty()) {
                return Double.NaN;
            }

            return 100.0 * sharedTerms.size()
                / atomTerms.size();
        }
    }

    /*
     * =====================================================
     * Edge representation
     * =====================================================
     */

    private static class Edge {

        final int source;
        final int target;

        Edge(int source, int target) {
            this.source = source;
            this.target = target;
        }
    }

    /*
     * =====================================================
     * Main
     * =====================================================
     */

    public static void main(String[] args) throws Exception {

        Files.createDirectories(OUTPUT_DIR);

        /*
         * Load four GTFS ontologies.
         */
        OntologyData rl = load(
            "gtfs-rl",
            "gtfs-rl.owl.ttl"
        );

        OntologyData dl = load(
            "gtfs-dl",
            "gtfs.owl.ttl"
        );

        OntologyData linked = load(
            "linked_gtfs",
            "linked_gtfs.ttl"
        );

        OntologyData bench = load(
            "gtfs_bench",
            "gtfs_bench.ttl"
        );

        System.out.println();
        System.out.println(
            "Matching: local name + OWL entity type"
        );
        System.out.println(
            "Entities: Classes, Object Properties, Data Properties"
        );

        System.out.println("\nColour legend:");
        System.out.println("  BLUE   = NONE");
        System.out.println("  ORANGE = COMPLETE");
        System.out.println("  RED    = PARTIAL");
        System.out.println("  GREY   = NO_TERMS");
        System.out.println(
            "  Standalone ADs = GREY"
        );

        /*
         * =================================================
         * Standalone ADs
         * =================================================
         */

        exportSingle(
            "00_gtfs-dl_all_grey",
            dl
        );

        exportSingle(
            "01_gtfs-rl_all_grey",
            rl
        );

        exportSingle(
            "02_linked_gtfs_all_grey",
            linked
        );

        exportSingle(
            "03_gtfs_bench_all_grey",
            bench
        );

        /*
         * =================================================
         * Pairwise comparisons
         * =================================================
         */

        exportComparison(
            "01_gtfs-dl_vs_gtfs-rl",
            dl,
            rl
        );

        exportComparison(
            "02_gtfs-rl_vs_linked_gtfs",
            rl,
            linked
        );

        exportComparison(
            "03_gtfs-rl_vs_gtfs_bench",
            rl,
            bench
        );

        exportComparison(
            "04_gtfs-dl_vs_linked_gtfs",
            dl,
            linked
        );

        exportComparison(
            "05_gtfs-dl_vs_gtfs_bench",
            dl,
            bench
        );

        /*
         * 6. GTFS-Bench versus Linked GTFS
         */
        exportComparison(
            "06_gtfs_bench_vs_linked_gtfs",
            bench,
            linked
        );
        
        System.out.println(
            "\nAll graphs generated in: "
            + OUTPUT_DIR.toAbsolutePath()
        );
    }

    /*
     * =====================================================
     * Load ontology
     * =====================================================
     */

    private static OntologyData load(
            String name,
            String filename) throws Exception {

        File file = INPUT_DIR.resolve(filename).toFile();

        if (!file.isFile()) {
            throw new FileNotFoundException(
                "Cannot find ontology: "
                + file.getAbsolutePath()
            );
        }

        OWLOntologyManager manager =
            OWLManager.createOWLOntologyManager();

        OWLOntology ontology =
            manager.loadOntologyFromOntologyDocument(file);

        /*
         * Collect TRBox axioms.
         */
        Set<OWLAxiom> axioms = new HashSet<>();

        axioms.addAll(
            ontology.getTBoxAxioms(IMPORTS)
        );

        axioms.addAll(
            ontology.getRBoxAxioms(IMPORTS)
        );

        /*
         * Remove axiom annotations.
         */
        Set<OWLAxiom> cleanAxioms = axioms.stream()
            .map(ax -> (OWLAxiom)
                ax.getAxiomWithoutAnnotations())
            .collect(Collectors.toSet());

        OntologyData data =
            new OntologyData(name, cleanAxioms);

        int axiomsInAD = data.atoms.stream()
            .mapToInt(atom -> atom.getAxioms().size())
            .sum();

        System.out.printf(
            Locale.ROOT,
            "%s: axioms=%d, atoms=%d, "
            + "axioms in AD=%d, terms=%d%n",
            name,
            cleanAxioms.size(),
            data.atoms.size(),
            axiomsInAD,
            data.terms.size()
        );

        manager.removeOntology(ontology);

        return data;
    }

    /*
     * =====================================================
     * Extract local names of classes and properties
     *
     * IMPORTANT:
     *
     * We no longer compare complete IRIs.
     *
     * Instead, terms are represented as:
     *
     *   Class|Stop
     *   ObjectProperty|hasStop
     *   DataProperty|arrival_time
     *
     * Different namespaces are ignored.
     * Different entity types remain distinct.
     * =====================================================
     */

    private static Set<String> getTerms(
            Collection<? extends OWLAxiom> axioms) {

        Set<String> result = new HashSet<>();

        for (OWLAxiom axiom : axioms) {

            for (OWLEntity entity : axiom.getSignature()) {

                /*
                 * Only compare:
                 *   Classes
                 *   Object properties
                 *   Data properties
                 */
                if (!isRelevantEntity(entity)) {
                    continue;
                }

                /*
                 * Exclude built-in entities.
                 */
                if (EXCLUDE_BUILT_INS && entity.isBuiltIn()) {
                    continue;
                }

                /*
                 * Extract local name instead of full IRI.
                 *
                 * Example:
                 *
                 * http://example.org/gtfs#Stop
                 * http://example.org/linked/Stop
                 *
                 * Both become "Stop".
                 */
                String localName =
                    entity.getIRI().getShortForm();

                /*
                 * Keep entity type in comparison key.
                 *
                 * Class|Stop
                 * ObjectProperty|Stop
                 *
                 * These are not considered equal.
                 */
                String key =
                    entity.getEntityType().toString()
                    + "|"
                    + localName;

                result.add(key);
            }
        }

        return result;
    }

    /*
     * =====================================================
     * Relevant OWL entity types
     * =====================================================
     */

    private static boolean isRelevantEntity(
            OWLEntity entity) {

        return entity.isOWLClass()
            || entity.isOWLObjectProperty()
            || entity.isOWLDataProperty();
    }

    /*
     * =====================================================
     * Classify term overlap
     * =====================================================
     */

    private static Overlap classify(
            Set<String> atomTerms,
            Set<String> sharedTerms) {

        /*
         * No terms to compare.
         */
        if (atomTerms.isEmpty()) {
            return Overlap.NO_TERMS;
        }

        /*
         * No shared terms.
         */
        if (sharedTerms.isEmpty()) {
            return Overlap.NONE;
        }

        /*
         * All atom terms are shared.
         */
        if (sharedTerms.size() == atomTerms.size()) {
            return Overlap.COMPLETE;
        }

        /*
         * Some atom terms are shared.
         */
        return Overlap.PARTIAL;
    }

    /*
     * =====================================================
     * Consistent colour assignment
     * =====================================================
     */

    private static String colorFor(Overlap overlap) {

        switch (overlap) {

            case NONE:
                return BLUE;

            case COMPLETE:
                return ORANGE;

            case PARTIAL:
                return RED;

            case NO_TERMS:
            case NOT_APPLICABLE:
                return GREY;

            default:
                throw new IllegalArgumentException(
                    "Unexpected overlap: " + overlap
                );
        }
    }

    /*
     * =====================================================
     * Export pairwise comparison
     * =====================================================
     */

    private static void exportComparison(
            String basename,
            OntologyData base,
            OntologyData reference) throws IOException {

        List<Node> nodes = new ArrayList<>();

        EnumMap<Overlap, Integer> counts =
            new EnumMap<>(Overlap.class);

        for (Overlap overlap : Overlap.values()) {
            counts.put(overlap, 0);
        }

        /*
         * Classify each atom using local-name overlap.
         */
        for (int i = 0; i < base.atoms.size(); i++) {

            Atom atom = base.atoms.get(i);

            Set<String> atomTerms =
                getTerms(atom.getAxioms());

            Set<String> sharedTerms =
                new HashSet<>(atomTerms);

            /*
             * Intersect local-name sets.
             */
            sharedTerms.retainAll(reference.terms);

            Overlap overlap = classify(
                atomTerms,
                sharedTerms
            );

            counts.put(
                overlap,
                counts.get(overlap) + 1
            );

            nodes.add(
                new Node(
                    i,
                    atom,
                    colorFor(overlap),
                    overlap,
                    atomTerms,
                    sharedTerms
                )
            );
        }

        /*
         * Build dependency edges.
         */
        List<Edge> edges = buildEdges(
            base,
            base.atoms
        );

        /*
         * Export files.
         */
        exportFiles(
            basename,
            nodes,
            edges,
            base.name,
            reference.name
        );

        /*
         * Print summary.
         */
        System.out.println(
            "\nComparison: "
            + base.name
            + " vs "
            + reference.name
        );

        System.out.println(
            "  Total atoms:      " + nodes.size()
        );

        System.out.println(
            "  No overlap:       "
            + counts.get(Overlap.NONE)
        );

        System.out.println(
            "  Partial overlap:  "
            + counts.get(Overlap.PARTIAL)
        );

        System.out.println(
            "  Complete overlap: "
            + counts.get(Overlap.COMPLETE)
        );

        System.out.println(
            "  No terms:         "
            + counts.get(Overlap.NO_TERMS)
        );

        System.out.println(
            "  Dependencies:     " + edges.size()
        );

        /*
         * Print shared terms for each atom.
         */
        for (Node node : nodes) {

            if (!node.sharedTerms.isEmpty()) {

                System.out.printf(
                    Locale.ROOT,
                    "%n  Atom A%d (%s): %.2f%% shared%n",
                    node.id + 1,
                    node.overlap,
                    node.getTermOverlapPercentage()
                );

                System.out.println(
                    "    Axioms: "
                    + node.atom.getAxioms().size()
                );

                System.out.println(
                    "    Terms: "
                    + node.atomTerms.size()
                );

                System.out.println(
                    "    Shared terms: "
                    + node.sharedTerms.size()
                );

                node.sharedTerms.stream()
                    .sorted()
                    .forEach(term ->
                        System.out.println(
                            "      " + term
                        )
                    );
            }
        }

        /*
         * Warn if there is no matching terminology.
         */
        if (counts.get(Overlap.COMPLETE) == 0
                && counts.get(Overlap.PARTIAL) == 0) {

            System.out.println(
                "  WARNING: No shared terms found."
            );
        }
    }

    /*
     * =====================================================
     * Export standalone AD
     * =====================================================
     */

    private static void exportSingle(
            String basename,
            OntologyData ontology) throws IOException {

        List<Node> nodes = new ArrayList<>();

        for (int i = 0; i < ontology.atoms.size(); i++) {

            Atom atom = ontology.atoms.get(i);

            nodes.add(
                new Node(
                    i,
                    atom,
                    GREY,
                    Overlap.NOT_APPLICABLE,
                    getTerms(atom.getAxioms()),
                    Collections.emptySet()
                )
            );
        }

        List<Edge> edges = buildEdges(
            ontology,
            ontology.atoms
        );

        exportFiles(
            basename,
            nodes,
            edges,
            ontology.name,
            ""
        );

        System.out.println(
            "\nStandalone AD: "
            + ontology.name
            + " (" + nodes.size() + " atoms)"
        );
    }

    /*
     * =====================================================
     * Build dependency edges
     * =====================================================
     */

    private static List<Edge> buildEdges(
            OntologyData ontology,
            List<Atom> atoms) {

        List<Edge> edges = new ArrayList<>();

        Map<Atom, Integer> ids = new HashMap<>();

        for (int i = 0; i < atoms.size(); i++) {
            ids.put(atoms.get(i), i);
        }

        Set<String> seen = new HashSet<>();

        for (Atom atom : atoms) {

            int source = ids.get(atom);

            Set<Atom> dependencies =
                ontology.ad.getDependencies(
                    atom,
                    DIRECT_DEPENDENCIES_ONLY
                );

            for (Atom dependency : dependencies) {

                Integer target = ids.get(dependency);

                if (target == null || target == source) {
                    continue;
                }

                String edgeKey =
                    source + "->" + target;

                if (seen.add(edgeKey)) {

                    edges.add(
                        new Edge(source, target)
                    );
                }
            }
        }

        edges.sort(
            Comparator
                .comparingInt((Edge e) -> e.source)
                .thenComparingInt(e -> e.target)
        );

        return edges;
    }

    /*
     * =====================================================
     * Export all file formats
     * =====================================================
     */

    private static void exportFiles(
            String basename,
            List<Node> nodes,
            List<Edge> edges,
            String base,
            String reference) throws IOException {

        writeGML(
            OUTPUT_DIR.resolve(basename + ".gml"),
            nodes,
            edges
        );

        writeGraphML(
            OUTPUT_DIR.resolve(basename + ".graphml"),
            nodes,
            edges
        );

        writeCSV(
            OUTPUT_DIR.resolve(basename + "_atoms.csv"),
            nodes,
            base,
            reference
        );
    }

    /*
     * =====================================================
     * Export GML
     * =====================================================
     */

    private static void writeGML(
            Path path,
            List<Node> nodes,
            List<Edge> edges) throws IOException {

        try (BufferedWriter writer =
                Files.newBufferedWriter(
                    path,
                    StandardCharsets.UTF_8
                )) {

            writer.write("graph [\n");
            writer.write("  directed 1\n");

            int columns = Math.max(
                1,
                (int) Math.ceil(Math.sqrt(nodes.size()))
            );

            for (Node node : nodes) {

                double x =
                    80 + (node.id % columns) * 90;

                double y =
                    80 + (node.id / columns) * 90;

                String label = SHOW_LABELS
                    ? "A" + (node.id + 1)
                    : "";

                writer.write("  node [\n");

                writer.write(
                    "    id " + node.id + "\n"
                );

                writer.write(
                    "    label \"" + label + "\"\n"
                );

                writer.write("    graphics [\n");

                writer.write(
                    "      x " + fmt(x) + "\n"
                );

                writer.write(
                    "      y " + fmt(y) + "\n"
                );

                writer.write("      w 46.0\n");
                writer.write("      h 46.0\n");
                writer.write("      type \"ellipse\"\n");

                writer.write(
                    "      fill \"" + node.color + "\"\n"
                );

                writer.write(
                    "      outline \"#604A32\"\n"
                );

                writer.write("    ]\n");
                writer.write("  ]\n");
            }

            for (Edge edge : edges) {

                writer.write("  edge [\n");

                writer.write(
                    "    source " + edge.source + "\n"
                );

                writer.write(
                    "    target " + edge.target + "\n"
                );

                writer.write("    graphics [\n");

                writer.write(
                    "      fill \"#777777\"\n"
                );

                writer.write(
                    "      targetArrow \"standard\"\n"
                );

                writer.write("    ]\n");
                writer.write("  ]\n");
            }

            writer.write("]\n");
        }
    }

    /*
     * =====================================================
     * Export GraphML for yEd
     * =====================================================
     */

    private static void writeGraphML(
            Path path,
            List<Node> nodes,
            List<Edge> edges) throws IOException {

        try (BufferedWriter writer =
                Files.newBufferedWriter(
                    path,
                    StandardCharsets.UTF_8
                )) {

            writer.write(
                "<?xml version=\"1.0\" encoding=\"UTF-8\"?>\n"
            );

            writer.write(
                "<graphml "
                + "xmlns=\"http://graphml.graphdrawing.org/xmlns\" "
                + "xmlns:y=\"http://www.yworks.com/xml/graphml\">\n"
            );

            writer.write(
                "  <key id=\"d0\" for=\"node\" "
                + "yfiles.type=\"nodegraphics\"/>\n"
            );

            writer.write(
                "  <key id=\"d1\" for=\"edge\" "
                + "yfiles.type=\"edgegraphics\"/>\n"
            );

            writer.write(
                "  <graph id=\"G\" edgedefault=\"directed\">\n"
            );

            int columns = Math.max(
                1,
                (int) Math.ceil(Math.sqrt(nodes.size()))
            );

            for (Node node : nodes) {

                double x =
                    60 + (node.id % columns) * 90;

                double y =
                    60 + (node.id / columns) * 90;

                String label = SHOW_LABELS
                    ? "A" + (node.id + 1)
                    : "";

                writer.write(
                    "    <node id=\"n" + node.id
                    + "\"><data key=\"d0\"><y:ShapeNode>\n"
                );

                writer.write(
                    "      <y:Geometry x=\"" + fmt(x)
                    + "\" y=\"" + fmt(y)
                    + "\" width=\"46.0\" height=\"46.0\"/>\n"
                );

                writer.write(
                    "      <y:Fill color=\""
                    + node.color
                    + "\" transparent=\"false\"/>\n"
                );

                writer.write(
                    "      <y:BorderStyle color=\"#604A32\" "
                    + "type=\"line\" width=\"1.0\"/>\n"
                );

                writer.write(
                    "      <y:NodeLabel fontSize=\"10\" "
                    + "alignment=\"center\">"
                    + label
                    + "</y:NodeLabel>\n"
                );

                writer.write(
                    "      <y:Shape type=\"ellipse\"/>\n"
                );

                writer.write(
                    "    </y:ShapeNode></data></node>\n"
                );
            }

            for (int i = 0; i < edges.size(); i++) {

                Edge edge = edges.get(i);

                writer.write(
                    "    <edge id=\"e" + i
                    + "\" source=\"n" + edge.source
                    + "\" target=\"n" + edge.target
                    + "\">\n"
                );

                writer.write(
                    "      <data key=\"d1\"><y:PolyLineEdge>\n"
                );

                writer.write(
                    "        <y:LineStyle color=\"#777777\" "
                    + "type=\"line\" width=\"1.0\"/>\n"
                );

                writer.write(
                    "        <y:Arrows source=\"none\" "
                    + "target=\"standard\"/>\n"
                );

                writer.write(
                    "        <y:BendStyle "
                    + "smoothed=\"false\"/>\n"
                );

                writer.write(
                    "      </y:PolyLineEdge></data></edge>\n"
                );
            }

            writer.write("  </graph>\n");
            writer.write("</graphml>\n");
        }
    }

    /*
     * =====================================================
     * Export CSV
     *
     * Includes term overlap percentage.
     * =====================================================
     */

    private static void writeCSV(
            Path path,
            List<Node> nodes,
            String base,
            String reference) throws IOException {

        try (BufferedWriter writer =
                Files.newBufferedWriter(
                    path,
                    StandardCharsets.UTF_8
                )) {

            writer.write(
                "atom,base,reference,color,overlap,"
                + "axioms,terms,shared_terms,"
                + "term_overlap_percent,shared_term_names\n"
            );

            for (Node node : nodes) {

                String shared = node.sharedTerms
                    .stream()
                    .sorted()
                    .collect(Collectors.joining("; "));

                double percentage =
                    node.getTermOverlapPercentage();

                String percentageText =
                    Double.isNaN(percentage)
                    ? ""
                    : fmtPercentage(percentage);

                writer.write(
                    csv("A" + (node.id + 1))
                    + "," + csv(base)
                    + "," + csv(reference)
                    + "," + csv(node.color)
                    + "," + csv(node.overlap.toString())
                    + "," + node.atom.getAxioms().size()
                    + "," + node.atomTerms.size()
                    + "," + node.sharedTerms.size()
                    + "," + percentageText
                    + "," + csv(shared)
                    + "\n"
                );
            }
        }
    }

    /*
     * =====================================================
     * Helpers
     * =====================================================
     */

    private static String csv(String value) {

        return "\""
            + value.replace("\"", "\"\"")
            + "\"";
    }

    private static String fmt(double value) {

        return String.format(
            Locale.ROOT,
            "%.1f",
            value
        );
    }

    private static String fmtPercentage(double value) {

        return String.format(
            Locale.ROOT,
            "%.2f",
            value
        );
    }
}
