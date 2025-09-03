import math
import stdio


# Entry point.
def main():
    # Assigning ETA to its viscosity of water
    ETA = 9.135e-4
    # Assigning RHO to the radius of the beads
    RHO = 5e-7
    # Assigning T (Temperature) to 297 degrees Kelvin
    T = 297.0
    # Assigning R as the ideal gas constant
    R = 8.31457
    # Converting meters to pixels
    METERS_PER_PIXEL = 1.75e-7

    # Then we read all the displacements from the standard output
    displacements = stdio.readAllFloats()
    # After that we calculate var as the sum of the squares of the n displacements
    # (each converted from pixels to meters) and we divide var by 2 * n
    var = sum(map(lambda r: (METERS_PER_PIXEL * r) ** 2, displacements)) / (2 * len(displacements))

    # We allot Boltzmann’s constant as 6 * math.pi * var * ETA * RHO / T
    BOLTZMANN = 6 * math.pi * var * ETA * RHO / T
    # We also then designate the Avogadro’s constant as R / k
    AVOGADRO = R / BOLTZMANN
    # Then we write to standard output the two constants in scientific notation (using the format string ’%e’)
    # which is separated by a space
    stdio.writef('%e %e\n', BOLTZMANN, AVOGADRO)


if __name__ == '__main__':
    main()
