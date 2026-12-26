# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class MathUtil(object):
    instance = None

    def _init_fields(self):
        self.ACCURACY = 100

    def __init__(self):
        MathUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return MathUtil.instance
    

    @java_hints(digits="int")
    def getTotalDigits(self, digits):
        total = 0
        while digits > 0:
            digits = java_idiv(digits, 10)
            total = total + 1 if total != 2147483647 else -2147483648
        return total
    

    @java_hints(value="int")
    def sqrt(self, value):
        if value <= 1:
            return value
        accumulated = int(value) >> (int(1) & 31)
        result = int(((_jw if [_jw for _jw in (accumulated + (java_idiv(value, accumulated)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(1) & 31)
        while True:
            accumulated = result
            result = int(((_jw if [_jw for _jw in (accumulated + (java_idiv(value, accumulated)),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))) >> (int(1) & 31)
            if not (accumulated > result):
                break
        return accumulated
    

    @java_hints(x="int")
    def sqrtd(self, x):
        if x == 0:
            return 0.0
        if x < 0:
            return -1.0
        result = float(x)
        for index in range(0, self.ACCURACY):
            result = (result + ((float(x) / result if result else java_fdiv(float(x), result)))) / 2.0
        return result
    

    @java_hints(value="int")
    def abs(self, value):
        return ((_jw if [_jw for _jw in (-value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000) if (value < 0) else value)
    

    @java_hints(value="long")
    def abslong(self, value):
        return ((_jw if [_jw for _jw in (-value,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x8000000000000000) & 0xFFFFFFFFFFFFFFFF) - 0x8000000000000000) if (value < 0) else value)
    

    @java_hints(value="int", value2="int")
    def min(self, value, value2):
        return (value if (value <= value2) else value2)
    

    @java_hints(value="int", value2="int")
    def max(self, value, value2):
        return (value if (value >= value2) else value2)
# from jsinterop.annotations.JsType import JsType


def _MathUtil_instance():
    return MathUtil()

lazy_static(MathUtil, "instance", _MathUtil_instance)

