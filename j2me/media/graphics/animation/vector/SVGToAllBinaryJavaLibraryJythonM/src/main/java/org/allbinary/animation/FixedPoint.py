# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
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
    @java_hints(val="float")
    def toFixed_j1_1(self, val):
        return java_d2i((val * 65536.0))
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(val="float")
    def toFixed_j1_2(self, val):
        return java_d2i((val * 65536.0))

    def toFixed(self, *args):
        if len(args) == 1 and True and isinstance(args[0], (int, long, float)) and not isinstance(args[0], bool):
            return FixedPoint.__dict__["toFixed_j1_1"].__get__(self, FixedPoint)(*args)
        if len(args) == 1:
            return FixedPoint.__dict__["toFixed_j1_2"].__get__(self, FixedPoint)(*args)
        implementation = FixedPoint.__dict__.get("toFixed_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, FixedPoint)(*args)
        return super(FixedPoint, self).toFixed(*args)
    

    @java_hints(a="int", b="int")
    def mul(self, a, b):
        return (_jw if [_jw for _jw in ((int(((_jw if [_jw for _jw in (a * b,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000))) >> (int(16) & 63)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(a="int", b="int")
    def div(self, a, b):
        return (_jw if [_jw for _jw in ((java_ldiv(((_jw if [_jw for _jw in (((a)) << ((16) & 63),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000)), b)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @java_hints(fixed="int")
    def toInt(self, fixed):
        return int(fixed) >> (int(16) & 31)


def _FixedPoint_instance():
    return FixedPoint()

lazy_static(FixedPoint, "instance", _FixedPoint_instance)

