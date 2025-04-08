(define (domain warehouse)
  (:requirements :strips :typing)
  (:types robot item location - object)

  (:predicates
    (at ?r - robot ?x - location ?y - location) ; robot na souřadnicích
    (has ?r - robot ?i - item)                  ; robot má položku
    (in ?i - item ?x - location ?y - location)  ; položka je na místě
    (adjacent ?x1 - location ?y1 - location ?x2 - location ?y2 - location) ; sousední místa
  )

  (:action move
    :parameters (?r - robot ?x1 - location ?y1 - location ?x2 - location ?y2 - location)
    :precondition (and (at ?r ?x1 ?y1) (adjacent ?x1 ?y1 ?x2 ?y2))
    :effect (and (not (at ?r ?x1 ?y1)) (at ?r ?x2 ?y2))
  )

  (:action pick-up
    :parameters (?r - robot ?i - item ?x - location ?y - location)
    :precondition (and (at ?r ?x ?y) (in ?i ?x ?y))
    :effect (and (has ?r ?i) (not (in ?i ?x ?y)))
  )

  (:action deliver
    :parameters (?r - robot ?i - item ?x - location ?y - location)
    :precondition (and (at ?r ?x ?y) (has ?r ?i))
    :effect (and (in ?i ?x ?y) (not (has ?r ?i)))
  )
)
