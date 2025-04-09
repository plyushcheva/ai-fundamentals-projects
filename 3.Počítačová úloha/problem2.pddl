(define (problem warehouse-problem-multi-target)
  (:domain warehouse)

  (:objects
    r1 r2 - robot
    i1 i2 i3 - item
    x0 x1 x2 y0 y1 y2 - location
  )

  (:init
    (at r1 x0 y0)
    (at r2 x2 y2)
    
    (in i1 x1 y0)
    (in i2 x0 y1)
    (in i3 x2 y1)

    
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
      (in i1 x1 y0)  ; i1 to (1,0)
      (in i2 x2 y1)  ; i2 to (2,1)
      (in i3 x0 y2)  ; i3 to (0,2)
    )
  )
)
