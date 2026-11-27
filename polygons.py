import numpy as np

class Dodekaeder():

   def __init__(self):
      self.INIT()
      self.angle = 72.
      self.n_sides = 12
      self.colors = [ 
         (192,0,0),
         (255,255,0),
         (0,0,127),
         (0,64,32),
         (160,0  ,160),
         (96,96,96),
         (64,96,255),
         (255,255,255),
         (64,255,64),
         (255,127,127),
         (0,128,0),
         (255,127,0)]

   def INIT(self):
      self.dkz, self.dk, self.mid, self.dka = self.polygons()
      self.sides = [list(ring) + [center[0]]
                    for ring, center in zip(self.dk, self.dkz)]

   def polygons(self):
      phi = (1.0 + np.sqrt(5.0)) / 2.0
      base_face = np.array([
         (-1, 1, -1),
         (0, phi, -1 / phi),
         (0, phi, 1 / phi),
         (-1, 1, 1),
         (-phi, 1 / phi, 0),
      ])

      # Axis shift, coordinate signs, and starting corner in color order.
      face_transforms = (
         (0, (1, 1, 1), 0),
         (1, (1, -1, 1), 0),
         (0, (-1, 1, 1), 2),
         (1, (-1, -1, -1), 4),
         (2, (-1, 1, 1), 3),
         (2, (-1, -1, -1), 1),
         (0, (1, -1, 1), 4),
         (1, (1, 1, -1), 1),
         (2, (1, -1, 1), 0),
         (2, (1, 1, -1), 3),
         (1, (-1, 1, 1), 2),
         (0, (-1, -1, -1), 3),
      )

      # Preserve the original center size and the cuts along each outer edge.
      center_scale = 0.422883556
      edge_fraction = 0.417605382
      center_polygons, rings, centers, outlines = [], [], [], []
      for axis_shift, signs, start in face_transforms:
         corners = np.roll(base_face, axis_shift, axis=1) * signs
         corners = np.roll(corners, -start, axis=0)
         center = corners.mean(axis=0)
         inner = center + center_scale * (corners - center)
         toward_next = corners + edge_fraction * (np.roll(corners, -1, axis=0) - corners)
         toward_previous = corners + edge_fraction * (np.roll(corners, 1, axis=0) - corners)

         ring = []
         for corner in (2, 3, 4, 0, 1):
            previous = (corner - 1) % len(corners)
            ring.append([inner[corner], toward_next[corner], corners[corner],
                         toward_previous[corner], inner[corner]])
            ring.append([inner[corner], toward_previous[corner], toward_next[previous],
                         inner[previous], inner[corner]])

         closed = inner[[0, 1, 2, 3, 4, 0]]
         center_polygons.append([closed])
         rings.append(ring)
         centers.append(center)
         outlines.append([center + 2.3 * (closed - center)])

      return np.array(center_polygons), np.array(rings), np.array(centers), np.array(outlines)

   def CENTERS(self):
      return self.mid
   #
   def SIDE_PLGS(self):
      plgs = np.reshape(self.dka,(12,6,3))
      return plgs
   #
   def PLGS(self):
      return self.sides
