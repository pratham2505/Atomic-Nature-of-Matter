# We import all the necessary libraries before the main code
import math
import stdio
import sys
from blob_finder import BlobFinder
from picture import Picture


# Entry point
def main():
    # Assigning pixels as int command-line argument
    pixels = int(sys.argv[1])
    # Using float command-line argument and assigning to tau
    tau = float(sys.argv[2])
    # Allocating delta as float command-line argument
    delta = float(sys.argv[3])
    # Assigning frame as command-line argument starting from index 4 to the end of list
    frames = sys.argv[4:]

    # We then construct a BlobFinder object for the frame sys.argv[4] and from it get a list of beads prevBeads that
    # have at least pixels and assigning it as "bf" and "prevBeads".
    bf = BlobFinder(Picture(frames[0]), tau)
    prevBeads = bf.getBeads(pixels)
    # For each bead currBead in currBeads, we find a bead prevBead from prevBeads that is no further than delta and is
    # closest to currBead.
    for i in range(1, len(frames)):
        bf = BlobFinder(Picture(frames[i]), tau)
        currBeads = bf.getBeads(pixels)
        for currBead in currBeads:
            closest = math.inf
            for prevBead in prevBeads:
                r = currBead.distanceTo(prevBead)
                if r <= delta and r < closest:
                    closest = r
            #  If a bead closest to currBead is found, write its distance (using format string ’%.4f\n’) to currBead
            if closest != math.inf:
                stdio.writef('%.4f\n', closest)
        # Then we set a newline character and then assign prevBeads to currBeads
        stdio.writeln()
        prevBeads = currBeads

if __name__ == '__main__':
    main()
