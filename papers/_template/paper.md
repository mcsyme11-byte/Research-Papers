<!-- MS Papers / Research · paper template. Copy this whole folder to papers/<paper-name>/ and replace the text.
     The cover (title, author, date, abstract, keywords) comes from paper.json; don't repeat it here.
     The References list is added automatically from the sources you cite. -->

# Introduction

Each section starts with a top-level heading; sections and subsections are numbered automatically. State the
question the paper answers, why it matters, and what each section covers.

Every claim that isn't common knowledge is cited by its key in `references.bib`, like this: aerofoils of the NACA
four-digit family are defined by closed-form equations [@abbott1959]. Two sources at once: [@abbott1959; @anderson2017].

::: key-findings
- Three to five short points: what the paper found, in plain words.
- Each point is backed up later in the paper.
- The box comes at the end of the introduction.
:::

## A subsection

Equations are written in TeX. Inline: the induced drag coefficient is $C_{D,i} = C_L^2 / (\pi e A\!R)$
[@anderson2017]. On its own line:

$$C_{D,i} = \dfrac{C_L^{2}}{\pi\, e\, A\!R}$$

where $C_L$ is the lift coefficient, $e$ the span efficiency factor and $A\!R$ the aspect ratio.

# Figures and tables

Every figure is a file in `figures/`, and every caption ends with its source. A figure drawn for the paper keeps
the script that drew it in `figures/src/`.

![The NACA 2412 aerofoil and its mean camber line. Source: drawn for this paper from the NACA four-digit equations [@abbott1959].](figures/naca2412.png)

Tables use pipes; the caption goes on the line after, starting with `Table:`.

| Aerofoil   | Maximum camber | Position of camber | Thickness |
|------------|---------------:|-------------------:|----------:|
| NACA 0012  | 0%             | —                  | 12%       |
| NACA 2412  | 2%             | 40% chord          | 12%       |

Table: Two NACA four-digit aerofoils, read from their designations. Source: [@abbott1959].

# Conclusion

Answer the question from the introduction, in a few sentences, using only what the paper has shown.
