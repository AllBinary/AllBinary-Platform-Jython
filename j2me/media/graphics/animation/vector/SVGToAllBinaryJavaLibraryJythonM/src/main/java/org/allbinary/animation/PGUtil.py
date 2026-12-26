# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PGUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PGUtil.instance
    

    @java_hints(x0="int", y0="int", x1="int", y1="int", x2="int", y2="int", x3="int", y3="int", outX="list[int]", outY="list[int]", count="list[int]", maxPoints="int")
    def flattenCubicBezier(self, x0, y0, x1, y1, x2, y2, x3, y3, outX, outY, count, maxPoints):
        from ab.org.allbinary.animation.FixedPoint import FixedPoint
        fixedPoint = FixedPoint.getInstance()
        steps = 10
        for i in range(1, steps + 1):
            t = fixedPoint.div((getattr(fixedPoint, "toFixed_j1_1", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(i)), (getattr(fixedPoint, "toFixed_j1_2", fixedPoint.toFixed) if type(fixedPoint).__name__ == "FixedPoint" else fixedPoint.toFixed)(float(steps)))
            mt = (_jw if [_jw for _jw in (fixedPoint.ONE - t,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            mt3 = fixedPoint.mul(fixedPoint.mul(mt, mt), mt)
            mt2t3 = 3 * fixedPoint.mul(fixedPoint.mul(mt, mt), t)
            mtt23 = 3 * fixedPoint.mul(fixedPoint.mul(mt, t), t)
            t3 = fixedPoint.mul(fixedPoint.mul(t, t), t)
            x = fixedPoint.mul(mt3, x0) + fixedPoint.mul(mt2t3, x1) + fixedPoint.mul(mtt23, x2) + fixedPoint.mul(t3, x3)
            y = fixedPoint.mul(mt3, y0) + fixedPoint.mul(mt2t3, y1) + fixedPoint.mul(mtt23, y2) + fixedPoint.mul(t3, y3)
            if count[0] < maxPoints:
                outX[count[0]] = x
                outY[count[0]] = y
                count[0] = count[0] + 1 if count[0] != 2147483647 else -2147483648


def _PGUtil_instance():
    return PGUtil()

lazy_static(PGUtil, "instance", _PGUtil_instance)

