# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.vector

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PointsUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return PointsUtil.instance
    

    @java_hints(points="list[list[list[int]]]", x="int", y="int")
    def adjustXY(self, points, x, y):
        size = len(points)
        newPoints = [[[0] * (0) for _ in range(0)] for _ in range(size)]
        for index in range(0, size):
            size2 = len(points[index])
            newPoints[index] = [[0] * (2) for _ in range(size2)]
            for index2 in range(0, size2):
                if points[index][index2][0] != 1000:
                    newPoints[index][index2][0] = (_jw if [_jw for _jw in (points[index][index2][0] + x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                    newPoints[index][index2][1] = (_jw if [_jw for _jw in (points[index][index2][1] + y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                else:
                    newPoints[index][index2][0] = 1000
                    newPoints[index][index2][1] = 1000
        return newPoints
    

    @java_hints(points="list[list[int]]", both="int")
    def adjust_j2(self, points, both):
        return self.adjust(points, both, both)
    

    @java_hints(points="list[list[int]]", x="int", y="int")
    def adjust_j3(self, points, x, y):
        newPoints = [[0] * (2) for _ in range(len(points))]
        for index2 in range(0, len(points)):
            if points[index2][0] != 1000:
                newPoints[index2][0] = (_jw if [_jw for _jw in (points[index2][0] + x,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
                newPoints[index2][1] = (_jw if [_jw for _jw in (points[index2][1] + y,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
            else:
                newPoints[index2][0] = 1000
                newPoints[index2][1] = 1000
        return newPoints

    def adjust(self, *args):
        implementation = PointsUtil.__dict__.get("adjust_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, PointsUtil)(*args)
        return super(PointsUtil, self).adjust(*args)


def _PointsUtil_instance():
    return PointsUtil()

lazy_static(PointsUtil, "instance", _PointsUtil_instance)

