// original-reimplementation | Lilt behavioral reference, upstream MIT
// https://github.com/chhongzh/lilt/tree/3dbdc3fa38260fbc0f96e63da114f181bd12f072
// Copyright (c) 2026 chhongzh (upstream). See ../../../references/UPSTREAM-LICENSE.txt.
package main

import (
    "fmt"
    "math"
)

type span struct{ low, high float64 }

func advance(current, target span, direction, dt float64) span {
    a, b := 0.22, 0.22
    if direction > 0 {
        a = 0.52
    } else if direction < 0 {
        b = 0.52
    }
    approach := func(x, end, response float64) float64 {
        delta := (x - end) * math.Exp(-2*math.Pi*dt/response)
        if math.Abs(delta) < 0.05 {
            return end
        }
        return end + delta
    }
    return span{approach(current.low, target.low, a), approach(current.high, target.high, b)}
}

func main() {
    current := span{0, 24}
    target := current
    var direction float64
    for step := 0; step < 60; step++ {
        if step == 0 || step == 6 {
            next := span{72, 112}
            if step == 6 {
                next = span{8, 32}
            }
            direction = (next.low + next.high) - (target.low + target.high)
            target = next
        }
        current = advance(current, target, direction, 1.0/60)
        fmt.Printf("%d %.3f %.3f\n", step, current.low, current.high)
    }
}
