(define (problem warehouse-complex)
  (:domain warehouse)

  (:objects
    r1 r2 - robot
    i1 i2 - item
    x0 x1 x2 y0 y1 y2 - location
  )

  (:init
    ; Roboti nejsou u položek
    (at r1 x0 y2) ; r1 je vlevo dole
    (at r2 x2 y0) ; r2 je vpravo nahoře

    (in i1 x2 y2) ; položka i1 je vpravo dole
    (in i2 x0 y0) ; položka i2 je vlevo nahoře

    ; Sousednosti v gridu 3x3
    (adjacent x0 y0 x1 y0) (adjacent x1 y0 x0 y0)
    (adjacent x1 y0 x2 y0) (adjacent x2 y0 x1 y0)

    (adjacent x0 y1 x1 y1) (adjacent x1 y1 x0 y1)
    (adjacent x1 y1 x2 y1) (adjacent x2 y1 x1 y1)

    (adjacent x0 y2 x1 y2) (adjacent x1 y2 x0 y2)
    (adjacent x1 y2 x2 y2) (adjacent x2 y2 x1 y2)

    (adjacent x0 y0 x0 y1) (adjacent x0 y1 x0 y0)
    (adjacent x0 y1 x0 y2) (adjacent x0 y2 x0 y1)

    (adjacent x1 y0 x1 y1) (adjacent x1 y1 x1 y0)
    (adjacent x1 y1 x1 y2) (adjacent x1 y2 x1 y1)

    (adjacent x2 y0 x2 y1) (adjacent x2 y1 x2 y0)
    (adjacent x2 y1 x2 y2) (adjacent x2 y2 x2 y1)
  )

  (:goal
    (and
      (in i1 x1 y1) ; obě položky mají být ve středu
      (in i2 x1 y1)
    )
  )
)
