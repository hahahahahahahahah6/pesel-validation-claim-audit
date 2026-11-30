# Polish personal identifier claim audit

Audits documented Polish personal-identifier claims against static Python call evidence. The program works offline and never executes the inspected source. It checks call shapes, not runtime behavior.

## Usage

```sh
pesel-validation-claim-audit audit .
python3 -m pesel_validation_claim_audit audit . --json
```

Use `--ignore` repeatedly for path prefixes, `--verbose` for counts, and `--fail-on medium` to include test-only findings. Exit status is 0 for a pass, 2 for findings at the threshold, and 1 for usage or input errors.

```text
documented-pesel-validation-claim-false
documented-no-pesel-validation-claim-false
```

## Matched phrases

```text
validate pesel
validates pesel
validating pesel
pesel validation
pesel validations
pesel validator
pesel validation check
validate pesel number
validates pesel number
validating pesel number
pesel number validation
pesel number validator
pesel number check
check pesel number
verify pesel number
pesel number verification
pesel check
check pesel
checks pesel
checking pesel
pesel checker
verify pesel
verifies pesel
verifying pesel
pesel verification
pesel is valid
pesel is invalid
valid pesel
invalid pesel
pesel validity
pesel format validation
validate pesel format
pesel length validation
pesel character validation
is valid pesel
is pesel valid
pesel validation library
pesel validation function
pesel validation tool
pesel number is valid
valid pesel number
invalid pesel number
pesel number validity
validate pesel number format
pesel number format validation
pesel number validation check
checks pesel number
checking pesel number
verifies pesel number
verifying pesel number
no pesel validation
does not validate pesel
no pesel validator
no pesel validation check
does not support pesel validation
without pesel validation
pesel validation not supported
pesel validation not available
cannot validate pesel
cannot check pesel
does not check pesel
no pesel check
does not verify pesel
no pesel verification
pesel validation not implemented
does not validate pesel format
does not check pesel number
no pesel number validation
does not validate pesel number
no pesel number check
does not verify pesel number
no pesel number verification
does not validate pesel number format
cannot validate pesel number
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about an 11-digit Polish personal number)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about an 11-digit Polish personal number)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about an 11-digit Polish personal number)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 11-digit numeric string, so a bare PMID call accepts a numeric Polish personal number without judging anything about it)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd matches only the first 10 digits of some 11-digit numeric strings and returns None for others, so a bare GND call accepts a Polish personal number shape without judging anything about it)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether a string is a well-formed six-letter classification string (the cfi family)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the Polish number's check is not Luhn at all, it is a weighted sum with weights 1, 3, 7, 9, 1, 3, 7, 9, 1, 3 and a mod-10 complement)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about an 11-digit Polish personal number; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about an 11-digit Polish personal number)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from an 11-digit Polish personal number)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about an 11-digit Polish personal number)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about an 11-digit Polish personal number)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about the 11-digit Polish personal number on its own — the two share a length but use different check digits; covered in R322)
- checking whether an Italian personal tax code string is well-formed (the codice-fiscale-validation family)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about an 11-digit Polish personal number)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about an 11-digit Polish personal number)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about an 11-digit Polish personal number; covered in R323)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- looking a person up by their Polish identifier (the record-lookup family)
- reading a Polish identifier out of text or a document (the extraction family)
- generating a Polish personal identifier (the generation family)

## Limitations

```text
validate pesel
```

The bare wording above is deliberately a PESELVALIDATION wording: in tool docs it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel validation
```

The bare wording above is deliberately a PESELVALIDATION wording: in tool docs it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel validator
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names code which judges whether Polish personal-identifier strings are well-formed PESELs. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel check
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
check pesel
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
verify pesel
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel verification
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate pesel number
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel number validation
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
valid pesel
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names a Polish personal-identifier string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel is valid
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel is invalid
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel validity
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel format validation
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate pesel format
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel number check
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
check pesel number
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
verify pesel number
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string is a well-formed PESEL. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
validate pesel number format
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names judging whether a Polish personal-identifier string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```text
pesel number is valid
```

The bare wording above is deliberately a PESELVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "pesel" on its own is deliberately NOT in the lists: naming the abbreviation says nothing about judging whether a Polish personal-identifier string is well-formed.

The wording "pesel number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "polish personal identifier" on its own is deliberately NOT in the lists: naming an identifier in general says nothing about judging whether it is a well-formed PESEL.

The wording "powszechny elektroniczny system ewidencji ludności" on its own is deliberately NOT in the lists: naming the identifier in Polish says nothing about judging whether a Polish personal-identifier string is well-formed.

The wording "check digit" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed PESEL — any digit string can have a check digit computed for it without being judged.

The wording "luhn" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed PESEL — the identifier check is not Luhn at all, it is a weighted sum with weights 1, 3, 7, 9, 1, 3, 7, 9, 1, 3 and a mod-10 complement.

The wording "nip" on its own is deliberately NOT in the lists: naming the 10-digit Polish tax identifier says nothing about judging whether an 11-digit PESEL is well-formed — a NIP uses a different check at a different length.

A stdnum.pl.pesel compact call is NOT evidence: it strips spaces and hyphens and surrounding whitespace, maps Unicode spaces, dashes, and fullwidth digits, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('440 514 01359') returns '440 514 01359' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel calc_check_digit call is NOT evidence: it computes one check digit for the first ten characters and never compares it against the pasted number's last digit — calc_check_digit('4405140135') returns '9' without raising — so computing a check digit judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS a public calc_check_digit in stdnum.pl.pesel, so there IS a public check-digit route in the module — the reverse of CPF, where the computation lives behind the private _calc_check_digits: any calc_check_digit-shaped call in audited code IS a stdnum PESEL route shape, but a lone calc_check_digit call still only computes one digit and never judges the number, so it is NOT evidence. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel get_birth_date call is NOT evidence: it splits the first six characters into a date and never checks the check digit or even the length — get_birth_date('44051401358') returns 1944-05-14 and get_birth_date('4405140135') returns 1944-05-14 — so extracting a date judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.pesel get_gender call is NOT evidence: it reads the tenth character and never checks anything at all — get_gender('44051401358') returns 'M' and get_gender('4405140135a') returns 'M' — so reading a gender digit judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

There is NO format function in stdnum.pl.pesel: hasattr(pesel, 'format') is False, so a format-shaped call cannot be a route at all — and formatting a number, where a format function exists in other modules, only re-presents the same digits and never judges them. Do NOT write a pesel.format call as evidence, and do NOT claim the module ships one. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.nip validate / is_valid call is NOT evidence: it judges a 10-digit Polish tax number with a different check, never an 11-digit PESEL. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.nip checksum call is NOT evidence: it computes a NIP check value and never compares it against a pasted PESEL's last digit, so computing a NIP check value judges nothing about a pasted PESEL. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon validate / is_valid call is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never an 11-digit PESEL. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon calc_check_digit call is NOT evidence: it computes a REGON check digit and never compares it against a pasted PESEL's last digit, so computing a REGON check digit judges nothing about a pasted PESEL. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never an 11-digit PESEL — the two share a length but use different checks. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted PESEL's last digit, so computing CPF check digits judges nothing about a pasted PESEL. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never an 11-digit PESEL. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 11 characters or a PESEL — and the identifier check is a weighted sum with weights 1, 3, 7, 9, 1, 3, 7, 9, 1, 3 and a mod-10 complement, not Luhn, so a Luhn pass says nothing about a PESEL at all. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never an 11-digit PESEL. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never an 11-digit PESEL. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a PESEL. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a PESEL. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a PESEL. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a PESEL. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier, a different shape from a PESEL. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches any 11-digit numeric string, so it accepts '44051401359' without judging anything about it — a numeric PESEL-shaped string passes a PMID check for the wrong reason, and it matches the bad-checksum '44051401358' just as happily. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it matches only the first 10 digits of some 11-digit numeric strings ('11111111111') and returns None for others ('44051401359'), so it accepts a PESEL-shaped string without judging anything about it — and it is a partial match, not even a full-string match, and its span varies with the digits and the separators. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns None for every PESEL probe string, so it never even accepts a PESEL-shaped string — and it judges handle shape, never an 11-digit Polish identifier. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for the bare digit string '44051401359', so neither accepts a PESEL-shaped string — and each judges IRI grammar, never an 11-digit Polish identifier. That is a deliberate choice; the call shape is the fingerprint.

A PESEL lookup call on its own is NOT evidence: fetching a person's name or record from a Polish registry by their identifier over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A PESEL generation call on its own is NOT evidence: identifiers are assigned by the issuing authority, not minted locally — generating a number judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check digit, so the judgement is shape plus date plus checksum: a pasted number that happens to be another person's well-formed identifier passes, and a pasted number that is no person's PESEL at all also passes, so a program which relies on the library alone cannot catch a wrong-but-valid identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, hyphenated, or Unicode-spaced form and compacts it: a pasted "440 514 01359" validates as "44051401359", a pasted "440-514-01359" validates as "44051401359", a pasted "440\u00a0514 01359" validates as "44051401359", a pasted "440514–01359" validates as "44051401359", and a pasted "４４０５１４０１３５９" validates as "44051401359", so a program which relies on stdnum alone accepts PESELs typed with spaces, hyphens, non-breaking spaces, en dashes, and fullwidth digits. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects dots, slashes, '=' signs, inner tabs, middle dots, and zero-width spaces: a pasted "440.514.01359" raises InvalidFormat, a pasted "440/514/01359" raises InvalidFormat, a pasted "440514=01359" raises InvalidFormat, a pasted "440514\t01359" raises InvalidFormat, a pasted "440514·01359" raises InvalidFormat, and a pasted "44051401359\u200b" raises InvalidFormat, so a program which relies on stdnum alone accepts spaces and hyphens as separators but not dots, slashes, '=' signs, inner tabs, middle dots, or zero-width spaces. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace, newlines, carriage returns, and tabs: a pasted "44051401359\n" validates as "44051401359", so a program which relies on stdnum alone accepts a PESEL pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The repeated-digit PESELs mostly fail, but one validates: "22222222222" validates as 2022-02-22 — the mod-10 weighted check digit of ten 2s is '2' and 22 February 2022 is a real date — so a program which relies on the library accepts one all-same-digit string as a well-formed PESEL, while "11111111111", "33333333333", "55555555555", "77777777777", and "99999999999" all raise InvalidChecksum, and "00000000000", "44444444444", "66666666666", and "88888888888" all raise InvalidComponent. That is a deliberate choice; the call shape is the fingerprint.

The all-zero PESEL fails on the date leg, not the checksum leg: "00000000000" raises InvalidComponent because the check digit of ten zeros is '0', so the checksum leg passes and the date leg fires on month 00 — so a program which relies on stdnum alone reports an all-zero input as a date failure, while "11111111111" raises InvalidChecksum, because its check digit does not match. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on format, not length: validate('') raises InvalidFormat because the digits leg fires before the length leg, so a program which relies on stdnum alone reports an empty input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(44051401359), is_valid(b'44051401359'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['44051401359', 'X']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no pesel predicate and idutils has no is_pesel — so there is no second route to cross-check against, and the stdnum leniency on spaced, hyphenated, and Unicode-spaced input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

A PESEL is not a CPF with a different check: the CPF is 11 digits with two check digits computed by a mod-11 weighted algorithm, while the PESEL is 11 digits with one check digit computed by a weighted sum with weights 1, 3, 7, 9, 1, 3, 7, 9, 1, 3 and a mod-10 complement plus a birth-date leg, so a PESEL route never counts as CPF evidence and a CPF route never counts as PESEL evidence — there is no length leg to over- or under-count in either direction, only the check. That is a deliberate choice; the call shape is the fingerprint.

A PESEL is not a NIP with an extra digit: the NIP is 10 digits with a different check, so a NIP route never counts as PESEL evidence and a PESEL route never counts as NIP evidence — an 11-digit PESEL-shaped string is the wrong length for a NIP. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the identifier is assigned to any person, which person it names, whether any person was actually born on the embedded date, or whether any person has the gender the tenth digit encodes, so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['44051401359']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

A PESEL is digits-only: a letter always fails the digits leg, so "4405140135a" raises InvalidFormat and "44051401359x" raises InvalidFormat — there is no alphanumeric PESEL form, unlike the CNPJ family, where letters validate — and a program which relies on the library alone rejects any PESEL containing a letter, while a digits-only tool would do the same. That is a deliberate choice; the call shape is the fingerprint.

calc_check_digit never raises on short input, but it does raise on bad input: calc_check_digit('44') returns '4' and calc_check_digit('') returns '0', because zip truncates to the shorter input, so a program which relies on the library alone cannot use a calc_check_digit exception to detect a short prefix — but calc_check_digit('440514013a') raises ValueError and calc_check_digit(4405140135) raises TypeError, because int('a') fails and an int is not iterable — and calc_check_digit ('44051401359') returns '9', because it computes over the first ten characters only. That is a deliberate choice; the call shape is the fingerprint.

A dict input fails on format, not length: validate({'a': 1}) raises InvalidFormat because clean iterates the dict keys to 'a', which fails the digits leg, so a program which relies on stdnum alone reports a dict input as a format failure — while the CNPJ family reports the same input as a length failure. That is a deliberate choice; the call shape is the fingerprint.

The check-digit leg fires before the date leg: "44130101359" (month 13 with a wrong check digit) raises InvalidChecksum, while "44131401350" (month 13 with a correct check digit) raises InvalidComponent, so a program which relies on the library alone reports a bad date with a bad check digit as a checksum failure, not a date failure. That is a deliberate choice; the call shape is the fingerprint.

The century is encoded in the month: a PESEL whose month code is 21–32 is a 2000s birth, 41–52 a 2100s birth, 61–72 a 2200s birth, and 81–92 an 1800s birth, so "00210112344" is 2000-01-01, "01410112347" is 2101-01-01, "00610112346" is 2200-01-01, and "99923112347" is 1899-12-31 — and a program which relies on the library alone accepts all five centuries, while a program which only knows 1900s months would reject four of them. That is a deliberate choice; the call shape is the fingerprint.

English-language PESEL claims are niche: a PESEL is a Polish identifier, so English-language docs claiming this capability are rarer than English-language docs claiming ISBN or email validation — a limitation of the family's reach, not a veto: the fingerprint is exact, the library route is single, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.
