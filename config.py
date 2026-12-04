# config
# Used to declare constants for the program, such as Earth's radius and density; Imagine how horrendous it would be to go through each math operation when certain numbers get updated, IF they're updated at all. It's best to be safe.
#  Constants:
# Radius = 1 Earth radii
# Density = Grams per cubic centimeter
# Sun's Temperature = measured in Kelvin
#
#  The Earth Similarity Index:
# The Earth Similarity Index (ESI), or the "easy scale," is an open multiparameter measure of Earth-likeness for solar or extrasolar planets as a number between zero (no similarity) and one (identical to Earth) (Schulze-Makuch et al., 2011).
# The ESI is not a direct measure of habitability but a fuzzy comparison, using a distance metric, between a selected set of planetary properties of a planet and Earth. The more properties that are used in the ESI calculation, the better the comparison with Earth (e.g., identify the 'Earth-like' cluster in a large database). The search for Earth-like planets is synonymous with the search for planets with ESI values closer to one.
# Paragraphs taken from: https://phl.upr.edu/projects/earth-similarity-index-esi

EARTH_RADIUS = 1.0
EARTH_DENSITY = 5.51
SUN_TEMP = 5780.0

ESI_WEIGHT_RADIUS = 0.57
ESI_WEIGHT_DENSITY = 1.07
#  Habitable Zone Coefficients
# https://iopscience.iop.org/article/10.1088/2041-8205/787/2/L29/pdf
# format: [S_eff_sun, a, b, c, d]
#  S_eff_sun = effective solar flux
#  "(a)–(b) and (c)–(d) correspond to the inner and outer edge of the HZ, respectively"
HZ_COEFFS = {
    "inner_optimistic":   [1.776, 2.136e-4, 2.533e-8, -1.332e-11, -3.097e-15], # Recent Venus
    "inner_conservative": [1.107, 1.332e-4, 1.580e-8, -8.308e-12, -1.931e-15], # Runaway Greenhouse
    "outer_conservative": [0.356, 6.171e-5, 1.698e-9, -3.198e-12, -5.575e-16], # Maximum Greenhouse
    "outer_optimistic":   [0.320, 5.547e-5, 1.526e-9, -2.874e-12, -5.011e-16], # Early Mars
}
