# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.logic.math

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_divide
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
    

    def getTotalDigits(self, digits):
        total = 0
        while digits > 0:
            digits = int(digits / 10)
            total += 1
        return total
    

    def sqrt(self, value):
        if value <= 1:
            return value
        accumulated = int(value) >> (int(1) & 31)
        result = int((accumulated + (int(value / accumulated)))) >> (int(1) & 31)
        while True:
            accumulated = result
            result = int((accumulated + (int(value / accumulated)))) >> (int(1) & 31)
            if not (accumulated > result):
                break
        return accumulated
    

    def sqrtd(self, x):
        if x == 0:
            return 0.0
        if x < 0:
            return -1.0
        result = float(x)
        for index in range(0, self.ACCURACY):
            result = (result + (float(x) / result)) / 2.0
        return result
    

    def abs(self, value):
        return (-value if (value < 0) else value)
    

    def abslong(self, value):
        return (-value if (value < 0) else value)
    

    def min(self, value, value2):
        return (value if (value <= value2) else value2)
    

    def max(self, value, value2):
        return (value if (value >= value2) else value2)
# from jsinterop.annotations.JsType import JsType


def _MathUtil_instance():
    return MathUtil()

lazy_static(MathUtil, "instance", _MathUtil_instance)

