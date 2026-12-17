
package transit.ac.uk.ESWC2027;

import java.io.File;
import java.util.*;
import java.util.stream.Collectors;

import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.model.*;
import org.semanticweb.owlapi.model.parameters.Imports;

import uk.ac.manchester.cs.atomicdecomposition.Atom;
import uk.ac.manchester.cs.atomicdecomposition.AtomicDecomposition;
import uk.ac.manchester.cs.atomicdecomposition.AtomicDecompositionImpl;
import uk.ac.manchester.cs.owlapi.modularity.ModuleType;

public class OntologyStatistics {

    private static final Imports IMPORTS = Imports.INCLUDED;

    private static final boolean EXCLUDE_BUILT_IN_ENTITIES = true;

    public static void main(String[] args) {

        File directory = new File("gtfs");

        File[] files = directory.listFiles(
            file -> file.isFile() && isOntologyFile(file)
        );

        if (files == null || files.length == 0) {
            throw new IllegalArgumentException(
                "No ontology files found in: "
                + directory.getAbsolutePath()
            );
        }

        Arrays.sort(files, Comparator.comparing(File::getName));

        /*
         * Print the statistics header
         */
        System.out.println(
            "Ontology\t"
            + "TRBox axioms\t"
            + "Avg axiom length\t"
            + "Classes\t"
            + "Object properties\t"
            + "Data properties\t"
            + "Atoms\t"
            + "Avg atom size\t"
            + "Avg atom length\t"
            + "AD axioms\t"
            + "Coverage (%)"
        );

        for (File file : files) {

            try {
                computeStatistics(file);
            } catch (Exception e) {
                System.err.println(
                    "Failed to process " + file.getName()
                );
                e.printStackTrace();
            }
        }
    }

    private static void computeStatistics(File file)
            throws OWLOntologyCreationException {

        /*
         * Use a separate manager for each ontology
         */
        OWLOntologyManager manager =
            OWLManager.createOWLOntologyManager();

        OWLOntology ontology =
            manager.loadOntologyFromOntologyDocument(file);

        /*
         * 1. TRBox axioms
         */
        Set<OWLAxiom> trboxAxioms = new HashSet<>();

        trboxAxioms.addAll(
            ontology.getTBoxAxioms(IMPORTS)
        );

        trboxAxioms.addAll(
            ontology.getRBoxAxioms(IMPORTS)
        );

        // Ignore axiom annotations and remove duplicates
        trboxAxioms = trboxAxioms.stream()
            .map(ax -> (OWLAxiom) ax.getAxiomWithoutAnnotations())
            .collect(Collectors.toSet());

        int numberOfTRBoxAxioms = trboxAxioms.size();

        /*
         * 2. Average axiom length
         */
        long totalAxiomLength = trboxAxioms.stream()
            .mapToLong(AxiomLength::length)
            .sum();

        double averageAxiomLength = average(
            totalAxiomLength,
            numberOfTRBoxAxioms
        );

        /*
         * 3. Number of OWL classes
         */
        long numberOfClasses = ontology
            .getClassesInSignature(IMPORTS)
            .stream()
            .filter(OntologyStatistics::includeEntity)
            .count();

        /*
         * 4. Number of OWL object properties
         */
        long numberOfObjectProperties = ontology
            .getObjectPropertiesInSignature(IMPORTS)
            .stream()
            .filter(OntologyStatistics::includeEntity)
            .count();

        /*
         * 5. Number of OWL data properties
         */
        long numberOfDataProperties = ontology
            .getDataPropertiesInSignature(IMPORTS)
            .stream()
            .filter(OntologyStatistics::includeEntity)
            .count();

        /*
         * 6. Bottom Atomic Decomposition
         */
        Set<Atom> atoms = Collections.emptySet();

        if (!trboxAxioms.isEmpty()) {

            AtomicDecomposition decomposition =
                new AtomicDecompositionImpl(
                    new ArrayList<>(trboxAxioms),
                    ModuleType.BOT
                );

            atoms = decomposition.getAtoms();
        }

        int numberOfAtoms = atoms.size();

        /*
         * 7. Average number of axioms per atom
         *
         * 8. Average length per atom
         *
         * 9. Collect distinct axioms in AD
         */
        long totalAtomSize = 0;
        long totalAtomLength = 0;

        Set<OWLAxiom> axiomsInAtoms = new HashSet<>();

        for (Atom atom : atoms) {

            Collection<OWLAxiom> atomAxioms =
                atom.getAxioms();

            // Number of axioms in the current atom
            totalAtomSize += atomAxioms.size();

            // Sum of axiom lengths in the current atom
            long atomLength = atomAxioms.stream()
                .mapToLong(AxiomLength::length)
                .sum();

            totalAtomLength += atomLength;

            /*
             * Collect distinct axioms.
             *
             * Remove annotations to ensure consistent
             * comparison with the original TRBox axioms.
             */
            atomAxioms.stream()
                .map(ax -> (OWLAxiom) ax.getAxiomWithoutAnnotations())
                .forEach(axiomsInAtoms::add);
        }

        double averageAtomSize = average(
            totalAtomSize,
            numberOfAtoms
        );

        double averageAtomLength = average(
            totalAtomLength,
            numberOfAtoms
        );

        /*
         * 10. Number of TRBox axioms occurring in AD
         */
        Set<OWLAxiom> coveredAxioms =
            new HashSet<>(axiomsInAtoms);

        coveredAxioms.retainAll(trboxAxioms);

        long numberOfAxiomsInAD = coveredAxioms.size();

        /*
         * 11. AD coverage (%)
         */
        double coverage = numberOfTRBoxAxioms == 0
            ? Double.NaN
            : 100.0 * numberOfAxiomsInAD
                / numberOfTRBoxAxioms;

        /*
         * 12. Identify TRBox axioms NOT included in AD
         *
         * Uncovered = TRBox axioms - AD axioms
         */
        Set<OWLAxiom> uncoveredAxioms =
            new HashSet<>(trboxAxioms);

        uncoveredAxioms.removeAll(axiomsInAtoms);

        int numberOfUncoveredAxioms = uncoveredAxioms.size();

        /*
         * Print statistics
         */
        System.out.printf(
            Locale.ROOT,
            "%s\t%d\t%.3f\t%d\t%d\t%d\t%d\t%.3f\t%.3f\t%d\t%.2f%n",
            file.getName(),
            numberOfTRBoxAxioms,
            averageAxiomLength,
            numberOfClasses,
            numberOfObjectProperties,
            numberOfDataProperties,
            numberOfAtoms,
            averageAtomSize,
            averageAtomLength,
            numberOfAxiomsInAD,
            coverage
        );

        /*
         * 13. Print uncovered axioms
         *
         * Output to System.err so that the TSV
         * statistics remain separate.
         */
        System.err.println();
        System.err.println(
            "=================================================="
        );
        System.err.println(
            "Ontology: " + file.getName()
        );
        System.err.println(
            "=================================================="
        );

        System.err.printf(
            Locale.ROOT,
            "TRBox axioms: %d%n"
            + "Axioms in AD: %d%n"
            + "Uncovered axioms: %d%n"
            + "Coverage: %.2f%%%n",
            numberOfTRBoxAxioms,
            numberOfAxiomsInAD,
            numberOfUncoveredAxioms,
            coverage
        );

        if (uncoveredAxioms.isEmpty()) {

            System.err.println(
                "All TRBox axioms are included in the AD."
            );

        } else {

            System.err.println();
            System.err.println(
                "TRBox axioms NOT included in the AD:"
            );

            /*
             * Sort uncovered axioms:
             *
             * 1. By axiom type
             * 2. By axiom representation
             */
            List<OWLAxiom> sortedUncoveredAxioms =
                new ArrayList<>(uncoveredAxioms);

            sortedUncoveredAxioms.sort(
                Comparator
                    .comparing(
                        (OWLAxiom ax) ->
                            ax.getAxiomType().toString()
                    )
                    .thenComparing(OWLAxiom::toString)
            );

            int index = 1;

            for (OWLAxiom axiom : sortedUncoveredAxioms) {

                System.err.printf(
                    Locale.ROOT,
                    "%n[%d] Axiom type: %s%n",
                    index++,
                    axiom.getAxiomType()
                );

                System.err.println(
                    "    " + axiom
                );
            }
        }

        System.err.println();
        System.err.println(
            "=================================================="
        );

        manager.removeOntology(ontology);
    }

    private static boolean includeEntity(OWLEntity entity) {

        return !EXCLUDE_BUILT_IN_ENTITIES
            || !entity.isBuiltIn();
    }

    private static double average(long sum, long count) {

        return count == 0
            ? Double.NaN
            : (double) sum / count;
    }

    private static boolean isOntologyFile(File file) {

        String name = file.getName().toLowerCase(Locale.ROOT);

        return name.endsWith(".owl")
            || name.endsWith(".rdf")
            || name.endsWith(".ttl")
            || name.endsWith(".xml")
            || name.endsWith(".ofn")
            || name.endsWith(".omn")
            || name.endsWith(".nt")
            || name.endsWith(".obo");
    }
}
