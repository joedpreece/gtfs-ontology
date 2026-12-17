package transit.ac.uk.ESWC2027;

import org.semanticweb.owlapi.model.*;

public final class AxiomLength {

    private AxiomLength() {
    }

    /*
     * =====================================================
     * Axiom length
     * =====================================================
     */

    public static int length(OWLAxiom axiom) {

        /*
         * TBox axioms
         */

        // C SubClassOf D
        if (axiom instanceof OWLSubClassOfAxiom) {

            OWLSubClassOfAxiom ax =
                (OWLSubClassOfAxiom) axiom;

            return length(ax.getSubClass())
                 + length(ax.getSuperClass());
        }

        // EquivalentClasses and DisjointClasses
        if (axiom instanceof OWLEquivalentClassesAxiom
                || axiom instanceof OWLDisjointClassesAxiom) {

            OWLNaryClassAxiom ax =
                (OWLNaryClassAxiom) axiom;

            return ax.getClassExpressions()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        // DisjointUnion
        if (axiom instanceof OWLDisjointUnionAxiom) {

            OWLDisjointUnionAxiom ax =
                (OWLDisjointUnionAxiom) axiom;

            return length(ax.getOWLEquivalentClassesAxiom())
                 + length(ax.getOWLDisjointClassesAxiom());
        }

        /*
         * Object property axioms
         */

        // r SubPropertyOf s
        if (axiom instanceof OWLSubObjectPropertyOfAxiom) {

            OWLSubObjectPropertyOfAxiom ax =
                (OWLSubObjectPropertyOfAxiom) axiom;

            return length(ax.getSubProperty())
                 + length(ax.getSuperProperty());
        }

        // r1 o ... o rn SubPropertyOf s
        if (axiom instanceof OWLSubPropertyChainOfAxiom) {

            OWLSubPropertyChainOfAxiom ax =
                (OWLSubPropertyChainOfAxiom) axiom;

            int chainLength = ax.getPropertyChain()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();

            return chainLength
                 + length(ax.getSuperProperty());
        }

        // EquivalentObjectProperties
        if (axiom instanceof OWLEquivalentObjectPropertiesAxiom) {

            OWLEquivalentObjectPropertiesAxiom ax =
                (OWLEquivalentObjectPropertiesAxiom) axiom;

            return ax.getProperties()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        // DisjointObjectProperties
        if (axiom instanceof OWLDisjointObjectPropertiesAxiom) {

            OWLDisjointObjectPropertiesAxiom ax =
                (OWLDisjointObjectPropertiesAxiom) axiom;

            return ax.getProperties()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        // InverseObjectProperties(r, s)
        if (axiom instanceof OWLInverseObjectPropertiesAxiom) {

            OWLInverseObjectPropertiesAxiom ax =
                (OWLInverseObjectPropertiesAxiom) axiom;

            return length(ax.getFirstProperty())
                 + length(ax.getSecondProperty());
        }

        // ObjectPropertyDomain(r, C)
        // Equivalent to: exists r.Top SubClassOf C
        if (axiom instanceof OWLObjectPropertyDomainAxiom) {

            OWLObjectPropertyDomainAxiom ax =
                (OWLObjectPropertyDomainAxiom) axiom;

            return length(ax.getProperty())
                 + length(ax.getDomain());
        }

        // ObjectPropertyRange(r, C)
        // Equivalent to: Top SubClassOf forall r.C
        if (axiom instanceof OWLObjectPropertyRangeAxiom) {

            OWLObjectPropertyRangeAxiom ax =
                (OWLObjectPropertyRangeAxiom) axiom;

            return length(ax.getProperty())
                 + length(ax.getRange());
        }

        // Trans(r), Func(r), InvFunc(r), Refl(r), Irrefl(r)
        if (axiom instanceof OWLTransitiveObjectPropertyAxiom
                || axiom instanceof OWLFunctionalObjectPropertyAxiom
                || axiom instanceof OWLInverseFunctionalObjectPropertyAxiom
                || axiom instanceof OWLReflexiveObjectPropertyAxiom
                || axiom instanceof OWLIrreflexiveObjectPropertyAxiom) {

            return 1;
        }

        // Sym(r): r EquivalentTo inverse(r)
        // Asym(r): DisjointProperties(r, inverse(r))
        if (axiom instanceof OWLSymmetricObjectPropertyAxiom
                || axiom instanceof OWLAsymmetricObjectPropertyAxiom) {

            return 2;
        }

        /*
         * Data property axioms
         */

        // p SubPropertyOf q
        if (axiom instanceof OWLSubDataPropertyOfAxiom) {

            OWLSubDataPropertyOfAxiom ax =
                (OWLSubDataPropertyOfAxiom) axiom;

            return length(ax.getSubProperty())
                 + length(ax.getSuperProperty());
        }

        // EquivalentDataProperties
        if (axiom instanceof OWLEquivalentDataPropertiesAxiom) {

            OWLEquivalentDataPropertiesAxiom ax =
                (OWLEquivalentDataPropertiesAxiom) axiom;

            return ax.getProperties()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        // DisjointDataProperties
        if (axiom instanceof OWLDisjointDataPropertiesAxiom) {

            OWLDisjointDataPropertiesAxiom ax =
                (OWLDisjointDataPropertiesAxiom) axiom;

            return ax.getProperties()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        // DataPropertyDomain(p, C)
        if (axiom instanceof OWLDataPropertyDomainAxiom) {

            OWLDataPropertyDomainAxiom ax =
                (OWLDataPropertyDomainAxiom) axiom;

            return length(ax.getProperty())
                 + length(ax.getDomain());
        }

        // DataPropertyRange(p, R)
        if (axiom instanceof OWLDataPropertyRangeAxiom) {

            OWLDataPropertyRangeAxiom ax =
                (OWLDataPropertyRangeAxiom) axiom;

            return length(ax.getProperty())
                 + length(ax.getRange());
        }

        // FunctionalDataProperty(p)
        if (axiom instanceof OWLFunctionalDataPropertyAxiom) {

            return 1;
        }

        // DatatypeDefinition
        if (axiom instanceof OWLDatatypeDefinitionAxiom) {

            OWLDatatypeDefinitionAxiom ax =
                (OWLDatatypeDefinitionAxiom) axiom;

            return length(ax.getDatatype())
                 + length(ax.getDataRange());
        }

        // HasKey(C, p1, ..., pn)
        if (axiom instanceof OWLHasKeyAxiom) {

            OWLHasKeyAxiom ax =
                (OWLHasKeyAxiom) axiom;

            return length(ax.getClassExpression())
                 + ax.getPropertyExpressions().size();
        }

        /*
         * ABox axioms
         *
         * Not used in TRBox statistics, but included
         * for completeness with respect to the definition.
         */

        // C(a)
        if (axiom instanceof OWLClassAssertionAxiom) {

            OWLClassAssertionAxiom ax =
                (OWLClassAssertionAxiom) axiom;

            return length(ax.getClassExpression()) + 1;
        }

        // r(a,b) or p(a,v)
        if (axiom instanceof OWLObjectPropertyAssertionAxiom
                || axiom instanceof OWLDataPropertyAssertionAxiom
                || axiom instanceof OWLNegativeObjectPropertyAssertionAxiom
                || axiom instanceof OWLNegativeDataPropertyAssertionAxiom) {

            return 3;
        }

        // SameIndividual and DifferentIndividuals
        if (axiom instanceof OWLSameIndividualAxiom) {

            return ((OWLSameIndividualAxiom) axiom)
                .getIndividuals().size();
        }

        if (axiom instanceof OWLDifferentIndividualsAxiom) {

            return ((OWLDifferentIndividualsAxiom) axiom)
                .getIndividuals().size();
        }

        /*
         * Do not silently return zero for unsupported axioms.
         */
        throw new UnsupportedOperationException(
            "Unsupported axiom type: "
            + axiom.getAxiomType()
            + "\n" + axiom
        );
    }

    /*
     * =====================================================
     * Class expression length
     * =====================================================
     */

    public static int length(OWLClassExpression expression) {

        // l(Top) = l(Bottom) = 0
        if (expression.isOWLThing()
                || expression.isOWLNothing()) {

            return 0;
        }

        // l(A) = 1
        if (expression instanceof OWLClass) {

            return 1;
        }

        // l(not C) = l(C)
        if (expression instanceof OWLObjectComplementOf) {

            OWLObjectComplementOf ce =
                (OWLObjectComplementOf) expression;

            return length(ce.getOperand());
        }

        // l(C and D) = l(C or D) = l(C) + l(D)
        if (expression instanceof OWLObjectIntersectionOf) {

            OWLObjectIntersectionOf ce =
                (OWLObjectIntersectionOf) expression;

            return ce.getOperands()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        if (expression instanceof OWLObjectUnionOf) {

            OWLObjectUnionOf ce =
                (OWLObjectUnionOf) expression;

            return ce.getOperands()
                .stream()
                .mapToInt(AxiomLength::length)
                .sum();
        }

        /*
         * Object restrictions:
         *
         * exists r.C
         * forall r.C
         * >= n r.C
         * <= n r.C
         * = n r.C
         *
         * l = 1 + l(C)
         */
        if (expression instanceof OWLQuantifiedObjectRestriction) {

            OWLQuantifiedObjectRestriction ce =
                (OWLQuantifiedObjectRestriction) expression;

            return 1 + length(ce.getFiller());
        }

        /*
         * Data restrictions:
         *
         * exists p.R
         * forall p.R
         * >= n p.R
         * <= n p.R
         * = n p.R
         *
         * l = 1 + l(R)
         */
        if (expression instanceof OWLQuantifiedDataRestriction) {

            OWLQuantifiedDataRestriction ce =
                (OWLQuantifiedDataRestriction) expression;

            return 1 + length(ce.getFiller());
        }

        // l({a}) = 1
        // l({a1, ..., an}) = n
        if (expression instanceof OWLObjectOneOf) {

            OWLObjectOneOf ce =
                (OWLObjectOneOf) expression;

            return ce.getIndividuals().size();
        }

        // ObjectHasValue(r, a) = exists r.{a}
        if (expression instanceof OWLObjectHasValue) {

            return 2;
        }

        // DataHasValue(p, v)
        // Extension: count one property and one literal
        if (expression instanceof OWLDataHasValue) {

            return 2;
        }

        // ObjectHasSelf(r)
        if (expression instanceof OWLObjectHasSelf) {

            return 1;
        }

        throw new UnsupportedOperationException(
            "Unsupported class expression: "
            + expression.getClassExpressionType()
            + "\n" + expression
        );
    }

    /*
     * =====================================================
     * Object property expression length
     * =====================================================
     */

    public static int length(
            OWLObjectPropertyExpression property) {

        // l(r) = l(inverse(r)) = 1
        return 1;
    }

    /*
     * =====================================================
     * Data property expression length
     * =====================================================
     */

    public static int length(
            OWLDataPropertyExpression property) {

        return 1;
    }

    /*
     * =====================================================
     * Datatype / data range length
     * =====================================================
     */

    public static int length(OWLDataRange dataRange) {

        // l(R) = 0
        // Extended here to all OWL data ranges
        return 0;
    }
}
