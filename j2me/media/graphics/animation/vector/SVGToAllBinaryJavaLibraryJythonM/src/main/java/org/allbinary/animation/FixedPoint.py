# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import lazy_static


class FixedPoint(object):
    instance = None

    def _init_fields(self):
        self.ONE = ((((1) << ((16) & 31)) + 0x80000000) % 0x100000000 - 0x80000000)

    def __init__(self):
        FixedPoint._init_fields(self)
    

    @staticmethod
    def getInstance():
        return FixedPoint.instance
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def toFixed_j1_1(self, val):
        return int((val * 65536.0))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    def toFixed_j1_2(self, val):
        return int((val * 65536.0))

    def toFixed(self, *args):
        if len(args) == 1 and True and isinstance(args[0], (int, long, float)) and not isinstance(args[0], bool):
            return FixedPoint.__dict__["toFixed_j1_1"].__get__(self, FixedPoint)(*args)
        if len(args) == 1:
            return FixedPoint.__dict__["toFixed_j1_2"].__get__(self, FixedPoint)(*args)
        implementation = FixedPoint.__dict__.get("toFixed_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FixedPoint)(*args)
        return super(FixedPoint, self).toFixed(*args)
    

    def mul(self, a, b):
        return (int((a * b)) >> (int(16) & 63))
    

    def div(self, a, b):
        return (int(((a) << 16) / b))
    

    def toInt(self, fixed):
        return int(fixed) >> (int(16) & 31)


def _FixedPoint_instance():
    return FixedPoint()

lazy_static(FixedPoint, "instance", _FixedPoint_instance)

