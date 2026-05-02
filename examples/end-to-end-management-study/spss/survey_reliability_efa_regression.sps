* Demo SPSS syntax for survey reliability, EFA, correlations, and regression.
* Replace paths and variables before using with real data.

GET DATA
  /TYPE=TXT
  /FILE='data/survey_demo.csv'
  /ENCODING='UTF8'
  /DELCASE=LINE
  /DELIMITERS=","
  /ARRANGEMENT=DELIMITED
  /FIRSTCASE=2
  /VARIABLES=
    id F8.0
    team A8
    visibility F8.2
    explainability F8.2
    trust1 F8.0
    trust2 F8.0
    trust3 F8.0
    performance F8.2
    controls_tenure F8.0.

DATASET NAME survey_demo.

COMPUTE trust = MEAN(trust1, trust2, trust3).
EXECUTE.

RELIABILITY
  /VARIABLES=trust1 trust2 trust3
  /SCALE('trust') ALL
  /MODEL=ALPHA
  /STATISTICS=DESCRIPTIVE SCALE CORR.

FACTOR
  /VARIABLES trust1 trust2 trust3 visibility explainability
  /MISSING LISTWISE
  /ANALYSIS trust1 trust2 trust3 visibility explainability
  /PRINT INITIAL EXTRACTION ROTATION
  /CRITERIA MINEIGEN(1) ITERATE(25)
  /EXTRACTION PAF
  /ROTATION VARIMAX.

CORRELATIONS
  /VARIABLES=visibility explainability trust performance controls_tenure
  /PRINT=TWOTAIL NOSIG.

REGRESSION
  /DEPENDENT performance
  /METHOD=ENTER controls_tenure visibility explainability trust
  /STATISTICS COEFF OUTS R ANOVA CI(95).

