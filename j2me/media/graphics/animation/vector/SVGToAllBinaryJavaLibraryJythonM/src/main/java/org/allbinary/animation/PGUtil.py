# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class PGUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PGUtil.instance
    

    def flattenCubicBezier(self, x0, y0, x1, y1, x2, y2, x3, y3, outX, outY, count, maxPoints):
        from ab.org.allbinary.animation.FixedPoint import FixedPoint
        fixedPoint = FixedPoint.getInstance()
        steps = 10
        for i in range(1, steps + 1):
            t = fixedPoint.div(fixedPoint.toFixed(float(i)), fixedPoint.toFixed(steps))
            mt = fixedPoint.ONE - t
            mt3 = fixedPoint.mul(fixedPoint.mul(mt, mt), mt)
            mt2t3 = 3 * fixedPoint.mul(fixedPoint.mul(mt, mt), t)
            mtt23 = 3 * fixedPoint.mul(fixedPoint.mul(mt, t), t)
            t3 = fixedPoint.mul(fixedPoint.mul(t, t), t)
            x = fixedPoint.mul(mt3, x0) + fixedPoint.mul(mt2t3, x1) + fixedPoint.mul(mtt23, x2) + fixedPoint.mul(t3, x3)
            y = fixedPoint.mul(mt3, y0) + fixedPoint.mul(mt2t3, y1) + fixedPoint.mul(mtt23, y2) + fixedPoint.mul(t3, y3)
            if count[0] < maxPoints:
                outX[count[0]] = x
                outY[count[0]] = y
                count[0] += 1


def _PGUtil_instance():
    return PGUtil()

lazy_static(PGUtil, "instance", _PGUtil_instance)

