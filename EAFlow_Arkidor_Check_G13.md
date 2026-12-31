# MyEA G13 · XML exchange test results

20 December 2026 · Test record from before the name change · Phase 1 · Specification Part 8, Standards Interoperability

**Test result.** Arkidor could not open the file from the prototype. The step that compares the model after it is exported back has therefore not been tested yet.

## Steps to repeat the test

1. Use EAFlow_Prototype_Export.xml, created by generateArchimate4Xml() from the initial data in eaflow-prototype.html, without changing the namespace. The SHA-256 check gave the same value for the original and the test copy: `32BC1B686405C75775BDB10BB66D1134ED101F9D85837DA2BD097CBE30CEF791`
2. Open [Arkidor](https://app.arkidor.io/) in Microsoft Edge on Windows. Use an empty v3.2 model, select File → Open, then select the attached XML file.
3. Change the empty model to v4.0 through the Migration Assistant, and try to open the same file again.

The same message appeared both times.

> Could not open file: Not an ArchiMate Open Exchange file (unrecognised namespace "http://www.opengroup.org/xsd/archimate/4.0/")

## File check before import

A general XML parser can read the file. It has 18 elements from the sample data and one additional Plateau, which gives 19 unique identifiers. All 13 relationships refer to endpoints that exist, and they have multiplicity on both ends. The check found 30 profileRef entries and 54 attribute values. The file has not yet been checked against an official XSD.

The 18 source items have owner, partition, criticality and domain, but the exporter does not write these four fields directly. The source sample has 6 domain codes, so it cannot yet be used to confirm that all 7 domains are covered.

## Next checks

- **Separate model and exchange versions.** Inspect a known-good export from the target tool and confirm the applicable schema before mapping any fields.
- **Preserve metadata.** Map ownership, partition, criticality, domain and profile values explicitly. Document unsupported fields.
- **Repeat the round trip.** Compare identifiers, names, types, domain structure, property values, relationship direction and multiplicity after reopening. A namespace replacement alone cannot demonstrate compatibility.

This result applies only to the file and program that were tested. It does not determine whether a version 4 XSD has been published.
